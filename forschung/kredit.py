#!/usr/bin/env python3
"""Tägliche Suche 02.01.2027 – Idee 29: Kredit-Signal „Anleihen führen Aktien“ (HYG vs. IEF) auf tage.npz.
Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders."""
import numpy as np
import pandas as pd
from paare import kurse, kennzahlen, zeitraum

ZEITEN = [("Entw 16-22", "2016-01-01", "2022-12-31"), ("Prüf 23-24", "2023-01-01", "2024-12-31"),
          ("Rest 25-26", "2025-01-01", "2026-12-31")]
AUSSCH = {"SPY": 0.016, "IEF": 0.023, "HYG": 0.055, "LQD": 0.04, "CASH": 0.0}

ALLE = ["SPY", "IEF", "HYG", "LQD"]
K = {s: kurse(s) for s in ALLE}
IDX = K["SPY"].index
for s in ALLE:
    IDX = IDX.intersection(K[s].index)
O = pd.DataFrame({s: K[s].o.loc[IDX] for s in ALLE})
C = pd.DataFrame({s: K[s].c.loc[IDX] for s in ALLE})
O["CASH"] = 1.0
C["CASH"] = 1.0
NACHT = (O / C.shift(1) - 1).fillna(0)     # Schluss Vortag → Eröffnung
TAG = C / O - 1                             # Eröffnung → Schluss
WOCHE = IDX.to_period("W-FRI")
WOCHENENDE = np.r_[WOCHE[1:] != WOCHE[:-1], True]   # letzter Handelstag der Woche
WOCHENENDE[-1] = False                               # letzte Woche evtl. unvollständig / keine Folgewoche


def signal(kredit="HYG", staat="IEF", tage=20, eigen=False):
    """True/False je Signaltag (letzter Handelstag der Woche), sonst NaN."""
    if eigen:
        s = C["SPY"] / C["SPY"].shift(tage) - 1 > 0
    else:
        s = (C[kredit] / C[kredit].shift(tage) - 1) > (C[staat] / C[staat].shift(tage) - 1)
    s = s.astype(float)
    s[C[kredit].shift(tage).isna()] = np.nan
    out = pd.Series(np.nan, index=IDX)
    out[WOCHENENDE] = s[WOCHENENDE]
    return out


def strategie(an="SPY", aus="IEF", kosten=1e-4, aussch=False, **kw):
    sig = signal(**kw)
    # Position ab Eröffnung des Tages NACH dem Signaltag
    wahl = sig.shift(1).ffill()
    halte = pd.Series(np.where(wahl == 1, an, np.where(wahl == 0, aus, "")), index=IDX)
    vor = halte.shift(1).fillna("")
    r = np.zeros(len(IDX))
    n = np.zeros(len(IDX))
    for i in range(len(IDX)):
        h, v = halte.iat[i], vor.iat[i]
        nacht = NACHT[v].iat[i] if v else 0.0
        tag = TAG[h].iat[i] if h else 0.0
        r[i] = (1 + nacht) * (1 + tag) - 1      # über Nacht altes Papier, ab Eröffnung neues
        if aussch and h:
            r[i] += AUSSCH[h] / 252
        if h != v:
            wechsel_kosten = (kosten if v else 0) + (kosten if h else 0)
            r[i] -= wechsel_kosten
            if v and h:
                n[i] = 1
    return pd.Series(r, index=IDX), pd.Series(n, index=IDX), halte


def halten(gew, aussch=False):
    R = sum(w * (C[s].pct_change().fillna(0) + (AUSSCH[s] / 252 if aussch else 0)) for s, w in gew.items())
    return R


def zeige(titel, R, E=None):
    print(titel)
    for name, von, bis in ZEITEN:
        r = zeitraum(R, von, bis)
        sh, summe, jp, jahre = kennzahlen(r)
        eq = (1 + r).cumprod()
        dd = (eq / eq.cummax() - 1).min()
        n = int(zeitraum(E, von, bis).sum()) if E is not None else 0
        print(f"  {name}: Sharpe {sh:+.2f}  Endwert {(eq.iloc[-1]-1)*100:+.1f} %  "
              f"Einbruch {dd*100:.1f} %  Jahre+ {jp*100:.0f} %  Wechsel {n}")
    jahre = R.groupby(R.index.year).apply(lambda x: (1 + x).prod() - 1)
    print("   Jahre: " + " ".join(f"{y}:{v*100:+.1f}" for y, v in jahre.items()),
          f"  ({(jahre > 0).sum()} von {len(jahre)} im Plus)")


def teil_b(**kw):
    """SPY-Rendite Eröffnung nach Signal → Eröffnung nach nächstem Signal, getrennt nach Signal an/aus."""
    sig = signal(**kw)
    pos = np.where(~sig.isna().values)[0]
    rows = []
    for a, b in zip(pos[:-1], pos[1:]):
        if a + 1 >= len(IDX) or b + 1 >= len(IDX):
            continue
        r = O["SPY"].iat[b + 1] / O["SPY"].iat[a + 1] - 1
        rows.append((IDX[a + 1], sig.iat[a], r))
    df = pd.DataFrame(rows, columns=["d", "s", "r"]).set_index("d")
    print("  Teil B (SPY-Woche nach Signal an minus aus):", end="")
    for name, von, bis in ZEITEN:
        x = zeitraum(df, von, bis)
        a, b = x.r[x.s == 1], x.r[x.s == 0]
        diff = a.mean() - b.mean()
        se = np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
        print(f"  {name} {diff*100:+.2f} %/Woche (t {diff/se:+.2f}, an {len(a)} / aus {len(b)})", end="")
    print()
    return df


if __name__ == "__main__":
    print("VERGLEICH")
    zeige("SPY halten", halten({"SPY": 1}))
    zeige("60/40 SPY/IEF", halten({"SPY": 0.6, "IEF": 0.4}))
    print("HAUPTREGEL")
    R, E, H = strategie()
    zeige("HYG>IEF (20 T) → SPY, sonst IEF", R, E)
    zeige("Kosten x2", *strategie(kosten=2e-4)[:2])
    for name, von, bis in ZEITEN:
        h = zeitraum(H, von, bis)
        print(f"   Anteil SPY {name}: {(h == 'SPY').mean()*100:.0f} %")
    dfb = teil_b()
    print("NACHBARN")
    zeige("10 Tage", *strategie(tage=10)[:2])
    zeige("40 Tage", *strategie(tage=40)[:2])
    zeige("Bargeld statt IEF", *strategie(aus="CASH")[:2])
    zeige("LQD statt HYG", *strategie(kredit="LQD")[:2])
    print("DIAGNOSE")
    zeige("mit geschätzten Ausschüttungen", *strategie(aussch=True)[:2])
    zeige("  SPY halten mit Ausschüttung", halten({"SPY": 1}, aussch=True))
    zeige("  60/40 mit Ausschüttung", halten({"SPY": 0.6, "IEF": 0.4}, aussch=True))
    zeige("eigene SPY-Trendregel (SPY 20 T > 0 → SPY, sonst IEF)", *strategie(eigen=True)[:2])
    s1, s2 = signal().dropna(), signal(eigen=True).dropna()
    j = s1.index.intersection(s2.index)
    print(f"  Übereinstimmung Kredit-Signal / SPY-Trend: {(s1[j] == s2[j]).mean()*100:.0f} % der Wochen")
    teil_b(eigen=True)
