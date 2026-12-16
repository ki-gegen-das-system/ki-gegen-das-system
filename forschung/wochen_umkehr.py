#!/usr/bin/env python3
"""Tägliche Suche 16.12.2026 – Idee 10: Wochen-Umkehr im Querschnitt der 76 Einzelaktien (tage.npz).
Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders.
Achtung: Aktienliste von 2026 -> Überlebens-Verzerrung (Vergleich mit 'alle gleich gewichtet')."""
import numpy as np
import pandas as pd
import paare
from paare import D, zeitraum

paare.SPLITS += [1 / 8, 1 / 4]
ETF = set("DBC DIA EEM EFA EWG EWJ EWU EWZ HYG FXI GLD IWM IEF INDA ITB KRE LQD MDY QQQ SHY SPXU SPY SLV SMH TIP "
          "TLT TQQQ SQQQ UNG UPRO USO VIXY VNQ XBI XHB XLB XLC XLE XLK XLF XLI XLP XLRE XLU XLV XLY XRT BTCUSD "
          "ETHUSD".split())
AKTIEN = sorted({k[:-2] for k in D.files} - ETF)
WILD = {"TSLA", "MSTR", "SMCI", "COIN", "PLTR"}
ABSPALT = {"GE": ["2023-01-04", "2024-04-02"], "T": ["2022-04-11"], "MMM": ["2024-04-01"], "PFE": ["2020-11-16"]}
ZEITEN = [("Entw 16-22", "2016-01-01", "2022-12-31"), ("Prüf 23-24", "2023-01-01", "2024-12-31"),
          ("Rest 25-26", "2025-01-01", "2026-12-31")]


def kurse(s):
    k = paare.kurse(s)
    for d in ABSPALT.get(s, []):
        d = pd.Timestamp(d)
        fenster = k.index[(k.index >= d - pd.Timedelta(days=4)) & (k.index <= d + pd.Timedelta(days=4))]
        gap = {i: k.o.loc[i] / k.c.shift(1).loc[i] for i in fenster}
        tag = min(gap, key=gap.get)                     # größter Abschlag über Nacht im Fenster
        f = gap[tag]
        k.loc[k.index < tag] *= f                       # Vortage wie bei einem Split anpassen
    return k


def tabellen():
    K = {s: kurse(s) for s in AKTIEN + ["SPY"]}
    idx = K["SPY"].index
    O = pd.DataFrame({s: K[s].o for s in K}).reindex(idx)
    C = pd.DataFrame({s: K[s].c for s in K}).reindex(idx)
    return O, C


O, C = tabellen()
IDX = O.index
WOCHENENDE = np.r_[IDX[1:].isocalendar().week.values != IDX[:-1].isocalendar().week.values, True]
RO = (O.shift(-1) / O - 1)        # Eröffnung t -> t+1 (Position ab Eröffnung t)
KOST = pd.Series({s: 3e-4 if s in WILD else 2e-4 for s in AKTIEN})
SPY200 = C["SPY"] > C["SPY"].rolling(200).mean()


def lauf(n=10, rb="woche", kfak=1.0, kurz=False, filt=False, risk=False, alle=False):
    akt = C[AKTIEN]
    if rb == "woche":
        # Wochenrendite an Wochenschluss-Tagen: Schluss / Schluss der Vorwoche
        wo = akt[WOCHENENDE]
        sig = (wo / wo.shift(1) - 1).reindex(IDX)
    else:
        sig = akt / akt.shift(21) - 1
    if risk:
        vol = (akt / akt.shift(1) - 1).rolling(60).std() * np.sqrt(5)
        sig = sig / vol
    w = pd.DataFrame(0.0, index=IDX, columns=AKTIEN)
    aktuell = pd.Series(0.0, index=AKTIEN)
    for t in range(len(IDX)):
        if WOCHENENDE[t]:
            s = sig.iloc[t].dropna()
            s = s[O[AKTIEN].iloc[t + 1 if t + 1 < len(IDX) else t][s.index].notna()]
            if len(s) >= 2 * n:
                neu = pd.Series(0.0, index=AKTIEN)
                if alle:
                    neu[s.index] = 1 / len(s)
                else:
                    neu[s.nsmallest(n).index] = (0.5 if kurz else 1.0) / n
                    if kurz:
                        neu[s.nlargest(n).index] = -0.5 / n
                if filt and not SPY200.iloc[t]:
                    neu[:] = 0.0
                aktuell = neu
        w.iloc[t] = aktuell.values
    pos = w.shift(1).fillna(0.0)                       # ab nächster Eröffnung
    ret = (pos * RO[AKTIEN].fillna(0.0)).sum(axis=1)
    umschlag = (pos - pos.shift(1).fillna(0.0)).abs()
    ret -= (umschlag * KOST * kfak).sum(axis=1)
    ret -= (pos.clip(upper=0).abs().sum(axis=1)) * 0.005 / 252
    trades = int((umschlag > 1e-9).sum().sum())
    ein = (umschlag > 1e-9).sum(axis=1)
    return ret, ein, umschlag.sum(axis=1)


def spy():
    r = RO["SPY"].fillna(0.0)
    return r, pd.Series(0, index=IDX), pd.Series(0.0, index=IDX)


def werte(ret, ein, ums, start="2016-03-01"):
    out = {}
    for name, von, bis in ZEITEN:
        von = max(pd.Timestamp(von), pd.Timestamp(start))
        r = zeitraum(ret, von, bis)
        konto = (1 + r).cumprod()
        sh = r.mean() / r.std() * np.sqrt(252) if r.std() > 0 else 0
        dd = (konto / konto.cummax() - 1).min()
        jahre = r.groupby(r.index.year).apply(lambda x: (1 + x).prod() - 1)
        out[name] = (sh, konto.iloc[-1] - 1, (jahre > 0).mean(), int(zeitraum(ein, von, bis).sum()), jahre, dd,
                     zeitraum(ums, von, bis).sum() / max(len(r) / 252, 1e-9))
    return out


def zeige(titel, out):
    print(titel)
    for k, (sh, end, jp, n, jahre, dd, ums) in out.items():
        print(f"  {k}: Sharpe {sh:+.2f}  Endwert {end*100:+.0f} %  Jahre+ {jp*100:.0f} %  Trades {n}  "
              f"Einbruch {dd*100:.0f} %  Umschlag/J {ums:.0f}x  " + " ".join(f"{y}:{v*100:+.0f}" for y, v in jahre.items()))


if __name__ == "__main__":
    zeige("SPY halten", werte(*spy()))
    zeige("Gegenprobe: alle Aktien gleich gewichtet (wöchentlich)", werte(*lauf(alle=True)))
    zeige("HAUPT: 10 Wochen-Verlierer lang", werte(*lauf()))
    zeige("Kosten x2", werte(*lauf(kfak=2)))
    zeige("B: 10 Verlierer lang / 10 Gewinner leer", werte(*lauf(kurz=True)))
    zeige("Nachbar: 5 Verlierer", werte(*lauf(n=5)))
    zeige("Nachbar: 20 Verlierer", werte(*lauf(n=20)))
    zeige("Nachbar: Rückblick 21 Tage", werte(*lauf(rb="monat")))
    zeige("Nachbar: nur SPY > 200-Tage-Linie", werte(*lauf(filt=True)))
    zeige("Nachbar: Verlierer relativ zur Schwankung", werte(*lauf(risk=True)))
