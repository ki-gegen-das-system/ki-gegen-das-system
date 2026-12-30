#!/usr/bin/env python3
"""Tägliche Suche 30.12.2026 – Idee 26: Umschichtungs-Druck am Monatsende Aktien vs. Anleihen
(nach Harvey/Mazzoleni/Melone 2025, eigene einfache Fassung) auf tage.npz.
Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders."""
import numpy as np
import pandas as pd
from paare import kurse, kennzahlen, zeitraum
from anleihen_monatsende import mix as anleihen_mix

ZEITEN = [("Entw 16-22", "2016-01-01", "2022-12-31"), ("Prüf 23-24", "2023-01-01", "2024-12-31"),
          ("Rest 25-26", "2025-01-01", "2026-12-31")]
ENDE = "2026-11-30"   # Dezember 2026 unvollständig
LEIHE = 0.005 / 252


def daten():
    A, B = kurse("SPY"), kurse("TLT")
    idx = A.index.intersection(B.index)
    idx = idx[idx <= ENDE]
    A, B = A.loc[idx], B.loc[idx]
    return idx, A, B


IDX, A, B = daten()
RA = A.c.pct_change().fillna(0).values
RB = B.c.pct_change().fillna(0).values
RA_open = (A.c / A.o - 1).values    # Eröffnung → Schluss
RB_open = (B.c / B.o - 1).values
PER = IDX.to_period("M")
MONATE = pd.Series(np.arange(len(IDX)), index=IDX).groupby(PER).agg(["first", "last"])


def monatsliste(tage=5, nach=0):
    """Je Monat: (Signal-Index, Halte-Indizes, R)."""
    out = []
    firsts, lasts = MONATE["first"].values, MONATE["last"].values
    for m in range(1, len(MONATE)):
        f, l = firsts[m], lasts[m]
        sig = l - tage
        if sig < f:
            continue
        vor = lasts[m - 1]
        R = (A.c.values[sig] / A.c.values[vor] - 1) - (B.c.values[sig] / B.c.values[vor] - 1)
        halte = list(range(sig + 1, l + 1))
        if nach:
            if m + 1 >= len(MONATE):
                continue
            halte += list(range(firsts[m + 1], firsts[m + 1] + nach))
        out.append((sig, halte, R, MONATE.index[m].month))
    return out


def strategie(tage=5, nach=0, kosten=1e-4, filt=None, quartal=False, eroeffnung=False, nur_lang=False):
    rr = np.zeros(len(IDX))
    ein = np.zeros(len(IDX))
    for sig, halte, R, monat in monatsliste(tage, nach):
        if filt is not None and abs(R) <= filt:
            continue
        if quartal and monat not in (3, 6, 9, 12):
            continue
        d = -1.0 if R > 0 else 1.0      # d = Richtung SPY
        for j, i in enumerate(halte):
            ra = RA_open[i] if (eroeffnung and j == 0) else RA[i]
            rb = RB_open[i] if (eroeffnung and j == 0) else RB[i]
            if nur_lang:
                rr[i] += ra if d > 0 else rb
            else:
                rr[i] += 0.5 * d * ra - 0.5 * d * rb - LEIHE * 0.5
        k = kosten if nur_lang else kosten  # 2 Beine je 50 % = 1 x kosten, 1 Bein 100 % = 1 x kosten
        rr[halte[0]] -= k
        rr[halte[-1]] -= k
        ein[halte[0]] += 1 if nur_lang else 2
    return pd.Series(rr, index=IDX), pd.Series(ein, index=IDX)


def zeige(titel, R, E=None):
    print(titel)
    for name, von, bis in ZEITEN:
        r = zeitraum(R, von, bis)
        sh, summe, jp, jahre = kennzahlen(r)
        eq = (1 + r).cumprod()
        dd = (eq / eq.cummax() - 1).min()
        n = int(zeitraum(E, von, bis).sum()) if E is not None else 0
        print(f"  {name}: Sharpe {sh:+.2f}  Endwert {(eq.iloc[-1]-1)*100:+.1f} %  "
              f"Einbruch {dd*100:.1f} %  Jahre+ {jp*100:.0f} %  Trades {n}")
    jahre = R.groupby(R.index.year).sum()
    print("   Jahre: " + " ".join(f"{y}:{v*100:+.1f}" for y, v in jahre.items()),
          f"  ({(jahre > 0).sum()} von {len(jahre)} im Plus)")


def teil_b(tage=5):
    L = monatsliste(tage)
    for name, von, bis in ZEITEN:
        xs, ys = [], []
        for sig, halte, R, _ in L:
            d = IDX[sig]
            if not (pd.Timestamp(von) <= d <= pd.Timestamp(bis)):
                continue
            xs.append(R)
            ys.append(np.sum(RA[halte]) - np.sum(RB[halte]))
        x, y = np.array(xs), np.array(ys)
        X = np.c_[np.ones(len(x)), x]
        b, *_ = np.linalg.lstsq(X, y, rcond=None)
        res = y - X @ b
        s2 = res @ res / (len(x) - 2)
        se = np.sqrt(s2 * np.linalg.inv(X.T @ X)[1, 1])
        treff = np.mean(np.sign(y) == -np.sign(x))
        print(f"  {name}: Steigung {b[1]:+.3f} (t {b[1]/se:+.2f}), n {len(x)}, Richtung getroffen {treff*100:.0f} %, "
              f"Ø |R| {np.mean(np.abs(x))*100:.1f} %")


if __name__ == "__main__":
    print("VERGLEICH")
    zeige("SPY halten", pd.Series(RA, index=IDX))
    R0, E0 = strategie()
    zeige("HAUPTREGEL letzte 5 Tage, Gegenposition SPY/TLT", R0, E0)
    zeige("Kosten x2", *strategie(kosten=2e-4))
    print("TEIL B (Rendite SPY−TLT letzte 5 Tage auf R = SPY−TLT Monat bis Signal; Studie erwartet negativ)")
    teil_b()
    print("NACHBARN")
    zeige("letzte 3 Tage", *strategie(tage=3))
    zeige("letzte 5 + erste 2 im neuen Monat", *strategie(nach=2))
    ent = [abs(R) for s, h, R, _ in monatsliste() if IDX[s] <= pd.Timestamp("2022-12-31")]
    med = float(np.median(ent))
    print(f"  (Median |R| Entw = {med*100:.2f} %)")
    zeige("nur |R| > Median", *strategie(filt=med))
    zeige("nur Quartalsende", *strategie(quartal=True))
    zeige("Einstieg zur Eröffnung nach Signaltag", *strategie(eroeffnung=True))
    zeige("nur lang (gekaufte Seite 100 %)", *strategie(nur_lang=True))
    print("DIAGNOSE: Korrelation mit Idee 25 (Anleihen-Monatsende TLT/IEF)")
    R25, _ = anleihen_mix(["TLT", "IEF"])
    R25 = R25.reindex(IDX).fillna(0)
    for name, von, bis in ZEITEN:
        a, b = zeitraum(R0, von, bis), zeitraum(R25, von, bis)
        m = (a != 0) | (b != 0)
        print(f"  {name}: Korrelation Tagesrenditen {np.corrcoef(a[m], b[m])[0,1]:+.2f}")
    zeige("Kombi 50/50 Idee 25 + Idee 26 (nur Info)", 0.5 * R0 + 0.5 * R25)
    rr, rw = np.zeros(len(IDX)), np.zeros(len(IDX))
    for sig, halte, R, m in monatsliste(5):
        d = -1 if R > 0 else 1
        for i in halte:
            rr[i] += 0.5 * RA[i] + 0.5 * RB[i]
            rw[i] += RB[i] if d > 0 else RA[i]      # Gewinner des Monats kaufen (Gegenteil von "nur lang")
        for x in (rr, rw):
            x[halte[0]] -= 1e-4
            x[halte[-1]] -= 1e-4
    zeige("Diagnose: immer SPY+TLT je halb letzte 5 Tage", pd.Series(rr, index=IDX))
    zeige("Diagnose: Gewinner des Monats kaufen", pd.Series(rw, index=IDX))
