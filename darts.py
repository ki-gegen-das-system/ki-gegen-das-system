#!/usr/bin/env python3
"""
Darts-Tipps für Kicker-Kurt – Update #15 (Mikas Entscheidung vom 14.12.2026, Testwoche bis 20.12.).
NUR Spielgeld, es wird nirgendwo echt gewettet.

Die Quoten-API von Kurt (the-odds-api.com) hat kein Darts. Darum trägt Claude die Darts-WM-Tipps bei der
täglichen Folge selbst ein – mit echten Quoten von einer Vergleichsseite – und wertet sie am nächsten Tag
mit dem echten Ergebnis aus. Gleiche Kasse wie Kurts Fußball-Tipps (data/kurt_*), 1.000 € pro Tipp.
Im Video immer sagen: „Darts-Tipp von Claude, ohne Value-Rechnung“ (anders als Kurts Fußball-Tipps).

Regeln (siehe video/ANLEITUNG.md, Abschnitt „Testwoche“):
- nur Sieger des Spiels, Quote 1,50 bis 3,00, höchstens 2 Darts-Tipps pro Tag
- nur Spiele, die noch nicht angefangen haben

Aufruf:
  python3 darts.py tipp --spieler "Luke Littler" --gegner "Max Mustermann" --tipp "Luke Littler" \\
      --quote 1.65 --anstoss "2026-12-16 20:30" --grund "Average 101 in Runde 1" --quelle "oddschecker, 12.12."
      (--anstoss in deutscher Zeit)
  python3 darts.py ergebnis --id darts-20261216-1 --sieger "Luke Littler" --ergebnis "3:1"
  python3 darts.py liste            (alle offenen Darts-Tipps)
  Zum Testen: --daten <Ordner> statt data/ (z. B. eine Kopie).
"""
import argparse
import os
import sys
from datetime import datetime, timedelta, timezone

import kurt

EINSATZ = 1000.0
QUOTE_MIN, QUOTE_MAX = 1.50, 3.00
PRO_TAG = 2
LIGA, LIGA_KEY = "Darts-WM", "darts_wm"


def pfade(daten):
    if daten:
        kurt.DATA_DIR = daten
        kurt.STATE_FILE = os.path.join(daten, "kurt_state.json")
        kurt.BETS_FILE = os.path.join(daten, "kurt_tipps.csv")
        kurt.EQUITY_FILE = os.path.join(daten, "kurt_kontostand.csv")
        kurt.LOG_FILE = os.path.join(daten, "kurt_entscheidungen.csv")


def kontostand(state, bets, now):
    """Gleiche Zeile wie am Ende von kurt.main()."""
    offen = sum(float(b["einsatz_eur"]) for b in bets if b["status"] == "offen")
    stand = state["kasse"] + offen
    pnl = stand - kurt.START_BANKROLL
    won = sum(b["status"] == "gewonnen" for b in bets)
    lost = sum(b["status"] == "verloren" for b in bets)
    kurt.append_csv(kurt.EQUITY_FILE, kurt.EQUITY_HEADER, [
        kurt.local(now), f"{stand:.2f}", f"{offen:.2f}", f"{pnl:.2f}",
        f"{pnl / kurt.START_BANKROLL * 100:.2f}", len(bets), won, lost, len(bets) - won - lost])
    print(f"Kurts Kontostand: {stand:,.2f} € ({pnl:+,.2f} €), davon offen {offen:,.2f} €")


def laden():
    state = kurt.load_state()
    bets = kurt.read_csv(kurt.BETS_FILE)
    for b in bets:
        b["art"] = b.get("art") or "Value"
        b["markt"] = b.get("markt") or "1X2"
    return state, bets


def speichern(state, bets, now):
    kurt.write_csv(kurt.BETS_FILE, kurt.BETS_HEADER, bets)
    kurt.save_state(state, now)


def tipp(a):
    now = datetime.now(timezone.utc)
    if a.tipp not in (a.spieler, a.gegner):
        sys.exit("Fehler: --tipp muss genau --spieler oder --gegner sein.")
    if not QUOTE_MIN <= a.quote <= QUOTE_MAX:
        sys.exit(f"Fehler: Quote {a.quote} – erlaubt sind {QUOTE_MIN:.2f} bis {QUOTE_MAX:.2f}.")
    anstoss = datetime.strptime(a.anstoss, "%Y-%m-%d %H:%M").replace(tzinfo=kurt.BERLIN)
    if anstoss <= now + timedelta(minutes=10):
        sys.exit("Fehler: Das Spiel fängt gleich an oder läuft schon – nur vorher tippen.")
    state, bets = laden()
    tag = anstoss.strftime("%Y%m%d")
    heute = [b for b in bets if b["spiel_id"].startswith(f"darts-{tag}-")]
    if len(heute) >= PRO_TAG:
        sys.exit(f"Fehler: Für {anstoss:%d.%m.} gibt es schon {PRO_TAG} Darts-Tipps.")
    if any(b["liga_key"] == LIGA_KEY and {b["heim"], b["gast"]} == {a.spieler, a.gegner}
           and b["status"] == "offen" for b in bets):
        sys.exit("Fehler: Dieses Spiel ist schon getippt.")
    if state["kasse"] < EINSATZ:
        sys.exit("Fehler: Kurts Kasse reicht nicht für 1.000 €.")
    sid = f"darts-{tag}-{len(heute) + 1}"
    bets.append({
        "spiel_id": sid, "liga": LIGA, "liga_key": LIGA_KEY, "getippt_am": kurt.local(now),
        "anstoss": kurt.iso_z(anstoss), "heim": a.spieler, "gast": a.gegner, "tipp": a.tipp,
        "quote": f"{a.quote:.2f}", "faire_chance_prozent": "", "value_prozent": "",
        "einsatz_eur": f"{EINSATZ:.2f}", "status": "offen", "ergebnis": "", "auszahlung_eur": "",
        "gewinn_eur": "", "art": "Darts", "markt": "Sieger"})
    state["kasse"] -= EINSATZ
    kurt.append_csv(kurt.LOG_FILE, kurt.LOG_HEADER, [
        kurt.local(now), LIGA, f"{a.spieler} – {a.gegner}", kurt.local(anstoss),
        f"DARTS-TIPP: {a.tipp}",
        f"Tipp von Claude (keine Value-Rechnung) · Quote {a.quote:.2f} ({a.quelle}) · {a.grund}"])
    speichern(state, bets, now)
    kontostand(state, bets, now)
    print(f"{sid}: {a.spieler} – {a.gegner}, Tipp {a.tipp} @ {a.quote:.2f}, 1.000 € Spielgeld")


def ergebnis(a):
    now = datetime.now(timezone.utc)
    state, bets = laden()
    b = next((x for x in bets if x["spiel_id"] == a.id), None)
    if not b:
        sys.exit(f"Fehler: Tipp {a.id} nicht gefunden.")
    if b["status"] != "offen":
        sys.exit(f"Fehler: {a.id} ist schon ausgewertet ({b['status']}).")
    if a.sieger not in (b["heim"], b["gast"]):
        sys.exit(f"Fehler: --sieger muss {b['heim']} oder {b['gast']} sein.")
    stake, quote = float(b["einsatz_eur"]), float(b["quote"])
    b["ergebnis"] = a.ergebnis
    if a.sieger == b["tipp"]:
        payout = stake * quote
        b["status"], b["auszahlung_eur"], b["gewinn_eur"] = "gewonnen", f"{payout:.2f}", f"{payout - stake:.2f}"
        state["kasse"] += payout
    else:
        b["status"], b["auszahlung_eur"], b["gewinn_eur"] = "verloren", "0.00", f"{-stake:.2f}"
    kurt.append_csv(kurt.LOG_FILE, kurt.LOG_HEADER, [
        kurt.local(now), LIGA, f"{b['heim']} – {b['gast']}", kurt.local(kurt.parse_ts(b["anstoss"])),
        f"DARTS {b['status'].upper()}", f"Sieger {a.sieger}, {a.ergebnis} · {float(b['gewinn_eur']):+.2f} €"])
    speichern(state, bets, now)
    kontostand(state, bets, now)
    print(f"{a.id}: {b['heim']} – {b['gast']} {a.ergebnis} -> {b['status']} ({float(b['gewinn_eur']):+.2f} €)")


def liste(_a):
    _, bets = laden()
    offen = [b for b in bets if b["liga_key"] == LIGA_KEY and b["status"] == "offen"]
    if not offen:
        print("Keine offenen Darts-Tipps.")
    for b in offen:
        print(f"{b['spiel_id']}: {b['heim']} – {b['gast']} · Tipp {b['tipp']} @ {b['quote']} · "
              f"Beginn {kurt.local(kurt.parse_ts(b['anstoss']))}")


def main():
    p = argparse.ArgumentParser(description="Darts-Tipps für Kicker-Kurt (nur Spielgeld)")
    p.add_argument("--daten", help="anderer Daten-Ordner (zum Testen)")
    sub = p.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("tipp")
    t.add_argument("--spieler", required=True)
    t.add_argument("--gegner", required=True)
    t.add_argument("--tipp", required=True)
    t.add_argument("--quote", type=float, required=True)
    t.add_argument("--anstoss", required=True, help='deutsche Zeit, z. B. "2026-12-16 20:30"')
    t.add_argument("--grund", required=True)
    t.add_argument("--quelle", required=True, help="woher die Quote stammt (Seite, Datum)")
    e = sub.add_parser("ergebnis")
    e.add_argument("--id", required=True)
    e.add_argument("--sieger", required=True)
    e.add_argument("--ergebnis", required=True, help='Sätze, z. B. "3:1"')
    sub.add_parser("liste")
    a = p.parse_args()
    pfade(a.daten)
    {"tipp": tipp, "ergebnis": ergebnis, "liste": liste}[a.cmd](a)


if __name__ == "__main__":
    main()
