#!/usr/bin/env python3
"""Tägliche Suche 23.12.2026 – Idee 17: Kurzfristige Umkehr 1 Monat (Jegadeesh 1990 / Lehmann 1990) auf den
Scanner-Daten (alle US-Werte, die irgendwann Scanner-Kandidat waren, inkl. verschwundener -> keine Rückschau-Liste).
Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders.
Daten: wie sprung_scanner.py (scanner_tage.npz + scanner.npz in $SCANNER_DIR). Nutzt lauf()/teil_b() aus hoch52_scanner.
Rangwert = −Monatsrendite, damit „oben“ in lauf()/teil_b() die größten VERLIERER sind."""
import sys
import numpy as np
import hoch52_scanner as H

S = H.S


def umkehr_tabelle(tage=21, auslassen=0, vorlauf=252):
    tab = {}                                     # cal-Index Monatsende -> Liste (sid, −rendite, dv20)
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
        for t in H.ENDEN:
            i = zeile.get(int(t))
            if i is None or i < vorlauf or not x["liquide"][i]:
                continue
            a, b = ca[i - auslassen], ca[i - auslassen - tage]
            if not (np.isfinite(a) and np.isfinite(b)) or b <= 0:
                continue
            tab.setdefault(int(t), []).append((sid, -(a / b - 1), x["dv20"][i]))
    return tab


if __name__ == "__main__":
    from sprung_scanner_etf import ETF
    AKT = {s for s in S.DATEN if s not in ETF}
    S.zeige("SPY halten", S.werte(S.SPY_R))
    S.zeige("Vergleich: alle liquiden gleich gewichtet (täglich)", S.werte(S.EW))
    R = umkehr_tabelle()
    print("Kandidaten je Monatsende: Median", int(np.median([len(v) for v in R.values()])),
          " davon Aktien:", int(np.median([sum(z[0] in AKT for z in v) for v in R.values()])), flush=True)
    r, n = H.lauf(R, zehntel=True, nur=AKT)
    S.zeige("HAUPT: Verlierer-Zehntel des Monats (Aktien), monatlich", S.werte(r, n))
    S.zeige("Kosten x2", S.werte(*H.lauf(R, zehntel=True, nur=AKT, kfak=2)))
    jahre = (1 + r).groupby(r.index.year).prod() - 1
    print("  Jahre HAUPT:", {int(j): f"{v*100:+.0f} %" for j, v in jahre.items()}, flush=True)
    namen = {}
    for t in H.ENDEN[-3:]:
        k = sorted([z for z in R.get(int(t), []) if z[0] in AKT], key=lambda z: (-z[1], -z[2]))[:10]
        namen[str(H.IDX[t].date())] = [f"{S.SYMS[z[0]]}({-z[1]*100:.0f}%)" for z in k]
    print("Beispiel größte Verlierer:", namen, flush=True)
    print("Teil B (Zehntel-Gruppen, Aktien, ohne Kosten; oben = Verlierer, unten = Gewinner)")
    H.teil_b(R, nur=AKT)
    if "--kurz" in sys.argv:
        sys.exit()
    S.zeige("Nachbar: 10 größte Verlierer", S.werte(*H.lauf(R, k=10, nur=AKT)))
    S.zeige("Nachbar: Rendite 10 Tage, Zehntel", S.werte(*H.lauf(umkehr_tabelle(10), zehntel=True, nur=AKT)))
    S.zeige("Nachbar: 21 Tage ohne letzten Tag, Zehntel",
            S.werte(*H.lauf(umkehr_tabelle(21, 1), zehntel=True, nur=AKT)))
    print("Diagnose MIT ETF-ähnlichen (alle Werte)")
    S.zeige("  Verlierer-Zehntel alle Werte", S.werte(*H.lauf(R, zehntel=True)))
    H.teil_b(R)
