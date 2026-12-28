#!/usr/bin/env python3
"""Tägliche Suche 28.12.2026 – Idee 24: Risikoparität (inverse Schwankung) über SPY/TLT/GLD/DBC auf tage.npz.
Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders."""
import numpy as np
import pandas as pd
from paare import kurse, kennzahlen, zeitraum

ZEITEN = [("Entw 16-22", "2016-01-01", "2022-12-31"), ("Prüf 23-24", "2023-01-01", "2024-12-31"),
          ("Rest 25-26", "2025-01-01", "2026-12-31")]
AUSSCH = {"SPY": 0.016, "TLT": 0.028, "IEF": 0.023, "GLD": 0.0, "DBC": 0.015}


def daten(werte, aussch=False):
    P = {s: kurse(s) for s in werte}
    idx = P[werte[0]].index
    for s in werte[1:]:
        idx = idx.intersection(P[s].index)
    O = pd.DataFrame({s: P[s].o.reindex(idx) for s in werte})
    C = pd.DataFrame({s: P[s].c.reindex(idx) for s in werte})
    if aussch:  # geschätzte Ausschüttung als gleichmäßiger Tageszuwachs (Kurs-Index × Wachstumsfaktor)
        n = np.arange(len(idx))
        for s in werte:
            g = (1 + AUSSCH[s]) ** (n / 252)
            C[s] = C[s] * g
            O[s] = O[s] * np.r_[g[:1], g[:-1]] * (1 + AUSSCH[s]) ** (0.5 / 252)
    return O, C


def lauf(werte, fenster=63, art="rp", kosten=1e-4, aussch=False, fest=None):
    """art: 'rp' inverse Schwankung, 'gleich' gleich gewichtet, 'fest' feste Gewichte (fest=dict)."""
    O, C = daten(werte, aussch)
    o, c = O.values, C.values
    idx = C.index
    cc = np.vstack([np.zeros(len(werte)), c[1:] / c[:-1] - 1])
    m = idx.month.values
    erster = np.r_[False, m[1:] != m[:-1]]           # erster Handelstag im Monat → Umschichtung zur Eröffnung
    w = None
    r = np.zeros(len(idx))
    umsch = 0
    for i in range(1, len(idx)):
        if w is None:
            if erster[i] and i >= fenster + 1:
                w_neu = ziel(cc, i, fenster, art, werte, fest)
                r[i] = (w_neu * (c[i] / o[i] - 1)).sum() - kosten * w_neu.sum()
                w = w_neu * (c[i] / o[i]); w = w / w.sum()
                umsch += 1
            continue
        if erster[i]:
            co = o[i] / c[i - 1] - 1
            wert1 = (w * (1 + co)).sum()
            w_alt = w * (1 + co) / wert1
            w_neu = ziel(cc, i, fenster, art, werte, fest)
            dreh = np.abs(w_neu - w_alt).sum()
            oc = c[i] / o[i] - 1
            r[i] = wert1 * (1 + (w_neu * oc).sum()) * (1 - kosten * dreh) - 1
            w = w_neu * (1 + oc); w = w / w.sum()
            umsch += 1
        else:
            g = (w * (1 + cc[i])).sum()
            r[i] = g - 1
            w = w * (1 + cc[i]) / g
    return pd.Series(r, index=idx), umsch


def ziel(cc, i, fenster, art, werte, fest):
    if art == "gleich":
        return np.ones(len(werte)) / len(werte)
    if art == "fest":
        return np.array([fest[s] for s in werte])
    sig = cc[i - fenster:i].std(axis=0)               # Renditen bis Schluss Vortag (= letzter Handelstag Vormonat)
    iv = 1 / sig
    return iv / iv.sum()


def zeile(name, r, umsch=None):
    t = []
    for _, a, b in ZEITEN:
        rr = zeitraum(r, a, b)
        rr = rr[rr.index >= r[r != 0].index[0]] if (r != 0).any() else rr
        sh, summe, anteil, _ = kennzahlen(rr)
        end = (1 + rr).prod() - 1
        dd = ((1 + rr).cumprod() / (1 + rr).cumprod().cummax() - 1).min()
        t.append(f"{sh:5.2f} ({end*100:+5.0f} %, DD {dd*100:4.0f} %)")
    jahre = (1 + r[r.index >= r[r != 0].index[0]]).groupby(r.index[r.index >= r[r != 0].index[0]].year).prod() - 1
    jp = (jahre > 0).sum()
    print(f"{name:34s} " + " | ".join(t) + f" | Jahre+ {jp}/{len(jahre)}" + (f" | Umsch {umsch}" if umsch else ""))
    return jahre


if __name__ == "__main__":
    W = ["SPY", "TLT", "GLD", "DBC"]
    print("Sharpe (Endwert, größter Einbruch) – Entw | Prüf | Rest")
    spy, _ = lauf(["SPY"], art="gleich", kosten=0)
    zeile("SPY halten", spy)
    r6040, u = lauf(["SPY", "TLT"], art="fest", fest={"SPY": .6, "TLT": .4})
    zeile("60/40 SPY/TLT", r6040, u)
    rg, u = lauf(W, art="gleich")
    zeile("4 gleich gewichtet", rg, u)
    rp, u = lauf(W)
    j = zeile("HAUPT Risikoparität 63 T.", rp, u)
    print("  Jahre:", " ".join(f"{y} {v*100:+.0f}" for y, v in j.items()))
    zeile("  Kosten x2", lauf(W, kosten=2e-4)[0])
    # Gewichte im Schnitt
    O, C = daten(W)
    cc = np.vstack([np.zeros(4), C.values[1:] / C.values[:-1] - 1])
    ws = np.array([ziel(cc, i, 63, "rp", W, None) for i in range(64, len(cc), 21)])
    print("  Ø Zielgewichte:", " ".join(f"{s} {v*100:.0f} %" for s, v in zip(W, ws.mean(0))))
    print("Teil B: Korrelation SPY/TLT (Tagesrenditen)")
    O, C = daten(["SPY", "TLT"])
    R = C.pct_change().dropna()
    for n, a, b in ZEITEN:
        x = R[(R.index >= a) & (R.index <= b)]
        print(f"  {n}: {x.corr().iloc[0, 1]:+.2f}")
    print("Nachbarn")
    zeile("  Fenster 21", *lauf(W, fenster=21))
    zeile("  Fenster 126", *lauf(W, fenster=126))
    zeile("  IEF statt TLT", *lauf(["SPY", "IEF", "GLD", "DBC"]))
    zeile("  ohne DBC", *lauf(["SPY", "TLT", "GLD"]))
    print("Gegenprobe mit geschätzten Ausschüttungen")
    zeile("  SPY halten +Div", lauf(["SPY"], art="gleich", kosten=0, aussch=True)[0])
    zeile("  HAUPT +Div", *lauf(W, aussch=True))
