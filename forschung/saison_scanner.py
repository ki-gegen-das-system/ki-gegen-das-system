#!/usr/bin/env python3
"""Tägliche Suche 24.12.2026 (2. Idee) – Idee 19: Saisonalität im Querschnitt (Heston/Sadka 2008) auf den Scanner-Daten
(alle US-Werte, die irgendwann Scanner-Kandidat waren, inkl. verschwundener -> keine Rückschau-Liste).
Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders.
Daten: wie sprung_scanner.py (scanner_tage.npz + scanner.npz in $SCANNER_DIR). Nutzt lauf()/teil_b() aus hoch52_scanner.
Rangwert = Ø Rendite im kommenden Kalendermonat in früheren Jahren; „oben“ = höchster Saison-Wert."""
import sys
import numpy as np
import hoch52_scanner as H

S = H.S
# Monatsenden mit (Jahr, Monat); ENDEN_ALLE inkl. letztem Monatsende des Kalenders nicht nötig (ENDEN reicht)
YM = [(int(H.IDX[t].year), int(H.IDX[t].month)) for t in H.ENDEN]


def saison_tabelle(min_jahre=1, nur_letztes=False, vorlauf=252):
    tab = {}
    for sid, x in S.DATEN.items():
        n = len(x["d"])
        if n <= vorlauf:
            continue
        fak = np.ones(n)
        for i in np.where(x["split"])[0]:
            r = x["gap"][i] + 1
            fak[i] = (1.0 / round(r)) if r > 1 else float(round(1 / r))
        ca = x["c"] * np.cumprod(fak)
        zeile = {int(c): i for i, c in enumerate(x["cal"]) if c >= 0}
        # Monatsrenditen dieses Werts: (Jahr, Monat) -> Rendite (Ende Vormonat -> Ende Monat)
        mret = {}
        for j in range(1, len(H.ENDEN)):
            a, b = zeile.get(int(H.ENDEN[j - 1])), zeile.get(int(H.ENDEN[j]))
            if a is None or b is None or not (ca[a] > 0 and np.isfinite(ca[b])):
                continue
            mret[YM[j]] = ca[b] / ca[a] - 1
        for j, t in enumerate(H.ENDEN):
            i = zeile.get(int(t))
            if i is None or i < vorlauf or not x["liquide"][i]:
                continue
            y, m = YM[j]
            fy, fm = (y + 1, 1) if m == 12 else (y, m + 1)          # kommender Monat
            frueher = [mret[(yy, fm)] for yy in range(2018, fy) if (yy, fm) in mret]
            if nur_letztes:
                frueher = [mret[(fy - 1, fm)]] if (fy - 1, fm) in mret else []
            if len(frueher) < min_jahre:
                continue
            tab.setdefault(int(t), []).append((sid, float(np.mean(frueher)), x["dv20"][i]))
    return tab


if __name__ == "__main__":
    from sprung_scanner_etf import ETF
    AKT = {s for s in S.DATEN if s not in ETF}
    S.zeige("SPY halten", S.werte(S.SPY_R))
    S.zeige("Vergleich: alle liquiden gleich gewichtet (täglich)", S.werte(S.EW))
    R = saison_tabelle()
    print("Kandidaten je Monatsende: Median", int(np.median([len(v) for v in R.values()])),
          " davon Aktien:", int(np.median([sum(z[0] in AKT for z in v) for v in R.values()])),
          " erstes Monatsende mit Kandidaten:", H.IDX[min(R)].date(), flush=True)
    r, n = H.lauf(R, zehntel=True, nur=AKT)
    S.zeige("HAUPT: Zehntel mit höchstem Saison-Wert (Aktien), monatlich", S.werte(r, n))
    S.zeige("Kosten x2", S.werte(*H.lauf(R, zehntel=True, nur=AKT, kfak=2)))
    jahre = (1 + r).groupby(r.index.year).prod() - 1
    print("  Jahre HAUPT:", {int(j): f"{v*100:+.0f} %" for j, v in jahre.items()}, flush=True)
    namen = {}
    for t in H.ENDEN[-3:]:
        k = sorted([z for z in R.get(int(t), []) if z[0] in AKT], key=lambda z: (-z[1], -z[2]))[:8]
        namen[str(H.IDX[t].date())] = [f"{S.SYMS[z[0]]}({z[1]*100:+.0f}%)" for z in k]
    print("Beispiel höchster Saison-Wert:", namen, flush=True)
    print("Teil B (Zehntel-Gruppen, Aktien, ohne Kosten; oben = höchster Saison-Wert, unten = niedrigster)")
    H.teil_b(R, nur=AKT)
    if "--kurz" in sys.argv:
        sys.exit()
    S.zeige("Nachbar: mind. 2 Vorjahre, Zehntel", S.werte(*H.lauf(saison_tabelle(2), zehntel=True, nur=AKT)))
    S.zeige("Nachbar: 50 Werte", S.werte(*H.lauf(R, k=50, nur=AKT)))
    S.zeige("Nachbar: nur letztes Jahr (Monat vor 12 Monaten), Zehntel",
            S.werte(*H.lauf(saison_tabelle(nur_letztes=True), zehntel=True, nur=AKT)))
    print("Diagnose MIT ETF-ähnlichen (alle Werte)")
    S.zeige("  Saison-Zehntel alle Werte", S.werte(*H.lauf(R, zehntel=True)))
    H.teil_b(R)
