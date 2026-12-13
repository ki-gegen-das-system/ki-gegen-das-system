#!/usr/bin/env python3
"""Tägliche Suche 13.12.2026 – Idee 7: Krypto-Trendfolge auf Tagesbasis (BTC/ETH, wöchentlich, 50-Tage-Linie).
Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders."""
import numpy as np
import pandas as pd
from paare import D, kurse

KOSTEN = 0.0027          # 0,25 % Gebühr + 2 bp je Seite
ZEITEN = [("Entw 21-22", "2021-01-01", "2022-12-31"), ("Prüf 23-24", "2023-01-01", "2024-12-31"),
          ("Rest 25-26", "2025-01-01", "2026-12-31")]


def krypto(sym):
    t = pd.to_datetime(D[sym + "_t"], unit="s")
    return pd.DataFrame({"o": D[sym + "_o"].astype(float), "c": D[sym + "_c"].astype(float)}, index=t)


def strategie(sym, ma=50, takt="W", signal="linie", kosten=KOSTEN):
    """Signal am Schluss von Tag t (nur Sonntag bei takt W) → Position ab Eröffnung t+1 bis Eröffnung t+2."""
    P = krypto(sym)
    c = P.c
    if signal == "linie":
        ref = c.rolling(ma).mean()
        roh = (c > ref).astype(float).where(ref.notna())
    else:                                   # 28-Tage-Rendite > 0
        ref = c.shift(28)
        roh = (c > ref).astype(float).where(ref.notna())
    if takt == "W":
        roh = roh.where(P.index.dayofweek == 6)
        roh = roh.ffill()
    gueltig = roh.notna().values
    sig = roh.fillna(0).values
    w = np.r_[0, sig[:-1]]
    ro = np.r_[P.o.values[1:] / P.o.values[:-1] - 1, 0]
    dw = np.abs(np.diff(np.r_[0, w]))
    ret = w * ro - dw * kosten
    start = P.index[np.argmax(gueltig) + 1]
    return pd.Series(ret, index=P.index), pd.Series(np.diff(np.r_[0, w]) > 0, index=P.index), w, start


def halten(sym):
    P = krypto(sym)
    return pd.Series(np.r_[P.o.values[1:] / P.o.values[:-1] - 1, 0], index=P.index)


def kz(r, jahrtage):
    sh = r.mean() / r.std() * np.sqrt(jahrtage) if r.std() > 0 else 0
    eq = (1 + r).cumprod()
    dd = (eq / eq.cummax() - 1).min()
    jahre = r.groupby(r.index.year).apply(lambda x: (1 + x).prod() - 1)
    return sh, (1 + r).prod() - 1, dd, jahre


def zeige(name, port, n, start, jt=365):
    teile = []
    for zn, von, bis in ZEITEN:
        v = max(pd.Timestamp(von), start)
        r = port[v:bis]
        sh, tot, dd, jahre = kz(r, jt)
        nt = int(n[v:bis].sum()) if n is not None else 0
        teile.append(f"{zn}: Sh {sh:+.2f} {tot*100:+6.1f}% DD {dd*100:5.1f}% T {nt:3d} J+ {(jahre>0).sum()}/{len(jahre)}")
    print(f"{name:28s} | " + " | ".join(teile))


def lauf(name, werte=("BTCUSD", "ETHUSD"), **kw):
    rs, ns, starts, inv = [], [], [], []
    for s in werte:
        r, e, w, st = strategie(s, **kw)
        rs.append(r); ns.append(e); starts.append(st); inv.append(w.mean())
    port = pd.concat(rs, axis=1).fillna(0).mean(axis=1)
    n = pd.concat(ns, axis=1).fillna(False).sum(axis=1)
    zeige(name + f" ({np.mean(inv)*100:.0f}% inv)", port, n, max(starts))
    return port


if __name__ == "__main__":
    start0 = pd.Timestamp("2021-02-20")   # nach 50 Tagen Anlauf, Vergleiche ab gleichem Tag
    hb = pd.concat([halten("BTCUSD"), halten("ETHUSD")], axis=1).mean(axis=1)
    zeige("Halten BTC+ETH (täglich 1/2)", hb, None, start0)
    zeige("Halten nur BTC", halten("BTCUSD"), None, start0)
    S = kurse("SPY")
    spy = pd.Series(np.r_[S.o.values[1:] / S.o.values[:-1] - 1, 0], index=S.index)
    zeige("SPY halten (√252)", spy, None, start0, jt=252)
    print()
    lauf("HAUPT wöch. 50-Linie")
    lauf("Kosten x2", kosten=2 * KOSTEN)
    lauf("Nb täglich 50", takt="D")
    lauf("Nb wöch. 20", ma=20)
    lauf("Nb wöch. 100", ma=100)
    lauf("Nb wöch. 200", ma=200)
    lauf("Nb wöch. 28T-Rendite", signal="rendite")
    lauf("Nb nur BTC", werte=("BTCUSD",))
    print("\nJahre Hauptregel:")
    p = lauf("HAUPT (nochmal)")
    print((p["2021-02-20":].groupby(p["2021-02-20":].index.year).apply(lambda x: (1 + x).prod() - 1) * 100).round(1).to_dict())
    print("Jahre Halten BTC+ETH:", (hb["2021-02-20":].groupby(hb["2021-02-20":].index.year)
                                    .apply(lambda x: (1 + x).prod() - 1) * 100).round(1).to_dict())
