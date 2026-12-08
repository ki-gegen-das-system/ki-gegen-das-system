#!/usr/bin/env python3
"""Tägliche Suche 08.12.2026 – Idee 2: kurzfristige Umkehr (RSI 2) auf Tagesbasis, ETFs, mit 200-Tage-Filter.
Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders."""
import numpy as np
import pandas as pd
from paare import kurse, kennzahlen, zeitraum

WERTE = ["SPY", "QQQ", "IWM", "DIA", "XLK", "XLF", "XLE", "XLV", "XLY", "XLI", "XLP", "XLU", "XLB", "XLRE"]


def rsi(c, n):
    d = c.diff()
    auf = d.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean()
    ab = (-d.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    return 100 - 100 / (1 + auf / ab.replace(0, np.nan))


def wert(sym, n=2, grenze=10, ausma=5, filt=True, maxtage=10, kosten=1e-4):
    P = kurse(sym)
    c = P.c
    r = rsi(c, n).values
    ma200 = c.rolling(200).mean().values
    maa = c.rolling(ausma).mean().values
    cv = c.values
    sig = np.zeros(len(c))
    p, alt = 0, 0
    for t in range(len(c)):
        if np.isnan(ma200[t]) or np.isnan(r[t]):
            continue
        if p == 0:
            if r[t] < grenze and (cv[t] > ma200[t] or not filt):
                p, alt = 1, 0
        else:
            alt += 1
            if cv[t] > maa[t] or alt >= maxtage:
                p = 0
        sig[t] = p
    pos = np.r_[0, sig[:-1]]
    ro = np.r_[P.o.values[1:] / P.o.values[:-1] - 1, 0]
    d = np.abs(np.diff(np.r_[0, pos]))
    ret = pos * ro - d * kosten
    return pd.Series(ret, index=P.index), pd.Series((np.diff(np.r_[0, pos]) > 0), index=P.index)


def lauf(detail=False, **kw):
    rs, es = zip(*[wert(s, **kw) for s in WERTE])
    port = pd.concat(rs, axis=1).fillna(0).mean(axis=1)
    E = pd.concat(es, axis=1).fillna(False).sum(axis=1)
    out = {}
    for name, von, bis in [("Entw 16-22", "2016-01-01", "2022-12-31"), ("Prüf 23-24", "2023-01-01", "2024-12-31"),
                           ("Rest 25-26", "2025-01-01", "2026-12-31")]:
        r = zeitraum(port, von, bis)
        sh, summe, jp, jahre = kennzahlen(r)
        out[name] = (sh, summe, jp, int(zeitraum(E, von, bis).sum()), jahre)
    if detail:
        for s, r in zip(WERTE, rs):
            print(f"  {s}: Entw {kennzahlen(zeitraum(r,'2016','2022-12-31'))[0]:+.2f}  "
                  f"Prüf {kennzahlen(zeitraum(r,'2023','2024-12-31'))[0]:+.2f}  Rest {kennzahlen(zeitraum(r,'2025','2026-12-31'))[0]:+.2f}")
    return out, port


def zeige(titel, out):
    print(titel)
    for k, (sh, summe, jp, n, jahre) in out.items():
        print(f"  {k}: Sharpe {sh:+.2f}  Summe {summe*100:+.1f} %  Jahre+ {jp*100:.0f} %  Trades {n}  "
              + " ".join(f"{y}:{v*100:+.1f}" for y, v in jahre.items()))


if __name__ == "__main__":
    out, port = lauf(detail=True)
    zeige("HAUPTREGEL RSI(2)<10, >MA200, raus >MA5", out)
    print(f"  Anteil Tage investiert (Kapital im Markt, Schnitt): "
          f"{np.mean([ (wert(s)[0] != 0).mean() for s in WERTE ])*100:.0f} % je ETF")
    zeige("Kosten x2", lauf(kosten=2e-4)[0])
    for kw in [dict(grenze=5), dict(grenze=15), dict(n=3), dict(ausma=3), dict(ausma=10), dict(filt=False)]:
        zeige(f"Nachbar {kw}", lauf(**kw)[0])
