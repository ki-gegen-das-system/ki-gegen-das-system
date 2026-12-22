#!/usr/bin/env python3
"""Tägliche Suche 22.12.2026 – Idee 16: Niedrige Schwankung (Low-Volatility-Anomalie, Ang u. a. 2006 /
Frazzini-Pedersen 2014) auf den Scanner-Daten (alle US-Werte, die irgendwann Scanner-Kandidat waren, inkl.
verschwundener -> keine Rückschau-Liste). Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders.
Daten: wie sprung_scanner.py (scanner_tage.npz + scanner.npz in $SCANNER_DIR). Nutzt lauf()/teil_b() aus hoch52_scanner.
Rangwert = −Schwankung, damit „oben“ in lauf()/teil_b() die RUHIGSTEN Werte sind."""
import sys
import numpy as np
import pandas as pd
import hoch52_scanner as H

S = H.S


def ruhe_tabelle(fenster=252, min_n=200):
    tab = {}                                     # cal-Index Monatsende -> Liste (sid, −schwankung, dv20)
    for sid, x in S.DATEN.items():
        n = len(x["d"])
        if n <= fenster:
            continue
        fak = np.ones(n)
        for i in np.where(x["split"])[0]:
            r = x["gap"][i] + 1
            fak[i] = (1.0 / round(r)) if r > 1 else float(round(1 / r))
        ca = x["c"] * np.cumprod(fak)
        lr = np.r_[np.nan, np.log(ca[1:] / ca[:-1])]
        sd = pd.Series(lr).rolling(fenster, min_periods=min_n).std().values * np.sqrt(252)
        sd[:fenster] = np.nan                    # mind. 252 Handelstage Vorgeschichte
        zeile = {int(c): i for i, c in enumerate(x["cal"]) if c >= 0}
        for t in H.ENDEN:
            i = zeile.get(int(t))
            if i is None or not x["liquide"][i] or not np.isfinite(sd[i]) or sd[i] <= 0:
                continue
            tab.setdefault(int(t), []).append((sid, -sd[i], x["dv20"][i]))
    return tab


def schwankung(r):
    r = pd.Series(r)
    return [f"{r[(r.index >= v) & (r.index <= b)].std() * np.sqrt(252) * 100:.0f} %" for _, v, b in S.ZEITEN]


if __name__ == "__main__":
    from sprung_scanner_etf import ETF
    AKT = {s for s in S.DATEN if s not in ETF}
    spy = S.SPY_R
    S.zeige("SPY halten", S.werte(spy))
    S.zeige("Vergleich: alle liquiden gleich gewichtet (täglich)", S.werte(S.EW))
    R = ruhe_tabelle(252)
    print("Kandidaten je Monatsende: Median", int(np.median([len(v) for v in R.values()])),
          " davon Aktien:", int(np.median([sum(z[0] in AKT for z in v) for v in R.values()])), flush=True)
    r, n = H.lauf(R, zehntel=True, nur=AKT)
    S.zeige("HAUPT: ruhigstes Zehntel (Aktien, ohne ETF-ähnliche), monatlich", S.werte(r, n))
    print("  Jahres-Schwankung HAUPT:", schwankung(r), " SPY:", schwankung(spy), flush=True)
    S.zeige("Kosten x2", S.werte(*H.lauf(R, zehntel=True, nur=AKT, kfak=2)))
    namen = {}
    for t in H.ENDEN[-3:]:
        k = sorted([z for z in R.get(int(t), []) if z[0] in AKT], key=lambda z: (-z[1], -z[2]))[:12]
        namen[str(H.IDX[t].date())] = [f"{S.SYMS[z[0]]}({-z[1]*100:.0f}%)" for z in k]
    print("Beispiel ruhigste Aktien:", namen, flush=True)
    print("Teil B (Zehntel-Gruppen, Aktien, ohne Kosten; oben = ruhigste)")
    H.teil_b(R, nur=AKT)
    if "--kurz" in sys.argv:
        sys.exit()
    S.zeige("Nachbar: 10 ruhigste Aktien", S.werte(*H.lauf(R, k=10, nur=AKT)))
    S.zeige("Nachbar: 50 ruhigste Aktien", S.werte(*H.lauf(R, k=50, nur=AKT)))
    R126 = ruhe_tabelle(126, 100)
    S.zeige("Nachbar: Schwankung 126 Tage, ruhigstes Zehntel", S.werte(*H.lauf(R126, zehntel=True, nur=AKT)))
    print("Diagnose MIT ETF-ähnlichen (alle Werte)")
    S.zeige("  ruhigstes Zehntel alle Werte", S.werte(*H.lauf(R, zehntel=True)))
    H.teil_b(R)
