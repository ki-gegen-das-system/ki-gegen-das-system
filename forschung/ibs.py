#!/usr/bin/env python3
"""Tägliche Suche 27.12.2026 – Idee 23: IBS-Umkehr (Pagonidis 2013) auf tage.npz.
Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders."""
import numpy as np
import pandas as pd
from paare import D, kurse, kennzahlen, zeitraum

VIER = ["SPY", "QQQ", "IWM", "DIA"]
FUENFZEHN = VIER + ["XLB", "XLC", "XLE", "XLF", "XLI", "XLK", "XLP", "XLRE", "XLU", "XLV", "XLY"]
ZEITEN = [("Entw 16-22", "2016-01-01", "2022-12-31"), ("Prüf 23-24", "2023-01-01", "2024-12-31"),
          ("Rest 25-26", "2025-01-01", "2026-12-31")]


def daten(sym):
    P = kurse(sym)
    h, l, c = D[sym + "_h"].astype(float), D[sym + "_l"].astype(float), D[sym + "_c"].astype(float)
    spanne = h - l
    ibs = np.where(spanne > 0, (c - l) / np.where(spanne > 0, spanne, 1), np.nan)   # split-unabhängig
    P["ibs"] = ibs
    return P


def halte(sym, art="haupt", schwelle=0.2, kosten=1e-4):
    """Tagesrenditen eines Topfes. art: haupt (Eröffnung t+1 → Schluss t+1), bis08 (halten bis Schluss mit
    IBS > 0,8, Verkauf nächste Eröffnung, max. 10 Tage), schluss (Diagnose: Kauf Schluss t → Schluss t+1)."""
    P = daten(sym)
    o, c, ibs = P.o.values, P.c.values, P.ibs.values
    n = len(c)
    r = np.zeros(n)
    ein = np.zeros(n, bool)
    sig = np.nan_to_num(ibs, nan=0.5) < schwelle
    if art in ("haupt", "schluss"):
        for i in range(n - 1):
            if sig[i]:
                j = i + 1
                if art == "haupt":
                    r[j] += c[j] / o[j] - 1 - 2 * kosten
                else:
                    r[j] += c[j] / c[i] - 1 - 2 * kosten
                ein[j] = True
    elif art == "bis08":
        i = 0
        while i < n - 1:
            if not sig[i]:
                i += 1
                continue
            j = i + 1                      # Kauf Eröffnung j
            ein[j] = True
            k = j
            r[j] += c[j] / o[j] - 1 - kosten
            while k < n - 1 and not (ibs[k] > 0.8) and k - j < 9:
                k += 1
                r[k] += c[k] / c[k - 1] - 1
            if k < n - 1:                  # Verkauf Eröffnung k+1
                r[k + 1] += o[k + 1] / c[k] - 1 - kosten
            i = k + 1 if k + 1 < n and not sig[k + 1] else k + 1
            # neues Signal frühestens am Ausstiegstag (k+1) → Kauf k+2
    return pd.Series(r, index=P.index), pd.Series(ein, index=P.index)


def immer(sym):
    c = kurse(sym).c.values
    return pd.Series(np.r_[0.0, c[1:] / c[:-1] - 1], index=kurse(sym).index)


def portfolio(werte, art="haupt", schwelle=0.2, kosten=1e-4):
    rs, es = zip(*[halte(s, art, schwelle, kosten) for s in werte])
    R = pd.concat(rs, axis=1)
    E = pd.concat(es, axis=1)
    # gleich gewichtet über die vorhandenen Werte (XLC erst ab 2018)
    verfuegbar = R.notna()
    return R.fillna(0).sum(axis=1) / verfuegbar.sum(axis=1), E.fillna(False).sum(axis=1)


def bericht(name, port, n=None):
    zeilen = []
    for zn, von, bis in ZEITEN:
        r = zeitraum(port, von, bis)
        sh, summe, jp, _ = kennzahlen(r)
        eq = (1 + r).cumprod()
        dd = (eq / eq.cummax() - 1).min()
        nt = int(zeitraum(n, von, bis).sum()) if n is not None else 0
        zeilen.append(f"{zn}: Sharpe {sh:+.2f} Endwert {eq.iloc[-1]-1:+.1%} Einbruch {dd:+.0%} Trades {nt} Jahre+ {jp:.0%}")
    print(f"{name}\n   " + "\n   ".join(zeilen))


def jahre(port):
    j = port.groupby(port.index.year).apply(lambda r: (1 + r).prod() - 1)
    print("   Jahre: " + ", ".join(f"{y} {v:+.0%}" for y, v in j.items()))


def teil_b(werte):
    rows = []
    for s in werte:
        P = daten(s)
        oc_next = (P.c / P.o - 1).shift(-1)
        rows.append(pd.DataFrame({"wert": s, "ibs": P.ibs, "r": oc_next}, index=P.index))
    df = pd.concat(rows).dropna()
    for zn, von, bis in ZEITEN:
        d = df[(df.index >= von) & (df.index <= bis)]
        for lab, m in [("IBS<0,2", d.ibs < 0.2), ("IBS>0,8", d.ibs > 0.8)]:
            # Tag als Einheit (Werte stark korreliert): Mittel je Tag
            a = d.r[m].groupby(level=0).mean()
            b = d.r[~m].groupby(level=0).mean()
            diff = a.mean() - b.mean()
            se = np.sqrt(a.var() / len(a) + b.var() / len(b))
            print(f"   {zn} {lab}: Ø Eröffn→Schluss {a.mean():+.3%} (Tage {len(a)}) vs übrige {b.mean():+.3%}, "
                  f"Diff {diff:+.3%}, t {diff/se:+.1f}")


if __name__ == "__main__":
    print("== Vergleich ==")
    bericht("SPY halten", immer("SPY"))
    bericht("4 Werte halten", pd.concat([immer(s) for s in VIER], axis=1).mean(axis=1))
    print("\n== Hauptregel: IBS < 0,2 → Eröffnung t+1 bis Schluss t+1, 4 Werte ==")
    p, n = portfolio(VIER)
    bericht("Hauptregel", p, n)
    jahre(p)
    bericht("Kosten x2", *portfolio(VIER, kosten=2e-4))
    print("\n== Teil B (ohne Kosten) ==")
    teil_b(VIER)
    print("\n== Nachbarn ==")
    for s in (0.1, 0.3):
        bericht(f"Schwelle {s}", *portfolio(VIER, schwelle=s))
    bericht("halten bis IBS>0,8", *portfolio(VIER, "bis08"))
    bericht("15 Werte", *portfolio(FUENFZEHN))
    print("\n== Diagnose (nicht zulässig): Kauf schon zum Schluss t ==")
    q, m = portfolio(VIER, "schluss")
    bericht("Schluss→Schluss", q, m)
    jahre(q)
    P = daten("SPY")
    print("\nKontrolle: Anteil Tage IBS<0,2 SPY", f"{(P.ibs < 0.2).mean():.0%}", "NaN", int(P.ibs.isna().sum()))
