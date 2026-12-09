#!/usr/bin/env python3
"""Tägliche Suche 09.12.2026 – Idee 3: Monatswechsel- und Feiertags-Effekt auf Index-ETFs (Tagesbasis).
Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders."""
import numpy as np
import pandas as pd
from paare import kurse, kennzahlen, zeitraum

WERTE = ["SPY", "QQQ", "IWM", "DIA"]
ZEITEN = [("Entw 16-22", "2016-01-01", "2022-12-31"), ("Prüf 23-24", "2023-01-01", "2024-12-31"),
          ("Rest 25-26", "2025-01-01", "2026-12-31")]


def kalender(idx):
    """Pro Handelstag: Position im Monat von vorn (1, 2, …) und von hinten (−1, −2, …); Tag vor Feiertag."""
    s = pd.Series(1, index=idx)
    m = idx.to_period("M")
    vorn = s.groupby(m).cumsum().values
    hinten = -(s[::-1].groupby(m[::-1]).cumsum()[::-1].values)
    # Tag vor Feiertag: zwischen diesem und dem nächsten Handelstag liegt ein Werktag ohne Handel
    nxt = np.r_[idx[1:], idx[-1]]
    werktage = np.busday_count(idx.values.astype("datetime64[D]"), nxt.astype("datetime64[D]"))
    vor_feiertag = werktage > 1
    vor_feiertag[-1] = False
    return vorn, hinten, vor_feiertag


def wert(sym, a=-1, b=3, feiertag=False, monat=True, kosten=1e-4):
    P = kurse(sym)
    vorn, hinten, vf = kalender(P.index)
    # Position für den Abschnitt Eröffnung(Tag d) → Eröffnung(Tag d+1)
    pos = np.zeros(len(P))
    if monat:
        pos[(hinten >= a) | (vorn <= b)] = 1
    if feiertag:
        pos[vf] = 1
    pos[-1] = 0
    ro = np.r_[P.o.values[1:] / P.o.values[:-1] - 1, 0]
    wechsel = np.abs(np.diff(np.r_[0, pos]))
    ret = pos * ro - wechsel * kosten
    return pd.Series(ret, index=P.index), pd.Series(np.diff(np.r_[0, pos]) > 0, index=P.index), pos


def lauf(werte=WERTE, **kw):
    rs, es, ps = zip(*[wert(s, **kw) for s in werte])
    port = pd.concat(rs, axis=1).fillna(0).mean(axis=1)
    E = pd.concat(es, axis=1).fillna(False).sum(axis=1)
    out = {}
    for name, von, bis in ZEITEN:
        r = zeitraum(port, von, bis)
        sh, summe, jp, jahre = kennzahlen(r)
        out[name] = (sh, summe, jp, int(zeitraum(E, von, bis).sum()), jahre)
    return out, port, np.mean([p.mean() for p in ps])


def zeige(titel, res):
    out, _, anteil = res
    print(f"{titel}   (im Markt: {anteil*100:.0f} % der Tage)")
    for k, (sh, summe, jp, n, jahre) in out.items():
        print(f"  {k}: Sharpe {sh:+.2f}  Summe {summe*100:+.1f} %  Jahre+ {jp*100:.0f} %  Trades {n}  "
              + " ".join(f"{y}:{v*100:+.1f}" for y, v in jahre.items()))


def spy_halten():
    P = kurse("SPY")
    ro = pd.Series(np.r_[P.o.values[1:] / P.o.values[:-1] - 1, 0], index=P.index)
    print("Vergleich SPY halten (Eröffnung→Eröffnung, ohne Dividende):")
    for name, von, bis in ZEITEN:
        sh, summe, jp, _ = kennzahlen(zeitraum(ro, von, bis))
        print(f"  {name}: Sharpe {sh:+.2f}  Summe {summe*100:+.1f} %")


if __name__ == "__main__":
    idx = kurse("SPY").index
    _, _, vf = kalender(idx)
    print("Tage vor Feiertag je Jahr:", pd.Series(vf, index=idx).groupby(idx.year).sum().to_dict())
    spy_halten()
    zeige("HAUPTREGEL Monatswechsel −1…+3, 4 ETFs", lauf())
    zeige("Kosten x2", lauf(kosten=2e-4))
    zeige("Variante + Feiertag", lauf(feiertag=True))
    zeige("Variante + Feiertag, Kosten x2", lauf(feiertag=True, kosten=2e-4))
    zeige("Nur Feiertag (Diagnose)", lauf(feiertag=True, monat=False))
    for kw in [dict(a=-2, b=3), dict(a=-1, b=2), dict(a=-3, b=5)]:
        zeige(f"Nachbar {kw}", lauf(**kw))
    zeige("Nachbar nur SPY", lauf(werte=["SPY"]))
    # Diagnose: Rest des Monats (alle anderen Tage) – zeigt, ob der Effekt nur „mehr Markt“ ist
    P = kurse("SPY")
    v, h, _ = kalender(P.index)
    ro = pd.Series(np.r_[P.o.values[1:] / P.o.values[:-1] - 1, 0], index=P.index)
    drin = (h >= -1) | (v <= 3)
    for name, von, bis in ZEITEN:
        r = zeitraum(ro, von, bis)
        d = drin[(P.index >= von) & (P.index <= bis)]
        print(f"  SPY {name}: Schnitt/Tag im Fenster {r[d].mean()*1e4:+.1f} bp, sonst {r[~d].mean()*1e4:+.1f} bp")
