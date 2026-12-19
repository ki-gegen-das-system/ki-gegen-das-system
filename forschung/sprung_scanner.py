#!/usr/bin/env python3
"""Tägliche Suche 19.12.2026 – Idee 14: Sprung-Drift (Regel von Idee 12, unverändert) auf den Scanner-Daten
(Tageskerzen aller US-Aktien, die irgendwann Scanner-Kandidat waren, inkl. verschwundener) -> keine Rückschau-Liste.
Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders.
Daten: scanner_tage.npz (Workflow „Forschung: Daten übertragen“, teil=scanner) in $SCANNER_DIR (Standard /home/claude/fl/daten).
Kurse unbereinigt -> Splits/Zusammenlegungen werden erkannt und herausgerechnet."""
import os
import sys
import numpy as np
import pandas as pd

DIR = os.environ.get("SCANNER_DIR", "/home/claude/fl/daten")
ZEITEN = [("Entw 18-22", "2018-01-01", "2022-12-31"), ("Prüf 23-24", "2023-01-01", "2024-12-31"),
          ("Rest 25-26", "2025-01-01", "2026-12-31")]

T = np.load(os.path.join(DIR, "scanner_tage.npz"))
DS, X = T["ds"].astype(np.int64), T["ohlcv"].astype(np.float64)
SYMS = np.load(os.path.join(DIR, "scanner.npz"))["syms"]
order = np.lexsort((DS[:, 0], DS[:, 1]))
DS, X = DS[order], X[order]
SPY_ID = int(np.where(SYMS == "SPY")[0][0])
CAL = np.unique(DS[DS[:, 1] == SPY_ID, 0])
CAL = CAL[CAL >= (np.datetime64("2018-01-01") - np.datetime64("1970-01-01")).astype(int)]
NC = len(CAL)
IDX = pd.to_datetime(CAL, unit="D")
POS = {int(d): i for i, d in enumerate(CAL)}
grenzen = np.r_[0, np.where(np.diff(DS[:, 1]) != 0)[0] + 1, len(DS)]
print(f"Scanner-Tageskerzen: {len(DS)} Zeilen, {len(grenzen) - 1} Aktien, Kalender {IDX[0].date()} – {IDX[-1].date()}",
      flush=True)

STATS = {"splits": 0}


def symbol_daten(a, b):
    d = DS[a:b, 0]
    o, h, l, c, v = (X[a:b, k] for k in range(5))
    n = len(d)
    pc = np.r_[np.nan, c[:-1]]
    r = o / pc
    # Split-Erkennung: Sprung über Nacht ≈ k oder 1/k (k ganzzahlig) und Dollar-Umsatz bleibt ähnlich
    fak = np.ones(n)                       # Faktor für die Rendite über die Nacht vor Zeile i
    split = np.zeros(n, bool)
    dv = v * c
    for i in np.where((r > 1.7) | (r < 0.6))[0]:
        k = round(r[i]) if r[i] > 1 else round(1 / r[i])
        if k < 2:
            continue
        nah = abs(r[i] / k - 1) < 0.1 if r[i] > 1 else abs(r[i] * k - 1) < 0.1
        vor, nach = dv[max(0, i - 20):i], dv[i:i + 10]
        if not nah or len(vor) < 5 or len(nach) < 3:
            continue
        q = np.median(nach) / max(np.median(vor), 1.0)
        if 0.4 <= q <= 2.5:
            fak[i] = (1.0 / k) if r[i] > 1 else float(k)
            split[i] = True
    STATS["splits"] += int(split.sum())
    # Rendite Eröffnung i -> Eröffnung i+1 (bereinigt), letzte Zeile: Eröffnung -> Schluss
    ro = np.empty(n)
    ro[:-1] = o[1:] / o[:-1] * fak[1:] - 1
    ro[-1] = c[-1] / o[-1] - 1
    # Kennzahlen nur aus Vortagen
    tr = np.maximum(h - l, np.maximum(np.abs(h - pc), np.abs(l - pc)))
    tr[0] = h[0] - l[0]
    s = pd.Series
    atr14 = s(tr).rolling(14).mean().shift(1).values
    av14 = s(v).rolling(14).mean().shift(1).values
    dv20 = s(dv).rolling(20, min_periods=20).mean().shift(1).values
    liquide = (pc > 10) & (dv20 > 20e6) & (av14 > 1e6) & (atr14 > 0.5) & ~split
    return dict(d=d, o=o, c=c, ro=ro, gap=r - 1, dv=dv, dv20=dv20, liquide=liquide, split=split)


# alles einmal vorbereiten
DATEN = {}
EW_SUM, EW_N = np.zeros(NC), np.zeros(NC)
for j in range(len(grenzen) - 1):
    a, b = grenzen[j], grenzen[j + 1]
    sid = int(DS[a, 1])
    if b - a < 30:
        continue
    x = symbol_daten(a, b)
    cal = np.array([POS.get(int(d), -1) for d in x["d"]])
    x["cal"] = cal
    DATEN[sid] = x
    # Vergleich: alle liquiden gleich gewichtet (Aktie zählt am Tag i, wenn sie am Tag i liquide ist)
    ok = x["liquide"] & (cal >= 0) & np.isfinite(x["ro"])
    np.add.at(EW_SUM, cal[ok], x["ro"][ok])
    np.add.at(EW_N, cal[ok], 1)
EW = pd.Series(np.where(EW_N > 0, EW_SUM / np.maximum(EW_N, 1), 0.0), index=IDX)
SPY = DATEN[SPY_ID]
SPY_R = pd.Series(0.0, index=IDX)
m = SPY["cal"] >= 0
SPY_R.iloc[SPY["cal"][m]] = SPY["ro"][m]
print(f"Splits erkannt: {STATS['splits']}; liquide Aktien pro Tag: Median {int(np.median(EW_N))}, "
      f"min {int(EW_N.min())}, max {int(EW_N.max())}", flush=True)


def ereignisse(schwelle=0.05, vol=2.0, H=20):
    ev = []
    for sid, x in DATEN.items():
        if sid == SPY_ID:
            continue
        g = x["liquide"] & (x["gap"] > schwelle)
        if vol:
            g &= x["dv"] >= vol * x["dv20"]
        for i in np.where(g)[0]:
            e = i + 1
            if e >= len(x["d"]) or x["cal"][e] < 0 or x["cal"][i] < 0:
                continue
            ende = min(e + H, len(x["d"]))   # Ausstieg Eröffnung Zeile e+H (oder letzte Zeile)
            pfad_cal = x["cal"][e:ende]
            pfad_r = x["ro"][e:ende]
            if (pfad_cal < 0).any():
                continue
            o_aus = x["o"][ende] if ende < len(x["d"]) else x["c"][-1]
            ev.append(dict(sid=sid, t=x["cal"][i], e=x["cal"][e], gap=x["gap"][i], pcal=pfad_cal, pr=pfad_r,
                           o_ein=x["o"][e], o_aus=o_aus, voll=(ende - e) == H))
    return ev


def lauf(schwelle=0.05, vol=2.0, H=20, kfak=1.0, slots=10):
    ev = ereignisse(schwelle, vol, H)
    nach_tag = {}
    for z in ev:
        nach_tag.setdefault(z["e"], []).append(z)
    ret = np.zeros(NC)
    trades = np.zeros(NC)
    aktiv = []                              # (letzter_cal_index, sid)
    for t in range(NC):
        aktiv = [(x, s) for x, s in aktiv if x >= t]
        if t in nach_tag:
            besetzt = {s for _, s in aktiv}
            for z in sorted(nach_tag[t], key=lambda q: -q["gap"]):
                if len(aktiv) >= slots:
                    break
                if z["sid"] in besetzt:
                    continue
                w = 1.0 / slots
                np.add.at(ret, z["pcal"], w * z["pr"])
                k_ein = (0.01 / z["o_ein"] + 2e-4) * kfak
                k_aus = (0.01 / z["o_aus"] + 2e-4) * kfak
                ret[z["pcal"][0]] -= w * k_ein
                ret[z["pcal"][-1]] -= w * k_aus
                aktiv.append((int(z["pcal"][-1]), z["sid"]))
                besetzt.add(z["sid"])
                trades[t] += 1
    return pd.Series(ret, index=IDX), pd.Series(trades, index=IDX)


def werte(ret, ein=None):
    out = {}
    for name, von, bis in ZEITEN:
        r = ret[(ret.index >= von) & (ret.index <= bis)]
        konto = (1 + r).cumprod()
        sh = r.mean() / r.std() * np.sqrt(252) if r.std() > 0 else 0
        dd = (konto / konto.cummax() - 1).min()
        jahre = r.groupby(r.index.year).apply(lambda q: (1 + q).prod() - 1)
        n = int(ein[(ein.index >= von) & (ein.index <= bis)].sum()) if ein is not None else 0
        out[name] = (sh, konto.iloc[-1] - 1, (jahre > 0).mean(), n, jahre, dd)
    return out


def zeige(titel, out):
    print(titel, flush=True)
    for k, (sh, end, jp, n, jahre, dd) in out.items():
        print(f"  {k}: Sharpe {sh:+.2f}  Endwert {end*100:+.0f} %  Jahre+ {jp*100:.0f} %  Trades {n}  "
              f"Einbruch {dd*100:.0f} %  " + " ".join(f"{y}:{v*100:+.0f}" for y, v in jahre.items()), flush=True)


def teil_b(schwelle=0.05, vol=2.0, H=20):
    spy_kum = np.r_[0, np.cumsum(np.log1p(SPY_R.values))]
    rows = []
    for z in ereignisse(schwelle, vol, H):
        if not z["voll"]:
            continue
        roh = np.prod(1 + z["pr"]) - 1
        a, b = z["pcal"][0], z["pcal"][-1] + 1
        markt = np.exp(spy_kum[b] - spy_kum[a]) - 1
        rows.append((IDX[z["t"]], SYMS[z["sid"]], z["gap"], roh, roh - markt))
    df = pd.DataFrame(rows, columns=["tag", "aktie", "sprung", "roh", "ueber"]).set_index("tag")
    for name, von, bis in ZEITEN:
        q = df[(df.index >= von) & (df.index <= bis)]
        if len(q):
            print(f"  {name}: Ereignisse {len(q)}  Überrendite Ø {q.ueber.mean()*100:+.2f} %  Median "
                  f"{q.ueber.median()*100:+.2f} %  Treffer {(q.ueber > 0).mean()*100:.0f} %  t-Wert "
                  f"{q.ueber.mean() / q.ueber.std() * np.sqrt(len(q)):+.2f}  (ohne obere/untere 1 %: Ø "
                  f"{q.ueber.clip(q.ueber.quantile(.01), q.ueber.quantile(.99)).mean()*100:+.2f} %)", flush=True)
    return df


if __name__ == "__main__":
    zeige("SPY halten", werte(SPY_R))
    zeige("Vergleich: alle liquiden Aktien gleich gewichtet (täglich)", werte(EW))
    zeige("HAUPT: Sprung > 5 %, Umsatz >= 2x, 20 Tage halten, 10 Plätze", werte(*lauf()))
    zeige("Kosten x2", werte(*lauf(kfak=2)))
    print("Teil B: Überrendite je Ereignis gegen SPY (Hauptregel, ohne Kosten, ohne Plätze-Limit)")
    df = teil_b()
    print("  größte Beiträge Prüf:", df[(df.index >= "2023")].groupby("aktie").ueber.sum().nlargest(5).round(2).to_dict())
    if "--kurz" in sys.argv:
        sys.exit()
    zeige("Nachbar: Sprung > 3 %", werte(*lauf(schwelle=0.03)))
    zeige("Nachbar: Sprung > 8 %", werte(*lauf(schwelle=0.08)))
    zeige("Nachbar: 10 Tage halten", werte(*lauf(H=10)))
    zeige("Nachbar: 40 Tage halten", werte(*lauf(H=40)))
    zeige("Nachbar: ohne Umsatz-Bedingung", werte(*lauf(vol=0)))
    zeige("Nachbar: Umsatz >= 3x", werte(*lauf(vol=3.0)))
