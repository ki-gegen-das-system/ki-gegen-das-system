#!/usr/bin/env python3
"""Tägliche Suche 15.12.2026 – Idee 9: Doppel-Momentum nach Antonacci (SPY / EFA / IEF, monatlich).
Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders."""
import numpy as np
import pandas as pd
from paare import kurse, zeitraum

ZEITEN = [("Entw 16-22", "2016-01-01", "2022-12-31"), ("Prüf 23-24", "2023-01-01", "2024-12-31"),
          ("Rest 25-26", "2025-01-01", "2026-12-31")]
AUSSCH = {"SPY": 0.016, "EFA": 0.028, "IEF": 0.023, "TLT": 0.026, "SHY": 0.018}   # nur Gegenprobe


def tabelle(syms, aussch=False):
    K = {s: kurse(s) for s in syms}
    idx = K[syms[0]].index
    for s in syms[1:]:
        idx = idx.intersection(K[s].index)
    O = pd.DataFrame({s: K[s].o.reindex(idx) for s in syms})
    C = pd.DataFrame({s: K[s].c.reindex(idx) for s in syms})
    if aussch:   # geschätzte Ausschüttung gleichmäßig je Handelstag aufzinsen
        f = pd.DataFrame({s: (1 + AUSSCH[s] / 252) ** np.arange(len(idx)) for s in syms}, index=idx)
        O, C = O * f, C * f
    return O, C


def gem(aktien=("SPY", "EFA"), sicher="IEF", rb=252, schwelle=None, kosten=1e-4, aussch=False, immer=None):
    syms = list(dict.fromkeys(list(aktien) + [sicher] + ([schwelle] if schwelle else [])))
    O, C = tabelle(syms, aussch)
    idx = O.index
    monatsende = np.r_[idx[1:].month != idx[:-1].month, True]
    mom = C / C.shift(rb) - 1
    n = len(idx)
    wahl = [None] * n
    akt = None
    for t in range(n):
        if monatsende[t] and not np.isnan(mom[aktien[0]].iloc[t]):
            beste = max(aktien, key=lambda s: mom[s].iloc[t])
            hurde = mom[schwelle].iloc[t] if schwelle else 0.0
            akt = beste if mom[beste].iloc[t] > hurde else sicher
        wahl[t] = akt
    if immer:
        wahl = [immer] * n
    halten = [None] + wahl[:-1]          # gilt ab nächster Eröffnung
    ro = O.shift(-1) / O - 1             # Eröffnung t -> t+1
    ret = np.zeros(n)
    ein = np.zeros(n, bool)
    for t in range(n):
        h = halten[t]
        if h is None:
            continue
        ret[t] = ro[h].iloc[t] if not np.isnan(ro[h].iloc[t]) else 0.0
        if h != halten[t - 1]:
            ein[t] = True
            ret[t] -= kosten * (2 if halten[t - 1] is not None else 1)
    start = idx[rb]
    return pd.Series(ret, index=idx), pd.Series(ein, index=idx), pd.Series(halten, index=idx), start


def werte(ret, ein, halten, start):
    out = {}
    for name, von, bis in ZEITEN:
        von = max(pd.Timestamp(von), start)
        r = zeitraum(ret, von, bis)
        konto = (1 + r).cumprod()
        sh = r.mean() / r.std() * np.sqrt(252) if r.std() > 0 else 0
        dd = (konto / konto.cummax() - 1).min()
        jahre = r.groupby(r.index.year).apply(lambda x: (1 + x).prod() - 1)
        n = int(zeitraum(ein, von, bis).sum())
        h = zeitraum(halten, von, bis).value_counts(normalize=True)
        out[name] = (sh, konto.iloc[-1] - 1, (jahre > 0).mean(), n, jahre, dd, h)
    return out


def zeige(titel, out):
    print(titel)
    for k, (sh, end, jp, n, jahre, dd, h) in out.items():
        print(f"  {k}: Sharpe {sh:+.2f}  Endwert {end*100:+.0f} %  Jahre+ {jp*100:.0f} %  Wechsel {n}  "
              f"Einbruch {dd*100:.0f} %  " + " ".join(f"{y}:{v*100:+.0f}" for y, v in jahre.items())
              + "  | " + " ".join(f"{s} {v*100:.0f}%" for s, v in h.items()))


def lauf(**kw):
    return werte(*gem(**kw))


if __name__ == "__main__":
    zeige("Vergleich SPY halten", lauf(immer="SPY"))
    zeige("HAUPTREGEL SPY/EFA/IEF, 12 Monate, absolut > 0", lauf())
    zeige("Kosten x2", lauf(kosten=2e-4))
    zeige("Nachbar 6 Monate", lauf(rb=126))
    zeige("Nachbar 9 Monate", lauf(rb=189))
    zeige("Nachbar absolut gegen SHY", lauf(schwelle="SHY"))
    zeige("Nachbar TLT statt IEF", lauf(sicher="TLT"))
    zeige("Nachbar SHY statt IEF", lauf(sicher="SHY"))
    zeige("Nachbar nur absolut (SPY oder IEF)", lauf(aktien=("SPY",)))
    zeige("Gegenprobe SPY halten MIT gesch. Ausschüttung", lauf(immer="SPY", aussch=True))
    zeige("Gegenprobe Hauptregel MIT gesch. Ausschüttung", lauf(aussch=True))
