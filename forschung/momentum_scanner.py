#!/usr/bin/env python3
"""Tägliche Suche 21.12.2026 – Idee 15: Querschnitts-Momentum 12−1 (Jegadeesh/Titman 1993) auf den Scanner-Daten
(alle US-Werte, die irgendwann Scanner-Kandidat waren, inkl. verschwundener -> keine Rückschau-Liste).
Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders.
Daten: wie sprung_scanner.py (scanner_tage.npz + scanner.npz in $SCANNER_DIR). Nutzt lauf()/teil_b() aus hoch52_scanner."""
import sys
import numpy as np
import hoch52_scanner as H

S = H.S


def momentum_tabelle(lang=252, kurz=21):
    tab = {}                                     # cal-Index Monatsende -> Liste (sid, momentum, dv20)
    for sid, x in S.DATEN.items():
        n = len(x["d"])
        if n <= lang:
            continue
        fak = np.ones(n)
        for i in np.where(x["split"])[0]:
            r = x["gap"][i] + 1
            fak[i] = (1.0 / round(r)) if r > 1 else float(round(1 / r))
        ca = x["c"] * np.cumprod(fak)
        mom = np.full(n, np.nan)
        mom[lang:] = ca[lang - kurz:n - kurz] / ca[:n - lang] - 1
        zeile = {int(c): i for i, c in enumerate(x["cal"]) if c >= 0}
        for t in H.ENDEN:
            i = zeile.get(int(t))
            if i is None or not x["liquide"][i] or not np.isfinite(mom[i]):
                continue
            tab.setdefault(int(t), []).append((sid, mom[i], x["dv20"][i]))
    return tab


if __name__ == "__main__":
    S.zeige("SPY halten", S.werte(S.SPY_R))
    S.zeige("Vergleich: alle liquiden gleich gewichtet (täglich)", S.werte(S.EW))
    M12 = momentum_tabelle(252, 21)
    print("Kandidaten je Monatsende: Median", int(np.median([len(v) for v in M12.values()])), flush=True)
    r, n = H.lauf(M12)
    S.zeige("HAUPT: 10 stärkste Momentum 12−1, monatlich", S.werte(r, n))
    S.zeige("Kosten x2", S.werte(*H.lauf(M12, kfak=2)))
    namen = {}
    for t in H.ENDEN[-6:]:
        k = sorted(M12.get(int(t), []), key=lambda z: (-z[1], -z[2]))[:10]
        namen[str(H.IDX[t].date())] = [f"{S.SYMS[z[0]]}({z[1]*100:+.0f}%)" for z in k]
    print("Beispiel-Auswahl letzte Monate:", namen, flush=True)
    print("Teil B (Zehntel-Gruppen, ohne Kosten)")
    H.teil_b(M12)
    if "--kurz" in sys.argv:
        sys.exit()
    S.zeige("Nachbar: 20 Werte", S.werte(*H.lauf(M12, k=20)))
    S.zeige("Nachbar: oberstes Zehntel gleich gewichtet", S.werte(*H.lauf(M12, zehntel=True)))
    M6 = momentum_tabelle(126, 21)
    S.zeige("Nachbar: 6−1-Momentum", S.werte(*H.lauf(M6)))
    from sprung_scanner_etf import ETF
    nur = {s for s in S.DATEN if s not in ETF}
    print(f"Diagnose ohne ETF-ähnliche ({len(ETF)} raus)")
    S.zeige("  HAUPT ohne ETF-ähnliche", S.werte(*H.lauf(M12, nur=nur)))
    H.teil_b(M12, nur=nur)
