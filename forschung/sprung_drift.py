#!/usr/bin/env python3
"""Tägliche Suche 18.12.2026 – Idee 12: Drift nach großem Sprung über Nacht (Ersatz für PEAD).
Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders.
Achtung: Aktienliste von 2026 -> Überlebens-Verzerrung (Vergleich mit 'alle 76 gleich gewichtet')."""
import numpy as np
import pandas as pd
from paare import D, zeitraum
from wochen_umkehr import AKTIEN, WILD, O, C, IDX, RO, ZEITEN, werte, zeige, lauf, spy

# Dollar-Umsatz unbereinigt (Umsatz x Schluss) -> Splits ändern ihn nicht
DV = pd.DataFrame({s: pd.Series(D[s + "_v"].astype(float) * D[s + "_c"].astype(float),
                                index=pd.to_datetime(D[s + "_t"], unit="s").normalize()) for s in AKTIEN}).reindex(IDX)
GAP = O[AKTIEN] / C[AKTIEN].shift(1) - 1
DV20 = DV.shift(1).rolling(20, min_periods=20).mean()
KOST = pd.Series({s: 3e-4 if s in WILD else 2e-4 for s in AKTIEN})
R = RO[AKTIEN]                                  # Eröffnung t -> t+1
EW = R.mean(axis=1, skipna=True).fillna(0.0)    # alle gleich gewichtet (täglich), Rendite je Tag
N = len(IDX)


def ereignisse(schwelle=0.05, vol=2.0, unten=False):
    g = GAP < -schwelle if unten else GAP > schwelle
    if vol:
        g &= DV >= vol * DV20
    ev = []
    for s in AKTIEN:
        for t in np.where(g[s].values)[0]:
            if t + 1 < N:
                ev.append((t, s, GAP[s].iloc[t]))
    return ev


def lauf_sprung(schwelle=0.05, vol=2.0, H=20, kfak=1.0, slots=10, unten=False):
    ev = ereignisse(schwelle, vol, unten)
    nach_tag = {}
    for t, s, g in ev:
        nach_tag.setdefault(t + 1, []).append((g, s))
    W = np.zeros((N, len(AKTIEN)))
    col = {s: i for i, s in enumerate(AKTIEN)}
    aktiv = []                                    # (ende_exklusiv, symbol)
    trades = np.zeros(N)
    for e in range(N):
        aktiv = [(x, s) for x, s in aktiv if x > e]
        if e in nach_tag:
            besetzt = {s for _, s in aktiv}
            frei = slots - len(aktiv)
            for g, s in sorted(nach_tag[e], key=lambda z: -abs(z[0])):
                if frei <= 0:
                    break
                if s in besetzt or np.isnan(R[s].iloc[e]):
                    continue
                aktiv.append((min(e + H, N), s))
                besetzt.add(s)
                frei -= 1
                trades[e] += 1
        for x, s in aktiv:
            W[e, col[s]] += 1.0 / slots
    W = pd.DataFrame(W, index=IDX, columns=AKTIEN)
    ret = (W * R.fillna(0.0)).sum(axis=1)
    ums = (W - W.shift(1).fillna(0.0)).abs()
    ret -= (ums * KOST * kfak).sum(axis=1)
    return ret, pd.Series(trades, index=IDX), ums.sum(axis=1)


def teil_b(schwelle=0.05, vol=2.0, H=20, unten=False):
    """Überrendite je Ereignis gegen 'alle gleich gewichtet' im selben Fenster (ohne Kosten, ohne Plätze-Limit)."""
    ew_kum = np.r_[0, np.cumsum(np.log1p(EW.values))]
    rows = []
    for t, s, g in ereignisse(schwelle, vol, unten):
        e = t + 1
        if e + H > N:
            continue
        r = R[s].iloc[e:e + H]
        if r.isna().any():
            continue
        roh = np.prod(1 + r.values) - 1
        markt = np.exp(ew_kum[e + H] - ew_kum[e]) - 1
        rows.append((IDX[e], s, g, roh, roh - markt))
    df = pd.DataFrame(rows, columns=["tag", "aktie", "sprung", "roh", "ueber"]).set_index("tag")
    for name, von, bis in ZEITEN:
        x = zeitraum(df, von, bis)
        if len(x):
            print(f"  {name}: Ereignisse {len(x)}  Überrendite Ø {x.ueber.mean()*100:+.2f} %  Median "
                  f"{x.ueber.median()*100:+.2f} %  Treffer {(x.ueber > 0).mean()*100:.0f} %  t-Wert "
                  f"{x.ueber.mean() / x.ueber.std() * np.sqrt(len(x)):+.2f}")
    return df


if __name__ == "__main__":
    import sys
    zeige("SPY halten", werte(*spy()))
    zeige("Gegenprobe: alle 76 gleich gewichtet", werte(*lauf(alle=True)))
    zeige("HAUPT: Sprung > 5 %, Umsatz >= 2x, 20 Tage halten, 10 Plätze", werte(*lauf_sprung()))
    zeige("Kosten x2", werte(*lauf_sprung(kfak=2)))
    print("Teil B: Überrendite je Ereignis (Hauptregel)")
    df = teil_b()
    print("  größte Sprünge:", df.nlargest(5, "sprung")[["aktie", "sprung"]].to_dict("records"))
    print("Gegenprobe B: Sprung nach UNTEN < -5 %, Umsatz >= 2x")
    teil_b(unten=True)
    zeige("Nachbar: Sprung > 3 %", werte(*lauf_sprung(schwelle=0.03)))
    zeige("Nachbar: Sprung > 8 %", werte(*lauf_sprung(schwelle=0.08)))
    zeige("Nachbar: 10 Tage halten", werte(*lauf_sprung(H=10)))
    zeige("Nachbar: 40 Tage halten", werte(*lauf_sprung(H=40)))
    zeige("Nachbar: ohne Umsatz-Bedingung", werte(*lauf_sprung(vol=0)))
    zeige("Nachbar: Umsatz >= 3x", werte(*lauf_sprung(vol=3.0)))
