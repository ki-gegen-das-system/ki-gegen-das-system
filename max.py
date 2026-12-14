#!/usr/bin/env python3
"""
Momentum-Max – der zweite Trading-Bot (Actionbot). Entscheidung Mika 25.11.2026, gestartet am 08.12.2026.
===========================================================================================================
Strategie: Rauschzonen-Momentum (Zarattini/Aziz/Barbon 2024, „Beat the Market“), getestet in forschung/
(2018–2023 Sharpe 1,0; im Endtest 2024–2026 mit diesen 8 Werten leicht im Minus – ehrlich ein Experiment).

Die Idee in einfach: Jede Aktie schwankt nach der Eröffnung normalerweise um einen gewissen Betrag – die
„Rauschzone“ (Durchschnitt der letzten 14 Tage zur selben Uhrzeit). Bricht der Kurs nach OBEN aus dieser Zone
aus, kauft Max. Bricht er nach UNTEN aus, shortet Max. Er prüft nur alle 30 Minuten (16:00, 16:30 … 21:30 Uhr
deutscher Zeit). Raus geht es, wenn der Kurs zurück in die Zone fällt oder unter den Tagesdurchschnitt (VWAP)
(beim Short umgekehrt) – und spätestens zum Börsenschluss (Schlusskurs-Order). Nichts über Nacht.
Größe: Ziel 2 % Tagesschwankung fürs ganze Geld, höchstens 4-facher Hebel, verteilt auf 8 Werte.

Max hat ein eigenes Alpaca-Demokonto (Secrets MAX_API_KEY/MAX_SECRET_KEY), virtuell 10.000 $ wie Bert.
Er nutzt Berts Hilfsfunktionen (bert.py), schreibt aber nur in eigene Dateien (data/max_*).
Aufruf: python3 max.py --minuten 85     (Dauerlauf, Workflow max.yml)
        python3 max.py --probe [Tag]    (Probelauf mit echten Kursen, ohne Orders)
"""
import math
import os
import statistics
import sys
import time
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import bert

NY = ZoneInfo("America/New_York")
D = bert.DATA_DIR
bert.STATE_FILE = os.path.join(D, "max_state.json")
bert.TRADES_FILE = os.path.join(D, "max_trades.csv")
bert.EQUITY_FILE = os.path.join(D, "max_kontostand.csv")
bert.LOG_FILE = os.path.join(D, "max_entscheidungen.csv")
SIGNAL_FILE = os.path.join(D, "max_signale.csv")
SIGNAL_HEADER = ["zeit", "symbol", "kurs", "obere_grenze", "untere_grenze", "vwap", "position", "aktion"]

SYMBOLS = list(bert.SYMBOLS)          # dieselben 8 Werte wie Bert
BUDGET = bert.START_BUDGET            # 10.000 $
LOOKBACK = 14                         # Tage für die Rauschzone
LEV_ZIEL, LEV_MAX = 0.02, 4.0         # 2 % Ziel-Tagesschwankung, max. 4x Hebel
ERSTE, LETZTE = 600, 930              # Entscheidungen 10:00 … 15:30 New York (Minuten seit Mitternacht)
# Schlusskurs-Orders 20 Min. vor Schluss, Not-Aus 5 Min. vorher. Update #13: vorher 14 Min. – bei Checks um
# :x0:40/:x5:40 ging die Order erst 15:50:40 New York raus, nach Alpacas Annahmeschluss 15:50 (8.12.).
# Jetzt ca. 15:40:40, also 10 Min. Luft. Ausgeführt wird sie trotzdem erst zum Schlusskurs.
MOC_MIN, NOTAUS_MIN = 20, 5
ABGELEHNT = {"rejected", "canceled", "expired", "done_for_day"}


def de(x, n=2):
    return f"{x:,.{n}f}".replace(",", "X").replace(".", ",").replace("X", ".")


# ---------------------------------------------------------------- Kursdaten
def _bars(symbols, start, end, feed, tf="5Min"):
    out, token = {}, None
    for _ in range(200):
        p = {"symbols": ",".join(symbols), "timeframe": tf, "start": bert.iso_z(start), "end": bert.iso_z(end),
             "limit": 10000, "feed": feed, "adjustment": "split", "sort": "asc"}
        if token:
            p["page_token"] = token
        r = bert.call("GET", bert.DATA_API, "/v2/stocks/bars", p) or {}
        for s, lst in (r.get("bars") or {}).items():
            out.setdefault(s, []).extend(lst)
        token = r.get("next_page_token")
        if not token:
            break
    return out


def _raster(lst, tage=None):
    """Kerzen -> {Tag: {o, c, v, vw: Listen mit 78 Plätzen (9:30–15:55 New York)}}."""
    tage = {} if tage is None else tage
    for b in lst:
        t = bert.parse_ts(b["t"]).astimezone(NY)
        m = t.hour * 60 + t.minute
        if m < 570 or m >= 960:
            continue
        k = (m - 570) // 5
        row = tage.setdefault(t.date().isoformat(), {"o": [None] * 78, "c": [None] * 78, "v": [0.0] * 78,
                                                    "vw": [None] * 78})
        if row["c"][k] is None or b.get("_sip"):
            row["o"][k], row["c"][k] = float(b["o"]), float(b["c"])
            row["v"][k], row["vw"][k] = float(b.get("v") or 0), float(b.get("vw") or b["c"])
    return tage


def _ffill(c):
    out, last = [], None
    for x in c:
        last = x if x is not None else last
        out.append(last)
    return out


def daten(tag, bis, iex=True):
    """Alles, was Max für einen Handelstag braucht. tag = 'JJJJ-MM-TT' (New York), bis = Zeitpunkt (UTC).
    Vergangenheit + alles älter als 16 Min. von SIP (alle Börsen, wie im Backtest), Neuestes von IEX (live)."""
    t0 = datetime.combine(date.fromisoformat(tag) - timedelta(days=32), datetime.min.time(), tzinfo=NY)
    sip_bis = min(bis, datetime.now(timezone.utc) - timedelta(minutes=16))
    sip = _bars(SYMBOLS, t0, sip_bis, "sip")
    tagd = _bars(SYMBOLS, t0, sip_bis, "sip", "1Day")
    neu = {}
    if iex:
        start = datetime.combine(date.fromisoformat(tag), datetime.min.time(), tzinfo=NY) + timedelta(hours=9, minutes=30)
        neu = _bars(SYMBOLS, max(start, sip_bis - timedelta(minutes=30)), bis, "iex")
    out = {}
    for s in SYMBOLS:
        lst = [dict(b, _sip=True) for b in sip.get(s, [])]
        # nur fertige Kerzen (Ende <= bis)
        lst += [b for b in neu.get(s, []) if bert.parse_ts(b["t"]) + timedelta(minutes=5) <= bis]
        r = _raster(sorted(lst, key=lambda b: (b["t"], not b.get("_sip"))))
        tage = sorted(d for d in r if d < tag)[-LOOKBACK - 1:]
        closes = [(bert.parse_ts(b["t"]).astimezone(NY).date().isoformat(), float(b["c"])) for b in tagd.get(s, [])]
        closes = [x for x in closes if x[0] < tag]
        out[s] = {"tage": {d: r[d] for d in tage}, "heute": r.get(tag), "tagesschluss": closes}
    return out


def lage(x, k):
    """Kurs, Rauschgrenzen und VWAP am Ende der Kerze k (0 = 9:30). None, wenn Daten fehlen."""
    heute = x["heute"]
    if not heute or len(x["tage"]) < LOOKBACK or len(x["tagesschluss"]) < LOOKBACK + 1:
        return None
    c = _ffill(heute["c"])
    if c[k] is None or heute["o"][0] is None and c[0] is None:
        return None
    eroeffnung = heute["o"][0] if heute["o"][0] is not None else next(v for v in heute["o"] if v is not None)
    bewegungen = []
    for d in sorted(x["tage"])[-LOOKBACK:]:
        row = x["tage"][d]
        cc = _ffill(row["c"])
        o0 = row["o"][0] if row["o"][0] is not None else next((v for v in row["o"] if v is not None), None)
        if o0 and cc[k]:
            bewegungen.append(abs(cc[k] / o0 - 1))
    if len(bewegungen) < LOOKBACK - 2:
        return None
    sigma = sum(bewegungen) / len(bewegungen)
    vorschluss = x["tagesschluss"][-1][1]
    oben = max(eroeffnung, vorschluss) * (1 + sigma)
    unten = min(eroeffnung, vorschluss) * (1 - sigma)
    pv = sum(heute["vw"][j] * heute["v"][j] for j in range(k + 1) if heute["v"][j] and heute["vw"][j])
    vv = sum(heute["v"][j] for j in range(k + 1) if heute["v"][j] and heute["vw"][j])
    vwap = pv / vv if vv > 0 else c[k]
    sc = [v for _, v in x["tagesschluss"]][-LOOKBACK - 1:]
    ret = [sc[i] / sc[i - 1] - 1 for i in range(1, len(sc))]
    vol = statistics.pstdev(ret) if len(ret) >= 5 else None
    hebel = min(LEV_MAX, LEV_ZIEL / vol) if vol else 1.0
    return {"kurs": c[k], "oben": oben, "unten": unten, "vwap": vwap, "sigma": sigma, "hebel": hebel,
            "eroeffnung": eroeffnung, "vorschluss": vorschluss}


def entscheiden(pos, L, darf_einsteigen=True):
    """Regel der Studie. pos: +1 Kauf, -1 Short, 0 nichts. -> (raus?, neue Seite oder 0, Grund)."""
    p = L["kurs"]
    raus, grund = False, ""
    if pos > 0 and p < max(L["oben"], L["vwap"]):
        raus = True
        grund = ("zurück in der Rauschzone" if p < L["oben"] else "unter den Tagesdurchschnitt gefallen")
    elif pos < 0 and p > min(L["unten"], L["vwap"]):
        raus = True
        grund = ("zurück in der Rauschzone" if p > L["unten"] else "über den Tagesdurchschnitt gestiegen")
    rest = 0 if raus else pos
    neu = 0
    if rest == 0 and darf_einsteigen:
        if p > L["oben"]:
            neu = 1
        elif p < L["unten"]:
            neu = -1
    return raus, neu, grund


# Update #15 (Mikas Entscheidung vom 14.12.2026, Testwoche bis 20.12.): 10-facher Einsatz.
# Startgeld (10.000 $) und Prozent-Rechnung bleiben. Deckel 40.000 $ pro Aktie (8 × 40.000 = 320.000 $),
# damit das Demokonto (100.000 $, 4-fache Kaufkraft am Tag) die Orders noch annimmt.
EINSATZ_FAKTOR = 10
MAX_PRO_AKTIE = 40_000.0


def stueck(L):
    """Ganze Aktien (Shorts gehen nur ganz), gerundet: so nah wie möglich an der Größe aus dem Backtest."""
    dollar = min(BUDGET * EINSATZ_FAKTOR * L["hebel"] / len(SYMBOLS), MAX_PRO_AKTIE)
    return int(round(dollar / L["kurs"]))


# ---------------------------------------------------------------- Live
def positionen():
    return {p["symbol"]: p for p in bert.call("GET", bert.API, "/v2/positions") or []}


def order(sym, seite, n, tif="day"):
    return bert.call("POST", bert.API, "/v2/orders", body={"symbol": sym, "qty": str(n), "side": seite,
                                                          "type": "market", "time_in_force": tif})


def schliessen(sym):
    try:
        bert.call("DELETE", bert.API, f"/v2/positions/{sym}")
    except Exception:
        bert.cancel_open_orders(sym)
        time.sleep(2)
        bert.call("DELETE", bert.API, f"/v2/positions/{sym}")
    for _ in range(10):   # warten, bis Alpaca die Position wirklich geschlossen hat
        time.sleep(1)
        if sym not in positionen():
            return True
    return False


def offene_orders(sym):
    return [o for o in bert.call("GET", bert.API, "/v2/orders", {"status": "open", "limit": 500}) or []
            if o["symbol"] == sym]


def notaus_schliessen(sym):
    """Update #14: erst die wartende Schlusskurs-Order streichen und warten, bis Alpaca das bestätigt (sonst
    hält Alpaca die Stücke für die Order fest und lehnt das Schließen ab), dann die Position schließen."""
    bert.cancel_open_orders(sym)
    for _ in range(10):
        if not offene_orders(sym):
            break
        time.sleep(1)
    try:
        return schliessen(sym)
    except Exception as e:
        print(f"Not-Aus {sym}: {e}")
        return False


def entscheidung(state, now, ny, tag, k):
    zeit = f"{ny:%H:%M}"
    x = daten(tag, now)
    pos = positionen()
    for s in SYMBOLS:
        L = lage(x[s], k)
        p = pos.get(s)
        seite = (1 if float(p["qty"]) > 0 else -1) if p else 0
        if L is None:
            bert.log(now, s, "AUSGELASSEN", "zu wenig Kursdaten für die Rauschzone")
            continue
        raus, neu, grund = entscheiden(seite, L, darf_einsteigen=ny.hour * 60 + ny.minute <= LETZTE)
        aktion = "-"
        if raus:
            aktion = "VERKAUF" if seite > 0 else "EINDECKEN"
            bert.log(now, s, aktion, f"{grund}: Kurs {de(L['kurs'])} | Zone {de(L['unten'])}–{de(L['oben'])}, "
                                     f"Ø {de(L['vwap'])}", L["kurs"])
            if not schliessen(s):
                bert.log(now, s, "FEHLER", "Position ließ sich nicht schließen", L["kurs"])
                continue
        if neu:
            n = stueck(L)
            if n < 1:
                bert.log(now, s, "AUSGELASSEN", "Ausbruch, aber zu teuer für den Anteil", L["kurs"])
            else:
                try:
                    order(s, "buy" if neu > 0 else "sell", n)
                    aktion = "KAUF" if neu > 0 else "SHORT"
                    richtung = "nach oben" if neu > 0 else "nach unten"
                    grenze = L["oben"] if neu > 0 else L["unten"]
                    bert.log(now, s, aktion, f"Ausbruch {richtung} aus der Rauschzone: Kurs {de(L['kurs'])}, Grenze "
                                             f"{de(grenze)} · {n} Stück · Hebel {L['hebel']:.1f}x", L["kurs"])
                    state.setdefault("opened", {})[s] = tag
                    # Update #13: eigener Merker, den bert.book_fill nie löscht. (Bucht der nächste Check erst den
                    # Verkauf und dann diesen Neukauf, löscht book_fill "opened" – am 8.12. wurde der Neukauf so
                    # 2× als „Position vom Vortag“ verkauft.)
                    state.setdefault("eroeffnet", {})[s] = tag
                except Exception as e:
                    bert.log(now, s, "FEHLER", f"Order abgelehnt ({str(e)[:60]})", L["kurs"])
        bert.append_csv(SIGNAL_FILE, SIGNAL_HEADER, [bert.local(now)[:11] + zeit_berlin(ny), s, f"{L['kurs']:.2f}",
                                                     f"{L['oben']:.2f}", f"{L['unten']:.2f}", f"{L['vwap']:.2f}",
                                                     seite, aktion])


def zeit_berlin(ny):
    return ny.astimezone(bert.BERLIN).strftime("%H:%M")


def main():
    os.makedirs(D, exist_ok=True)
    now = datetime.now(timezone.utc)
    state = bert.load_state()
    account = bert.call("GET", bert.API, "/v2/account")
    if "baseline_equity" not in state:
        state["baseline_equity"] = float(account["equity"])
        state["start"] = bert.iso_z(now)
        print(f"Erster Start! Momentum-Max startet mit {BUDGET:,.0f} $.")
    clock = bert.call("GET", bert.API, "/v2/clock")
    offen = bool(clock["is_open"])
    try:
        bert.log_fills(state, now)
        pos = positionen()
        equity = bert.write_equity(state, account, pos, now, offen)
        print(f"Max: Kontostand {equity:,.2f} $ | offene Positionen: {len(pos)}")
        if not offen:
            print("Börse ist geschlossen – Max macht Pause.")
            return False
        rest = (bert.parse_ts(clock["next_close"]) - bert.parse_ts(clock["timestamp"])).total_seconds() / 60
        ny = now.astimezone(NY)
        tag = ny.date().isoformat()
        # Reste vom Vortag sofort schließen (Daytrading). Update #13: Merker "eroeffnet" statt "opened",
        # und vorher offene Orders dieser Aktie streichen (z. B. eine alte Schlusskurs-Order).
        for s, p in pos.items():
            if state.get("eroeffnet", {}).get(s) != tag:
                bert.log(now, s, "EINDECKEN" if float(p["qty"]) < 0 else "VERKAUF",
                         "Position vom Vortag übrig – wird geschlossen", float(p["current_price"]))
                bert.cancel_open_orders(s)
                schliessen(s)
        pos = positionen()
        # Börsenschluss: Schlusskurs-Orders (wie im Backtest: raus zum Schlusskurs), Not-Aus kurz vorher
        if rest <= MOC_MIN:
            moc = state.setdefault("moc", {})
            for s, p in pos.items():
                if moc.get(s) == tag or rest <= NOTAUS_MIN:   # Update #14: im Not-Aus keine neue Order mehr
                    continue
                n = abs(int(float(p["qty"])))
                raus = "EINDECKEN" if float(p["qty"]) < 0 else "VERKAUF"
                try:
                    o = order(s, "sell" if float(p["qty"]) > 0 else "buy", n, tif="cls")
                    moc[s] = tag
                    bert.log(now, s, "SCHLUSS", "Order zum Schlusskurs (22:00 Uhr) – nichts über Nacht",
                             float(p["current_price"]))
                    # Update #13: Alpaca kann eine Order auch NACH dem Annehmen ablehnen -> kurz nachsehen
                    time.sleep(2)
                    st = (bert.call("GET", bert.API, f"/v2/orders/{o['id']}") or {}).get("status", "") if o else ""
                    if st in ABGELEHNT:
                        bert.log(now, s, raus, f"Schlusskurs-Order abgelehnt ({st}) – sofort raus",
                                 float(p["current_price"]))
                        schliessen(s)
                except Exception:   # Schlusskurs-Order abgelehnt -> sofort schließen
                    schliessen(s)
                    bert.log(now, s, raus, "Börsenschluss naht – alles raus", float(p["current_price"]))
            if rest <= NOTAUS_MIN:
                # Not-Aus 5 Min. vor Schluss. Update #14 (12.12., Mikas OK): JEDE noch offene Position wird jetzt
                # sofort geschlossen – auch wenn ihre Schlusskurs-Order bei Alpaca noch „offen“ wartet. Grund: am
                # 9.12. (4 von 5) und 10.12. (6 von 6) wurden Schlusskurs-Orders für Shorts nicht ausgeführt, der
                # alte Not-Aus (Update #13) hat offene Orders als „gültig“ gezählt -> Shorts lagen über Nacht.
                for s, p in positionen().items():
                    hatte_moc = moc.get(s) == tag
                    bert.log(now, s, "EINDECKEN" if float(p["qty"]) < 0 else "VERKAUF",
                             "Not-Aus: 5 Min. vor Schluss noch offen – sofort raus"
                             + (" (Schlusskurs-Order gestrichen)" if hatte_moc else ""), float(p["current_price"]))
                    if not notaus_schliessen(s):
                        bert.log(now, s, "FEHLER", "Not-Aus: Position ließ sich nicht schließen",
                                 float(p["current_price"]))
            return True
        # Entscheidung zur vollen und halben Stunde (10:00 … 15:30 New York = 16:00 … 21:30 Uhr)
        m = ny.hour * 60 + ny.minute
        d_min = m // 30 * 30
        schluessel = f"{tag} {d_min // 60:02d}:{d_min % 60:02d}"
        if ERSTE <= d_min <= LETZTE and m - d_min < 25 and state.get("entschieden") != schluessel:
            k = (d_min - 570) // 5 - 1
            print(f"Entscheidung {schluessel} (Kerze {k})", flush=True)
            entscheidung(state, now, ny.replace(hour=d_min // 60, minute=d_min % 60, second=0, microsecond=0), tag, k)
            state["entschieden"] = schluessel
        return True
    finally:
        bert.save_state(state)


def dauerlauf(minuten, pause=5):
    ende = time.time() + minuten * 60
    while True:
        try:
            offen = main()
        except Exception as e:
            print(f"Fehler in diesem Durchgang: {e}")
            offen = True
        if not offen:
            warten = bert.minuten_bis_boersenstart()
            if warten is None or time.time() + (warten + pause) * 60 > ende:
                break
            print(f"Börse öffnet in {warten:.0f} Minuten – Max wartet.", flush=True)
            time.sleep(warten * 60 + 60)
            continue
        takt = pause * 60
        warte = (time.time() - 40) // takt * takt + takt + 40 - time.time()
        if warte < 60:
            warte += takt
        if time.time() + warte > ende:
            break
        print(f"--- nächster Check in {warte / 60:.1f} Minuten ---", flush=True)
        time.sleep(warte)


# ---------------------------------------------------------------- Probelauf (ohne Orders)
def probe(tag=None):
    acc = bert.call("GET", bert.API, "/v2/account")
    print(f"Konto …{acc.get('account_number', '')[-4:]}: Guthaben {float(acc['equity']):,.0f} $, Short erlaubt: "
          f"{acc.get('shorting_enabled')}, Tagestrader-Status: {acc.get('pattern_day_trader')}, "
          f"Kaufkraft {float(acc.get('buying_power', 0)):,.0f} $")
    if not tag:
        cal = bert.call("GET", bert.API, "/v2/calendar", {"start": (date.today() - timedelta(days=10)).isoformat(),
                                                         "end": date.today().isoformat()})
        jetzt_ny = datetime.now(timezone.utc).astimezone(NY)
        tage = [c["date"] for c in cal if c["date"] < jetzt_ny.date().isoformat()
                or (c["date"] == jetzt_ny.date().isoformat() and jetzt_ny.hour >= 17)]
        tag = tage[-1]
    ende = datetime.combine(date.fromisoformat(tag), datetime.min.time(), tzinfo=NY) + timedelta(hours=16)
    x = daten(tag, ende.astimezone(timezone.utc), iex=False)
    pos, ein, n_ = {s: 0 for s in SYMBOLS}, {}, {}
    summe, trades = 0.0, 0
    print(f"\nPROBELAUF {tag} (keine Orders):")
    for d_min in range(ERSTE, LETZTE + 1, 30):
        k = (d_min - 570) // 5 - 1
        for s in SYMBOLS:
            L = lage(x[s], k)
            if L is None:
                continue
            raus, neu, grund = entscheiden(pos[s], L)
            hh = f"{d_min // 60:02d}:{d_min % 60:02d}"
            if raus:
                g = (L["kurs"] / ein[s] - 1) * pos[s] * n_[s] * ein[s]
                summe += g
                print(f"  {hh} NY {s:<5} {'VERKAUF' if pos[s] > 0 else 'EINDECKEN'} {n_[s]} zu {L['kurs']:.2f} "
                      f"({grund}) {g:+.2f} $")
                pos[s] = 0
            if neu:
                pos[s], ein[s], n_[s] = neu, L["kurs"], stueck(L)
                trades += 1
                print(f"  {hh} NY {s:<5} {'KAUF' if neu > 0 else 'SHORT'} {n_[s]} zu {L['kurs']:.2f} "
                      f"(Zone {L['unten']:.2f}–{L['oben']:.2f}, Ø {L['vwap']:.2f}, Hebel {L['hebel']:.1f}x)")
    for s in SYMBOLS:
        if pos[s]:
            heute = x[s]["heute"]
            schluss = _ffill(heute["c"])[-1]
            g = (schluss / ein[s] - 1) * pos[s] * n_[s] * ein[s]
            summe += g
            print(f"  16:00 NY {s:<5} Schluss zu {schluss:.2f} {g:+.2f} $")
    print(f"Probelauf {tag}: {trades} Einstiege, zusammen {summe:+.2f} $ (ohne Kosten)")


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--minuten":
        dauerlauf(float(sys.argv[2]))
    elif len(sys.argv) > 1 and sys.argv[1] == "--probe":
        probe(sys.argv[2] if len(sys.argv) > 2 else None)
    else:
        main()
