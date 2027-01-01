#!/usr/bin/env python3
"""Tägliche Suche 01.01.2027 – Idee 28: Vorlauf große → kleine Aktien (Lead-Lag, Lo/MacKinlay 1990) auf tage.npz.
Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders."""
import numpy as np
import pandas as pd
from paare import kurse, kennzahlen, zeitraum

ZEITEN = [("Entw 16-22", "2016-01-01", "2022-12-31"), ("Prüf 23-24", "2023-01-01", "2024-12-31"),
          ("Rest 25-26", "2025-01-01", "2026-12-31")]


def tabelle(gross="SPY", klein="IWM"):
    G, K = kurse(gross), kurse(klein)
    df = pd.DataFrame({"gc": G.c, "ko": K.o, "kc": K.c}).dropna()
    df["rg"] = df.gc.pct_change()
    df["rk"] = df.kc.pct_change()
    df["oc_next"] = (df.kc / df.ko - 1).shift(-1)          # IWM Eröffnung→Schluss am Tag t+1
    df["nacht_next"] = (df.ko.shift(-1) / df.kc - 1)       # IWM Schluss t → Eröffnung t+1 (Diagnose)
    return df


def regel(gross="SPY", klein="IWM", schwelle=0.01, nur_lang=False, kosten=1e-4, spalte="oc_next"):
    df = tabelle(gross, klein)
    lang = (df.rg > schwelle) & (df.rk < df.rg)
    leer = (df.rg < -schwelle) & (df.rk > df.rg) & (not nur_lang)
    pos = lang.astype(float) - leer.astype(float)
    r = (pos * df[spalte] - pos.abs() * 2 * kosten).shift(1).fillna(0)   # Ertrag am Tag t+1 gebucht
    n = pos.abs().shift(1).fillna(0)
    return r, n


def immer(sym):
    c = kurse(sym).c
    return c.pct_change().fillna(0)


def bericht(name, r, n=None):
    z = []
    for zn, von, bis in ZEITEN:
        x = zeitraum(r, von, bis)
        sh, _, jp, _ = kennzahlen(x)
        eq = (1 + x).cumprod()
        dd = (eq / eq.cummax() - 1).min()
        nt = int(zeitraum(n, von, bis).sum()) if n is not None else 0
        z.append(f"{zn}: Sharpe {sh:+.2f} Endwert {eq.iloc[-1]-1:+.1%} Einbruch {dd:+.0%} Trades {nt} Jahre+ {jp:.0%}")
    print(f"{name}\n   " + "\n   ".join(z))


def jahre(r):
    j = r.groupby(r.index.year).apply(lambda x: (1 + x).prod() - 1)
    print("   Jahre: " + ", ".join(f"{y} {v:+.1%}" for y, v in j.items()))


def teil_b(gross="SPY", klein="IWM", spalte="oc_next"):
    df = tabelle(gross, klein).dropna()
    df["x"] = df.rg - df.rk
    for zn, von, bis in ZEITEN:
        d = df[(df.index >= von) & (df.index <= bis)]
        x, y = d.x.values, d[spalte].values
        xm = x - x.mean()
        b = (xm * (y - y.mean())).sum() / (xm ** 2).sum()
        res = y - y.mean() - b * xm
        se = np.sqrt((res ** 2).sum() / (len(x) - 2) / (xm ** 2).sum())
        print(f"   {zn}: Steigung {b:+.3f} (t {b/se:+.1f}, n {len(x)})")


if __name__ == "__main__":
    print("== Vergleich ==")
    bericht("SPY halten", immer("SPY"))
    bericht("IWM halten", immer("IWM"))
    print("\n== Hauptregel SPY→IWM, Schwelle 1 %, lang+leer, Eröffnung→Schluss t+1 ==")
    r, n = regel()
    bericht("Hauptregel", r, n)
    jahre(r)
    bericht("Kosten x2", *regel(kosten=2e-4))
    rl, nl = regel(nur_lang=True)
    print("\n== Teil B: IWM Eröffn→Schluss t+1 auf (SPY−IWM)_t ==")
    teil_b()
    print("\n== Nachbarn ==")
    for s in (0.005, 0.015):
        bericht(f"Schwelle {s:.1%}", *regel(schwelle=s))
    bericht("nur lang", rl, nl)
    bericht("QQQ → IWM", *regel("QQQ"))
    bericht("DIA → IWM", *regel("DIA"))
    print("\n== Diagnose (nicht handelbar): Signal, aber IWM über Nacht Schluss t → Eröffnung t+1 ==")
    bericht("Nacht", *regel(spalte="nacht_next", kosten=0))
    teil_b(spalte="nacht_next")
    df = tabelle()
    print("\nKontrolle: Tage", len(df), "von", df.index[0].date(), "bis", df.index[-1].date())
