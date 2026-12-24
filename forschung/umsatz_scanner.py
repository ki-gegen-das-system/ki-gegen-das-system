#!/usr/bin/env python3
"""Tägliche Suche 24.12.2026 – Idee 18: Umsatz-Schock / „High-Volume Return Premium“ (Gervais/Kaniel/Mingelgrin 2001)
auf den Scanner-Daten (alle US-Werte, die irgendwann Scanner-Kandidat waren, inkl. verschwundener -> keine Rückschau-Liste).
Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders.
Daten: wie sprung_scanner.py (scanner_tage.npz + scanner.npz in $SCANNER_DIR). Nutzt lauf()/teil_b() aus hoch52_scanner.
Rangwert = Umsatz-Schock, „oben“ in lauf()/teil_b() = größter Schock."""
import sys
import numpy as np
import hoch52_scanner as H

S = H.S


def schock_tabelle(kurz=21, lang=231, vorlauf=252, nur_plus=False):
    tab = {}                                     # cal-Index Monatsende -> Liste (sid, schock, dv20)
    for sid, x in S.DATEN.items():
        n = len(x["d"])
        if n <= vorlauf:
            continue
        dv = np.nan_to_num(x["dv"], nan=0.0)
        kum = np.r_[0.0, np.cumsum(dv)]
        if nur_plus:                              # split-bereinigter Schluss für die Monatsrendite
            fak = np.ones(n)
            for i in np.where(x["split"])[0]:
                r = x["gap"][i] + 1
                fak[i] = (1.0 / round(r)) if r > 1 else float(round(1 / r))
            ca = x["c"] * np.cumprod(fak)
        zeile = {int(c): i for i, c in enumerate(x["cal"]) if c >= 0}
        for t in H.ENDEN:
            i = zeile.get(int(t))
            if i is None or i < vorlauf or not x["liquide"][i] or i - kurz - lang + 1 < 0:
                continue
            a = (kum[i + 1] - kum[i + 1 - kurz]) / kurz              # Tage i-kurz+1 … i
            b = (kum[i + 1 - kurz] - kum[i + 1 - kurz - lang]) / lang  # die lang Tage davor
            if not (b > 0 and np.isfinite(a)):
                continue
            if nur_plus:
                c1, c0 = ca[i], ca[i - 21]
                if not (np.isfinite(c1) and np.isfinite(c0) and c0 > 0 and c1 / c0 - 1 > 0):
                    continue
            tab.setdefault(int(t), []).append((sid, a / b, x["dv20"][i]))
    return tab


if __name__ == "__main__":
    from sprung_scanner_etf import ETF
    AKT = {s for s in S.DATEN if s not in ETF}
    S.zeige("SPY halten", S.werte(S.SPY_R))
    S.zeige("Vergleich: alle liquiden gleich gewichtet (täglich)", S.werte(S.EW))
    R = schock_tabelle()
    print("Kandidaten je Monatsende: Median", int(np.median([len(v) for v in R.values()])),
          " davon Aktien:", int(np.median([sum(z[0] in AKT for z in v) for v in R.values()])),
          " Schock Median", round(float(np.median([z[1] for v in R.values() for z in v])), 2), flush=True)
    r, n = H.lauf(R, zehntel=True, nur=AKT)
    S.zeige("HAUPT: Zehntel mit größtem Umsatz-Schock (Aktien), monatlich", S.werte(r, n))
    S.zeige("Kosten x2", S.werte(*H.lauf(R, zehntel=True, nur=AKT, kfak=2)))
    jahre = (1 + r).groupby(r.index.year).prod() - 1
    print("  Jahre HAUPT:", {int(j): f"{v*100:+.0f} %" for j, v in jahre.items()}, flush=True)
    namen = {}
    for t in H.ENDEN[-3:]:
        k = sorted([z for z in R.get(int(t), []) if z[0] in AKT], key=lambda z: (-z[1], -z[2]))[:10]
        namen[str(H.IDX[t].date())] = [f"{S.SYMS[z[0]]}(x{z[1]:.1f})" for z in k]
    print("Beispiel größter Schock:", namen, flush=True)
    print("Teil B (Zehntel-Gruppen, Aktien, ohne Kosten; oben = größter Schock, unten = kleinster)")
    H.teil_b(R, nur=AKT)
    if "--kurz" in sys.argv:
        sys.exit()
    S.zeige("Nachbar: 50 Werte mit größtem Schock", S.werte(*H.lauf(R, k=50, nur=AKT)))
    S.zeige("Nachbar: Schock 5 Tage, Zehntel", S.werte(*H.lauf(schock_tabelle(5), zehntel=True, nur=AKT)))
    S.zeige("Nachbar: nur Monatsrendite > 0, Zehntel",
            S.werte(*H.lauf(schock_tabelle(nur_plus=True), zehntel=True, nur=AKT)))
    print("Diagnose MIT ETF-ähnlichen (alle Werte)")
    S.zeige("  Schock-Zehntel alle Werte", S.werte(*H.lauf(R, zehntel=True)))
    H.teil_b(R)
