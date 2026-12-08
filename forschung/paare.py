#!/usr/bin/env python3
"""Tägliche Suche 08.12.2026 – Idee 1: Pairs Trading auf Tagesbasis (Regel siehe forschung/LOG.md, vorher festgelegt).
Forschung, keine Orders. Daten: forschung/daten/tage.npz (unbereinigt -> Splits werden herausgerechnet)."""
import sys
import numpy as np
import pandas as pd

D = np.load(__file__.rsplit("/", 1)[0] + "/daten/tage.npz")
PAARE = [("KO", "PEP"), ("V", "MA"), ("XOM", "CVX"), ("HD", "LOW"), ("UPS", "FDX"), ("MCD", "YUM"),
         ("JPM", "BAC"), ("GS", "MS"), ("WMT", "TGT")]
KOSTEN = 2e-4          # je Seite und Bein (große Aktien)
LEIHE = 0.005 / 252    # Leihgebühr pro Tag auf das leere Bein
SPLITS = [2, 3, 4, 5, 8, 10, 15, 20, 1 / 2, 1 / 3, 1 / 5, 1 / 10]


def kurse(sym, zeige=False):
    t = pd.to_datetime(D[sym + "_t"], unit="s")
    o, c = D[sym + "_o"].astype(float), D[sym + "_c"].astype(float)
    f = np.ones(len(c))
    for i in range(1, len(c)):
        r = c[i - 1] / o[i]          # > 1 bei Split (Kurs fällt über Nacht auf 1/k)
        if r > 1.6 or r < 0.62:
            k = min(SPLITS, key=lambda s: abs(np.log(r / s)))
            if abs(np.log(r / k)) < 0.12:
                f[i:] *= k
                if zeige:
                    print(f"  Split {sym} {t[i].date()} Faktor {k:g}")
    return pd.DataFrame({"o": o * f, "c": c * f}, index=t.normalize())


def paar(a, b, rb=60, ein=2.0, aus=0.0, maxtage=20, kosten=KOSTEN):
    A, B = kurse(a), kurse(b)
    idx = A.index.intersection(B.index)
    A, B = A.loc[idx], B.loc[idx]
    s = np.log(A.c / B.c)
    z = ((s - s.rolling(rb).mean()) / s.rolling(rb).std()).values
    n = len(idx)
    sig = np.zeros(n)            # gewünschte Position nach Schluss von Tag t (+1 = A lang, B leer)
    p, alt = 0, 0
    for t in range(n):
        if np.isnan(z[t]):
            continue
        if p == 0:
            if z[t] > ein:
                p, alt = -1, 0
            elif z[t] < -ein:
                p, alt = 1, 0
        else:
            alt += 1
            if (p == 1 and z[t] > -aus) or (p == -1 and z[t] < aus) or alt >= maxtage:
                p = 0
        sig[t] = p
    pos = np.r_[0, sig[:-1]]     # ausgeführt am nächsten Eröffnungskurs
    ra = np.r_[A.o.values[1:] / A.o.values[:-1] - 1, 0]   # Eröffnung t -> Eröffnung t+1
    rbb = np.r_[B.o.values[1:] / B.o.values[:-1] - 1, 0]
    ret = pos * 0.5 * (ra - rbb)
    ret -= np.abs(np.diff(np.r_[0, pos])) * kosten          # 2 Beine x 0,5 Gewicht x Kosten
    ret -= np.abs(pos) * 0.5 * LEIHE
    return pd.Series(ret, index=idx), pd.Series(np.abs(np.diff(np.r_[0, pos])) > 0, index=idx) & (pos != 0)


def zeitraum(r, von, bis):
    return r[(r.index >= von) & (r.index <= bis)]


def kennzahlen(r):
    sh = r.mean() / r.std() * np.sqrt(252) if r.std() > 0 else 0
    jahre = r.groupby(r.index.year).sum()
    return sh, r.sum(), (jahre > 0).mean(), jahre


def lauf(rb=60, ein=2.0, aus=0.0, kosten=KOSTEN, detail=False):
    rs, ns = [], []
    for a, b in PAARE:
        r, e = paar(a, b, rb, ein, aus, kosten=kosten)
        rs.append(r)
        ns.append(e)
    R = pd.concat(rs, axis=1).fillna(0)
    port = R.mean(axis=1)
    N = pd.concat(ns, axis=1).fillna(False).sum(axis=1)
    out = {}
    for name, von, bis in [("Entw 16-22", "2016-01-01", "2022-12-31"), ("Prüf 23-24", "2023-01-01", "2024-12-31"),
                           ("Rest 25-26", "2025-01-01", "2026-12-31")]:
        r = zeitraum(port, von, bis)
        sh, summe, jp, jahre = kennzahlen(r)
        out[name] = (sh, summe, jp, int(zeitraum(N, von, bis).sum()), jahre)
    if detail:
        for (a, b), r in zip(PAARE, rs):
            print(f"  {a}/{b}: Entw Sharpe {kennzahlen(zeitraum(r,'2016','2022-12-31'))[0]:+.2f}  "
                  f"Prüf {kennzahlen(zeitraum(r,'2023','2024-12-31'))[0]:+.2f}  Rest {kennzahlen(zeitraum(r,'2025','2026-12-31'))[0]:+.2f}")
    return out


def zeige(titel, out):
    print(titel)
    for k, (sh, summe, jp, n, jahre) in out.items():
        print(f"  {k}: Sharpe {sh:+.2f}  Summe {summe*100:+.1f} %  Jahre im Plus {jp*100:.0f} %  Trades {n}  "
              + " ".join(f"{y}:{v*100:+.1f}" for y, v in jahre.items()))


if __name__ == "__main__":
    for a, b in PAARE:
        kurse(a, True), kurse(b, True)
    spy = kurse("SPY")
    rs = spy.o.pct_change().shift(-1).fillna(0)
    for von, bis in [("2016", "2022-12-31"), ("2023", "2024-12-31"), ("2025", "2026-12-31")]:
        print(f"SPY halten {von}-{bis[:4]}: Sharpe {kennzahlen(zeitraum(rs, von, bis))[0]:+.2f}")
    zeige("HAUPTREGEL rb60 ein2.0 aus0", lauf(detail=True))
    zeige("Kosten x2", lauf(kosten=2 * KOSTEN))
    for rb, ein, aus in [(40, 2.0, 0), (90, 2.0, 0), (60, 1.5, 0), (60, 2.5, 0), (60, 2.0, 0.5)]:
        zeige(f"Nachbar rb{rb} ein{ein} aus{aus}", lauf(rb, ein, aus))
