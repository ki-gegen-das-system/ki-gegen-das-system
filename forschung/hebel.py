#!/usr/bin/env python3
"""Tägliche Suche 14.12.2026 – Idee 8: Gehebelte ETFs (TQQQ/UPRO) mit Trendfilter (Tagesbasis).
Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders."""
import numpy as np
import pandas as pd
import paare
from paare import kurse, zeitraum

paare.SPLITS += [1 / 8, 1 / 4]

ZEITEN = [("Entw 16-22", "2016-01-01", "2022-12-31"), ("Prüf 23-24", "2023-01-01", "2024-12-31"),
          ("Rest 25-26", "2025-01-01", "2026-12-31")]
BASIS = {"TQQQ": "QQQ", "UPRO": "SPY", "QQQ": "QQQ", "SPY": "SPY"}
ANLAUF = 250   # erste Tage ohne Wertung, damit alle Linien (bis 250 Tage) gültig sind


def filter_lauf(sym, ma=200, takt="T", signal_selbst=False, puffer=0.0, kosten=1e-4, immer=False):
    """Position (0/1) im ETF sym; Signal am Schluss des Basiswerts (oder des ETF selbst) > ma-Tage-Linie.
    Rendite-Abschnitt: Eröffnung d → Eröffnung d+1 mit der Position, die zur Eröffnung d gilt."""
    P = kurse(sym)
    B = kurse(sym if signal_selbst else BASIS[sym]).reindex(P.index).ffill()
    c, linie = B.c.values, B.c.rolling(ma).mean().values
    freitag = np.r_[P.index[1:].isocalendar().week.values != P.index[:-1].isocalendar().week.values, True]
    sig = np.zeros(len(P))
    p = 0
    for t in range(len(P)):
        if np.isnan(linie[t]):
            continue
        if takt == "T" or freitag[t]:          # "W": nur am letzten Handelstag der Woche prüfen
            if p == 0 and c[t] > linie[t] * (1 + puffer):
                p = 1
            elif p == 1 and c[t] < linie[t] * (1 - puffer):
                p = 0
        sig[t] = p
    if immer:
        sig[:] = 1
    w = np.r_[0, sig[:-1]]
    ro = np.r_[P.o.values[1:] / P.o.values[:-1] - 1, 0]
    dw = np.abs(np.diff(np.r_[0, w]))
    ret = pd.Series(w * ro - dw * kosten, index=P.index)
    ein = pd.Series(np.diff(np.r_[0, w]) > 0, index=P.index)
    return ret, ein, w


def werte(rs, es, ws, start):
    """rs: Tagesrenditen je Hälfte. Konto = Summe der Hälften (kein Umschichten zwischen den Hälften)."""
    out = {}
    for name, von, bis in ZEITEN:
        von = max(pd.Timestamp(von), start)
        teile = [zeitraum(r[r.index >= von], von, bis) for r in rs]
        konto = sum((1 + r).cumprod() for r in teile) / len(teile)
        tag = konto.pct_change().fillna(konto.iloc[0] - 1)
        sh = tag.mean() / tag.std() * np.sqrt(252) if tag.std() > 0 else 0
        dd = (konto / konto.cummax() - 1).min()
        jahre = konto.groupby(konto.index.year).last() / pd.concat(
            [pd.Series([1.0], index=[konto.index.year[0]]),
             konto.groupby(konto.index.year).last().shift(1).dropna()]).values - 1
        n = int(sum(zeitraum(e[e.index >= von], von, bis).sum() for e in es))
        anteil = np.mean([zeitraum(pd.Series(w, index=r.index), von, bis).mean() for w, r in zip(ws, rs)])
        out[name] = (sh, konto.iloc[-1] - 1, (jahre > 0).mean(), n, jahre, dd, anteil)
    return out


def lauf(syms, **kw):
    rs, es, ws = zip(*[filter_lauf(s, **kw) for s in syms])
    start = rs[0].index[ANLAUF]
    return werte(rs, es, ws, start)


def zeige(titel, out):
    print(titel)
    for k, (sh, end, jp, n, jahre, dd, an) in out.items():
        print(f"  {k}: Sharpe {sh:+.2f}  Endwert {end*100:+.0f} %  Jahre+ {jp*100:.0f} %  Trades {n}  "
              f"Einbruch {dd*100:.0f} %  investiert {an*100:.0f} %  "
              + " ".join(f"{y}:{v*100:+.0f}" for y, v in jahre.items()))


if __name__ == "__main__":
    # Plausibilität: 3x-ETF ≈ 3 × Basiswert pro Tag?
    for s in ["TQQQ", "UPRO"]:
        a, b = kurse(s).c.pct_change(), kurse(BASIS[s]).c.pct_change()
        m = a.notna() & b.notna()
        print(f"Prüfung {s}: Steigung zu {BASIS[s]} {np.polyfit(b[m], a[m], 1)[0]:.2f}, größter Tagesverlust "
              f"{a.min()*100:.0f} %, größter Sprung über Nacht {(kurse(s).o / kurse(s).c.shift() - 1).min()*100:.0f} %")
    H = ["TQQQ", "UPRO"]
    zeige("Vergleich SPY halten", lauf(["SPY"], immer=True))
    zeige("Vergleich QQQ+SPY halten", lauf(["QQQ", "SPY"], immer=True))
    zeige("Gegenprobe TQQQ+UPRO stur halten", lauf(H, immer=True))
    zeige("Gegenprobe Filter ungehebelt QQQ+SPY", lauf(["QQQ", "SPY"]))
    zeige("HAUPTREGEL TQQQ+UPRO, Basiswert > 200-Tage-Linie, täglich", lauf(H))
    zeige("Kosten x2", lauf(H, kosten=2e-4))
    zeige("Nachbar 150 Tage", lauf(H, ma=150))
    zeige("Nachbar 250 Tage", lauf(H, ma=250))
    zeige("Nachbar nur freitags", lauf(H, takt="W"))
    zeige("Nachbar Signal am 3x-ETF selbst", lauf(H, signal_selbst=True))
    zeige("Nachbar Puffer ±2 %", lauf(H, puffer=0.02))
    zeige("Nachbar nur TQQQ", lauf(["TQQQ"]))
    zeige("Nachbar nur UPRO", lauf(["UPRO"]))
