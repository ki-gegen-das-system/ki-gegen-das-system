#!/usr/bin/env python3
"""Tägliche Suche 11.12.2026 – Idee 5: Über Nacht vs. tagsüber + Wochenend-Effekt (Tagesbasis).
Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders."""
import numpy as np
import pandas as pd
from paare import kurse, kennzahlen, zeitraum

WERTE = ["SPY", "QQQ", "IWM", "DIA"]
ZEITEN = [("Entw 16-22", "2016-01-01", "2022-12-31"), ("Prüf 23-24", "2023-01-01", "2024-12-31"),
          ("Rest 25-26", "2025-01-01", "2026-12-31")]


def nacht(sym, kosten=1e-4, nur_mo_do=False, filter200=False):
    """Rendite der Nacht, die am Tag d beginnt (Schluss d → Eröffnung d+1), dem Tag d zugeordnet."""
    P = kurse(sym)
    c, o = P.c.values, P.o.values
    r = np.r_[o[1:] / c[:-1] - 1, 0]
    drin = np.ones(len(P), bool)
    drin[-1] = False
    if nur_mo_do:
        d = P.index.values.astype("datetime64[D]")
        nxt = np.r_[d[1:], d[-1]]
        # Nacht nur, wenn der nächste Handelstag direkt der Folgetag ist (kein Wochenende/Feiertag dazwischen)
        tage = (nxt - d).astype(int)
        drin &= tage == 1
    if filter200:
        ma = P.c.rolling(200).mean().values
        drin &= c > ma
    ret = np.where(drin, r - 2 * kosten, 0.0)
    return pd.Series(ret, index=P.index), pd.Series(drin, index=P.index), drin.mean()


def tag(sym, kosten=1e-4):
    P = kurse(sym)
    r = P.c.values / P.o.values - 1 - 2 * kosten
    return pd.Series(r, index=P.index), pd.Series(True, index=P.index), 1.0


def ohne_wochenende(sym, kosten=1e-4, zwei_tage=False):
    """Schluss→Schluss halten, aber nicht vom letzten Handelstag der Woche bis Schluss des ersten der neuen Woche."""
    P = kurse(sym)
    c = P.c.values
    r = np.r_[c[1:] / c[:-1] - 1, 0]       # Abschnitt Schluss d → Schluss d+1, dem Tag d zugeordnet
    wo = P.index.to_period("W-SUN")
    letzt = np.r_[wo[1:] != wo[:-1], True]  # letzter Handelstag der Woche
    erst = np.r_[True, wo[1:] != wo[:-1]]   # erster Handelstag der Woche
    pos = np.where(letzt, 0, 1).astype(float)
    if zwei_tage:
        pos[erst] = 0                       # auch Montag-Schluss → Dienstag-Schluss draußen
    pos[-1] = 0
    wechsel = np.abs(np.diff(np.r_[0, pos]))
    ret = pos * r - wechsel * kosten
    return pd.Series(ret, index=P.index), pd.Series(np.diff(np.r_[0, pos]) > 0, index=P.index), pos.mean()


def lauf(fn, werte=WERTE, **kw):
    rs, es, an = zip(*[fn(s, **kw) for s in werte])
    port = pd.concat(rs, axis=1).fillna(0).mean(axis=1)
    E = pd.concat(es, axis=1).fillna(False).sum(axis=1)
    out = {}
    for name, von, bis in ZEITEN:
        r = zeitraum(port, von, bis)
        sh, summe, jp, jahre = kennzahlen(r)
        dd = (np.cumsum(r.values) - np.maximum.accumulate(np.cumsum(r.values))).min()
        out[name] = (sh, summe, jp, int(zeitraum(E, von, bis).sum()), jahre, dd)
    return out, np.mean(an)


def zeige(titel, res):
    out, anteil = res
    print(f"{titel}   (im Markt: {anteil*100:.0f} % der Abschnitte)")
    for k, (sh, summe, jp, n, jahre, dd) in out.items():
        print(f"  {k}: Sharpe {sh:+.2f}  Summe {summe*100:+.1f} %  Jahre+ {jp*100:.0f} %  Trades {n}  "
              f"Einbruch {dd*100:.0f} %  " + " ".join(f"{y}:{v*100:+.1f}" for y, v in jahre.items()))


def spy_halten():
    P = kurse("SPY")
    rc = pd.Series(np.r_[P.c.values[1:] / P.c.values[:-1] - 1, 0], index=P.index)
    print("Vergleich SPY halten (Schluss→Schluss, ohne Dividende):")
    for name, von, bis in ZEITEN:
        r = zeitraum(rc, von, bis)
        sh, summe, jp, _ = kennzahlen(r)
        dd = (np.cumsum(r.values) - np.maximum.accumulate(np.cumsum(r.values))).min()
        print(f"  {name}: Sharpe {sh:+.2f}  Summe {summe*100:+.1f} %  Einbruch {dd*100:.0f} %")


def diagnose():
    """Ohne Kosten: Schnitt je Nacht / je Tag in bp – zeigt, wie groß der Effekt vor Kosten ist."""
    for s in WERTE:
        P = kurse(s)
        n = pd.Series(np.r_[P.o.values[1:] / P.c.values[:-1] - 1, np.nan], index=P.index)
        t = pd.Series(P.c.values / P.o.values - 1, index=P.index)
        z = []
        for name, von, bis in ZEITEN:
            z.append(f"{name}: Nacht {zeitraum(n, von, bis).mean()*1e4:+.1f} bp, Tag {zeitraum(t, von, bis).mean()*1e4:+.1f} bp")
        print(f"  {s}: " + " | ".join(z))


if __name__ == "__main__":
    spy_halten()
    print("Diagnose ohne Kosten (Schnitt je Abschnitt):")
    diagnose()
    zeige("A HAUPTREGEL Über Nacht, 4 ETFs", lauf(nacht))
    zeige("A Kosten x2", lauf(nacht, kosten=2e-4))
    zeige("A Nachbar nur SPY", lauf(nacht, werte=["SPY"]))
    zeige("A Nachbar nur QQQ", lauf(nacht, werte=["QQQ"]))
    zeige("A Nachbar nur Nächte Mo–Do", lauf(nacht, nur_mo_do=True))
    zeige("A Nachbar nur über 200-Tage-Linie", lauf(nacht, filter200=True))
    zeige("A 200-Tage-Linie, Kosten x2 (Diagnose)", lauf(nacht, filter200=True, kosten=2e-4))
    zeige("B Tagsüber, 4 ETFs", lauf(tag))
    zeige("C HAUPTREGEL ohne Wochenende, 4 ETFs", lauf(ohne_wochenende))
    zeige("C Kosten x2", lauf(ohne_wochenende, kosten=2e-4))
    zeige("C Nachbar nur SPY", lauf(ohne_wochenende, werte=["SPY"]))
    zeige("C Nachbar 2 Tage raus (auch Mo→Di)", lauf(ohne_wochenende, zwei_tage=True))
