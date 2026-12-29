#!/usr/bin/env python3
"""Tägliche Suche 29.12.2026 – Idee 25: Monatsende-Effekt bei US-Staatsanleihen (Hartley/Schwarz 2019) auf tage.npz.
Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders."""
import numpy as np
import pandas as pd
from paare import kurse, kennzahlen, zeitraum

ZEITEN = [("Entw 16-22", "2016-01-01", "2022-12-31"), ("Prüf 23-24", "2023-01-01", "2024-12-31"),
          ("Rest 25-26", "2025-01-01", "2026-12-31")]
AUSSCH = {"TLT": 0.028, "IEF": 0.023, "LQD": 0.04, "TIP": 0.03, "SPY": 0.016}
ENDE = "2026-11-30"   # Dezember 2026 unvollständig


def tagesrenditen(sym):
    k = kurse(sym)
    c = k.c[k.index <= ENDE]
    r = c.pct_change().fillna(0)
    idx = c.index
    per = idx.to_period("M")
    # Position des Tages im Monat von hinten: 0 = letzter Handelstag, 1 = vorletzter ...
    rest = pd.Series(1, index=idx).groupby(per).cumsum()
    n = pd.Series(1, index=idx).groupby(per).transform("sum")
    von_hinten = (n - rest).values
    erster = (rest == 1).values
    return r, von_hinten, erster


def strategie(sym, tage=3, plus_erster=False, kosten=1e-4, aussch=False):
    """Halte die Schluss→Schluss-Rendite der letzten `tage` Handelstage (+ ggf. erster Tag im neuen Monat)."""
    r, vh, erster = tagesrenditen(sym)
    halten = vh < tage
    if plus_erster:
        halten = halten | erster
        halten[0] = False
    rr = np.where(halten, r.values, 0.0)
    if aussch and plus_erster:
        rr = rr + np.where(erster, AUSSCH[sym] / 12, 0.0)
    # Einstieg: Tag i gehalten, Tag i-1 nicht → Kauf zum Schluss i-1 ; Ausstieg: Tag i gehalten, i+1 nicht
    h = halten.astype(int)
    ein = (h == 1) & (np.r_[0, h[:-1]] == 0)
    aus = (h == 1) & (np.r_[h[1:], 0] == 0)
    rr = rr - kosten * ein - kosten * aus
    return pd.Series(rr, index=r.index), pd.Series(ein, index=r.index)


def mix(werte, **kw):
    rs, es = zip(*(strategie(s, **kw) for s in werte))
    R = pd.concat(rs, axis=1).fillna(0).mean(axis=1)
    E = pd.concat(es, axis=1).fillna(False).sum(axis=1)
    return R, E


def zeige(titel, R, E=None):
    print(titel)
    for name, von, bis in ZEITEN:
        r = zeitraum(R, von, bis)
        sh, summe, jp, jahre = kennzahlen(r)
        eq = (1 + r).cumprod()
        dd = (eq / eq.cummax() - 1).min()
        n = int(zeitraum(E, von, bis).sum()) if E is not None else 0
        print(f"  {name}: Sharpe {sh:+.2f}  Summe {summe*100:+.1f} %  Endwert {(eq.iloc[-1]-1)*100:+.1f} %  "
              f"Einbruch {dd*100:.1f} %  Jahre+ {jp*100:.0f} %  Trades {n}")
    jahre = R.groupby(R.index.year).sum()
    print("   Jahre: " + " ".join(f"{y}:{v*100:+.1f}" for y, v in jahre.items()),
          f"  ({(jahre > 0).sum()} von {len(jahre)} im Plus)")


def halten(werte):
    R = pd.concat([tagesrenditen(s)[0] for s in werte], axis=1).fillna(0).mean(axis=1)
    return R


def teil_b(sym, tage=3):
    r, vh, _ = tagesrenditen(sym)
    print(f"  {sym}:", end="")
    for name, von, bis in ZEITEN:
        m = (r.index >= von) & (r.index <= bis)
        a = r.values[m & (vh < tage)]
        b = r.values[m & (vh >= tage)]
        diff = a.mean() - b.mean()
        se = np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
        print(f"  {name} {diff*100:+.3f} %/Tag (t {diff/se:+.2f}, n {len(a)})", end="")
    print()


if __name__ == "__main__":
    print("VERGLEICH")
    zeige("SPY halten", halten(["SPY"]))
    zeige("TLT/IEF je halb halten", halten(["TLT", "IEF"]))
    W = ["TLT", "IEF"]
    zeige("HAUPTREGEL letzte 3 Tage TLT/IEF", *mix(W))
    zeige("Kosten x2", *mix(W, kosten=2e-4))
    for s in W:
        zeige(f"  einzeln {s}", *strategie(s))
    print("TEIL B (letzte 3 Tage minus übrige Tage, Schluss→Schluss, ohne Kosten)")
    for s in ["TLT", "IEF", "LQD", "TIP"]:
        teil_b(s)
    print("NACHBARN")
    zeige("nur letzter Tag", *mix(W, tage=1))
    zeige("letzte 5 Tage", *mix(W, tage=5))
    zeige("letzte 3 + erster Tag (Ausschüttung geschätzt)", *mix(W, plus_erster=True, aussch=True))
    zeige("4 Anleihe-ETFs TLT/IEF/LQD/TIP", *mix(["TLT", "IEF", "LQD", "TIP"]))
    print("DIAGNOSE")
    zeige("SPY gleiche Regel", *mix(["SPY"]))
    teil_b("SPY")
