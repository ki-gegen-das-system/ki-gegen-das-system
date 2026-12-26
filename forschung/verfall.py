#!/usr/bin/env python3
"""Tägliche Suche 26.12.2026 – Idee 22: Verfallswoche („Opex-Woche“, Stivers/Sun 2013) auf tage.npz.
Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders."""
import numpy as np
import pandas as pd
from paare import kurse, kennzahlen, zeitraum

VIER = ["SPY", "QQQ", "IWM", "DIA"]
FUENFZEHN = VIER + ["XLB", "XLC", "XLE", "XLF", "XLI", "XLK", "XLP", "XLRE", "XLU", "XLV", "XLY"]
ZEITEN = [("Entw 16-22", "2016-01-01", "2022-12-31"), ("Prüf 23-24", "2023-01-01", "2024-12-31"),
          ("Rest 25-26", "2025-01-01", "2026-12-31")]


def kalender(idx):
    """Je Handelstag: Wochen-Schlüssel, ist Verfallstag, ist in Verfallswoche (bis einschl. Verfallstag),
    ist in der Woche nach dem Verfall."""
    idx = pd.DatetimeIndex(idx)
    tage = set(idx)
    verfall = set()
    for y in range(idx.year.min(), idx.year.max() + 1):
        for m in range(1, 13):
            erster = pd.Timestamp(y, m, 1)
            fr = erster + pd.Timedelta(days=(4 - erster.weekday()) % 7 + 14)   # 3. Freitag
            d = fr
            while d not in tage and d > fr - pd.Timedelta(days=4):
                d -= pd.Timedelta(days=1)
            if d in tage:
                verfall.add(d)
    woche = idx.to_period("W-SUN")   # Mo–So
    ist_v = np.array([d in verfall for d in idx])
    vw = pd.Series(ist_v, index=idx).groupby(woche).transform("max").values.astype(bool)
    # in Verfallswoche bis einschließlich Verfallstag
    nach_vtag = pd.Series(ist_v, index=idx).groupby(woche).cumsum().values - ist_v   # 1 = nach dem Verfallstag
    drin = vw & (nach_vtag == 0)
    vw_keys = set(woche[ist_v])
    nach = np.array([(w - 1) in vw_keys for w in woche])
    return pd.DataFrame({"woche": woche, "vtag": ist_v, "drin": drin, "nach": nach}, index=idx)


def halte(sym, art="haupt", kosten=1e-4):
    """Tagesrenditen. art: haupt (Eröffnung 1. Tag → Schluss Verfallstag), mo_do (ohne Freitag/Verfallstag),
    vorfreitag (Einstieg Schluss des letzten Handelstags der Vorwoche), nach (Woche nach dem Verfall, Eröffnung→Schluss)."""
    P = kurse(sym)
    K = kalender(P.index)
    o, c = P.o.values, P.c.values
    if art == "haupt":
        pos = K.drin.values
    elif art == "mo_do":
        pos = K.drin.values & ~K.vtag.values
    elif art == "nach":
        pos = K.nach.values
    elif art == "vorfreitag":
        pos = K.drin.values
    pos = pos.astype(bool)
    vor = np.r_[False, pos[:-1]]
    nach = np.r_[pos[1:], False]
    cc = np.r_[0.0, c[1:] / c[:-1] - 1]
    oc = c / o - 1
    r = np.zeros(len(c))
    # Einstieg zur Eröffnung (oder zum Vortages-Schluss bei vorfreitag), Ausstieg zum Schluss
    for i in range(len(c)):
        if not pos[i]:
            continue
        if vor[i]:
            r[i] = cc[i]
        else:
            r[i] = (cc[i] if art == "vorfreitag" else oc[i]) - kosten
        if not nach[i]:
            r[i] -= kosten
    ein = pos & ~vor
    return pd.Series(r, index=P.index), pd.Series(ein, index=P.index)


def immer(sym):
    c = kurse(sym).c.values
    return pd.Series(np.r_[0.0, c[1:] / c[:-1] - 1], index=kurse(sym).index)


def portfolio(werte, art="haupt", kosten=1e-4):
    rs, es = zip(*[halte(s, art, kosten) for s in werte])
    R = pd.concat(rs, axis=1)
    return R.mean(axis=1), pd.concat(es, axis=1).fillna(False).sum(axis=1)


def bericht(name, port, n=None):
    zeilen = []
    for zn, von, bis in ZEITEN:
        r = zeitraum(port, von, bis)
        sh, summe, jp, _ = kennzahlen(r)
        eq = (1 + r).cumprod()
        dd = (eq / eq.cummax() - 1).min()
        nt = int(zeitraum(n, von, bis).sum()) if n is not None else 0
        zeilen.append(f"{zn}: Sharpe {sh:+.2f} Endwert {eq.iloc[-1]-1:+.1%} Einbruch {dd:+.0%} Trades {nt} Jahre+ {jp:.0%}")
    print(f"{name}\n   " + "\n   ".join(zeilen))


def jahre(port):
    j = port.groupby(port.index.year).apply(lambda r: (1 + r).prod() - 1)
    print("   Jahre: " + ", ".join(f"{y} {v:+.0%}" for y, v in j.items()))


def teil_b(werte):
    rows = []
    for s in werte:
        P = kurse(s)
        K = kalender(P.index)
        wk = P.c.groupby(K.woche).last()
        wr = wk.pct_change()
        vw = K.vtag.groupby(K.woche).max()
        na = K.nach.groupby(K.woche).max()
        for w in wr.index[1:]:
            rows.append((s, w.end_time, wr[w], bool(vw[w]), bool(na[w])))
    df = pd.DataFrame(rows, columns=["wert", "ende", "r", "vw", "nach"])
    # Woche als Einheit: Mittel über die Werte (stark korreliert)
    W = df.groupby("ende").agg(r=("r", "mean"), vw=("vw", "max"), nach=("nach", "max"))
    for zn, von, bis in ZEITEN:
        d = W[(W.index >= von) & (W.index <= bis + " 23:59")]
        for lab, m in [("Verfallswoche", d.vw), ("Woche danach", d.nach)]:
            a, b = d.r[m], d.r[~m]
            diff = a.mean() - b.mean()
            se = np.sqrt(a.var() / len(a) + b.var() / len(b))
            print(f"   {zn} {lab}: Ø {a.mean():+.2%} (n={len(a)}) vs übrige {b.mean():+.2%} (n={len(b)}), "
                  f"Diff {diff:+.2%}, t {diff/se:+.1f}")


if __name__ == "__main__":
    print("== Vergleich ==")
    bericht("SPY halten", immer("SPY"))
    h = pd.concat([immer(s) for s in VIER], axis=1).mean(axis=1)
    bericht("4 Werte halten", h)
    print("\n== Hauptregel: Verfallswoche, Eröffnung Mo → Schluss Verfallstag, 4 Werte ==")
    p, n = portfolio(VIER)
    bericht("Hauptregel", p, n)
    jahre(p)
    p2, n2 = portfolio(VIER, kosten=2e-4)
    bericht("Kosten x2", p2, n2)
    print("\n== Teil B (Wochenrenditen, ohne Kosten) ==")
    teil_b(VIER)
    print("\n== Nachbarn ==")
    for art in ["mo_do", "vorfreitag"]:
        q, m = portfolio(VIER, art)
        bericht(f"Nachbar {art}", q, m)
    q, m = portfolio(FUENFZEHN)
    bericht("Nachbar 15 Werte", q, m)
    print("\n== Diagnose: Woche nach dem Verfall ==")
    q, m = portfolio(VIER, "nach")
    bericht("Woche danach", q, m)
    # Kalender-Kontrolle
    K = kalender(kurse("SPY").index)
    print("\nKontrolle Verfallstage:", [str(d.date()) for d in K.index[K.vtag]][:6], "…",
          [str(d.date()) for d in K.index[K.vtag]][-3:], "Anzahl", int(K.vtag.sum()))
