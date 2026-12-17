#!/usr/bin/env python3
"""Tägliche Suche 17.12.2026 – Idee 11: Volatilitäts-Prämie (VIXY leer mit Contango-Filter, Tagesbasis).
Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders."""
import numpy as np
import pandas as pd
import paare
from paare import kurse, zeitraum

paare.SPLITS += [1 / 8, 1 / 4]

ZEITEN = [("Entw 16-22", "2016-01-01", "2022-12-31"), ("Prüf 23-24", "2023-01-01", "2024-12-31"),
          ("Rest 25-26", "2025-01-01", "2026-12-31")]
ANLAUF = 200


def signal(ma=50, takt="T", quelle="VIXY", immer=False):
    V = kurse("VIXY")
    if immer:
        return V, np.ones(len(V))
    if quelle == "SPY":
        B = kurse("SPY").reindex(V.index).ffill()
        c, linie = B.c.values, B.c.rolling(200).mean().values
        an = c > linie              # ruhige Börse → leer
    else:
        c, linie = V.c.values, V.c.rolling(ma).mean().values
        an = c < linie
    freitag = np.r_[V.index[1:].isocalendar().week.values != V.index[:-1].isocalendar().week.values, True]
    sig = np.zeros(len(V))
    p = 0
    for t in range(len(V)):
        if np.isnan(linie[t]):
            continue
        if takt == "T" or freitag[t]:
            p = 1 if an[t] else 0
        sig[t] = p
    return V, sig


def lauf_konto(ma=50, takt="T", quelle="VIXY", immer=False, hoehe=0.5, kosten=2e-4, leihe=0.05):
    """Konto mit Zinseszins. Zur Eröffnung d: Ziel-Gewicht −hoehe (oder 0). Abschnitt Eröffnung d → d+1."""
    V, sig = signal(ma, takt, quelle, immer)
    o = V.o.values
    ro = np.r_[o[1:] / o[:-1] - 1, 0.0]
    ziel = np.r_[0, sig[:-1]] * -hoehe       # Signal am Schluss t-1 → gilt ab Eröffnung t
    n = len(V)
    konto = np.ones(n + 1)
    w_alt = 0.0                               # Gewicht kurz vor Eröffnung (nach Drift)
    tagret = np.zeros(n)
    umschlag = np.zeros(n)
    for t in range(n):
        w = ziel[t]
        du = abs(w - w_alt)
        umschlag[t] = du
        r = w * ro[t] - du * kosten - abs(w) * leihe / 252
        tagret[t] = r
        konto[t + 1] = konto[t] * (1 + r)
        if konto[t + 1] <= 0:
            konto[t + 1:] = 0
            tagret[t] = -1
            break
        # Drift: Wert der Position relativ zum neuen Konto
        w_alt = w * (1 + ro[t]) / (1 + r) if w != 0 else 0.0
    ein = pd.Series(np.diff(np.r_[0, ziel != 0].astype(int)) > 0, index=V.index)
    return pd.Series(tagret, index=V.index), ein, pd.Series(ziel != 0, index=V.index)


def werte(r, ein, inv, start):
    out = {}
    spy = kurse("SPY")
    rs = pd.Series(np.r_[spy.o.values[1:] / spy.o.values[:-1] - 1, 0], index=spy.index)
    for name, von, bis in ZEITEN:
        von = max(pd.Timestamp(von), start)
        tag = zeitraum(r, von, bis)
        konto = (1 + tag).cumprod()
        sh = tag.mean() / tag.std() * np.sqrt(252) if tag.std() > 0 else 0
        dd = (konto / konto.cummax() - 1).min()
        jahre = (1 + tag).groupby(tag.index.year).prod() - 1
        n = int(zeitraum(ein, von, bis).sum())
        korr = tag.corr(rs.reindex(tag.index))
        out[name] = (sh, konto.iloc[-1] - 1, (jahre > 0).mean(), n, jahre, dd, zeitraum(inv, von, bis).mean(),
                     tag.min(), korr)
    return out


def lauf(**kw):
    r, e, i = lauf_konto(**kw)
    return werte(r, e, i, r.index[ANLAUF])


def zeige(titel, out):
    print(titel)
    for k, (sh, end, jp, n, jahre, dd, an, schlimm, korr) in out.items():
        print(f"  {k}: Sharpe {sh:+.2f}  Endwert {end*100:+.0f} %  Jahre+ {jp*100:.0f} %  Trades {n}  "
              f"Einbruch {dd*100:.0f} %  schlimmster Tag {schlimm*100:.0f} %  Korr SPY {korr:+.2f}  "
              f"investiert {an*100:.0f} %  " + " ".join(f"{y}:{v*100:+.0f}" for y, v in jahre.items()))


def spy_halten():
    P = kurse("SPY")
    r = pd.Series(np.r_[P.o.values[1:] / P.o.values[:-1] - 1, 0], index=P.index)
    e = pd.Series(False, index=P.index)
    e.iloc[0] = True
    return werte(r, e, pd.Series(True, index=P.index), r.index[ANLAUF])


if __name__ == "__main__":
    V = kurse("VIXY", zeige=True)
    ro = V.o.pct_change()
    print("VIXY größte Sprünge (Eröffnung→Eröffnung):")
    print((ro.sort_values().tail(5) * 100).round(1).to_string())
    print("VIXY Jahresrendite (Schluss):", ((V.c.groupby(V.index.year).last() / V.c.groupby(V.index.year).first() - 1)
                                         * 100).round(0).to_dict())
    zeige("SPY halten", spy_halten())
    zeige("HAUPTREGEL VIXY < 50-Tage-Linie, −50 %, 2 bp, Leihe 5 %", lauf())
    zeige("Kosten x2 (4 bp)", lauf(kosten=4e-4))
    zeige("Nachbar 20 Tage", lauf(ma=20))
    zeige("Nachbar 100 Tage", lauf(ma=100))
    zeige("Nachbar nur freitags", lauf(takt="W"))
    zeige("Nachbar Höhe 100 %", lauf(hoehe=1.0))
    zeige("Nachbar Filter SPY > 200-Tage-Linie", lauf(quelle="SPY"))
    zeige("Gegenprobe immer leer (ohne Filter)", lauf(immer=True))
    zeige("Gegenprobe Leihe 0,5 %", lauf(leihe=0.005))
