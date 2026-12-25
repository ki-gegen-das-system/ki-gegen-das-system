#!/usr/bin/env python3
"""Tägliche Suche 25.12.2026 – Idee 20: „Sell in May“ / Halloween-Effekt (Bouman/Jacobsen 2002) auf tage.npz.
Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders."""
import numpy as np
import pandas as pd
from paare import kurse, kennzahlen, zeitraum

WERTE = ["SPY", "QQQ", "IWM", "DIA", "XLB", "XLC", "XLE", "XLF", "XLI", "XLK", "XLP", "XLRE", "XLU", "XLV", "XLY"]
ZEITEN = [("Entw 16-22", "2016-01-01", "2022-12-31"), ("Prüf 23-24", "2023-01-01", "2024-12-31"),
          ("Rest 25-26", "2025-01-01", "2026-12-31")]


def drin_maske(idx, ein_monat=10, aus_monat=4):
    """True für Tage, an denen ab Eröffnung gehalten wird. Einstieg: erster Handelstag nach dem letzten Handelstag
    von ein_monat; Ausstieg: erster Handelstag nach dem letzten Handelstag von aus_monat."""
    m = idx.month.values
    neu_monat = np.r_[True, m[1:] != m[:-1]]      # erster Handelstag eines Monats
    vor = np.r_[0, m[:-1]]                          # Monat des Vortags
    drin = np.zeros(len(idx), bool)
    zustand = bool(m[0] > ein_monat or m[0] <= aus_monat)   # Start mitten im Winter → drin
    for i in range(len(idx)):
        if neu_monat[i] and i > 0:
            if vor[i] == ein_monat:
                zustand = True
            elif vor[i] == aus_monat:
                zustand = False
        drin[i] = zustand
    return drin


def halte(sym, maske_fn, kosten):
    """Tagesrenditen bei Haltung laut Maske (ab Eröffnung). Rückgabe Rendite, Einstiege."""
    P = kurse(sym)
    o, c = P.o.values, P.c.values
    pos = maske_fn(P.index).astype(float)
    vor = np.r_[0.0, pos[:-1]]
    cc = np.r_[0.0, c[1:] / c[:-1] - 1]
    oc = c / o - 1
    co = np.r_[0.0, o[1:] / c[:-1] - 1]
    r = np.where((pos == 1) & (vor == 1), cc, 0.0)
    r = np.where((pos == 1) & (vor == 0), oc - kosten, r)
    r = np.where((pos == 0) & (vor == 1), co - kosten, r)
    return pd.Series(r, index=P.index), pd.Series((pos == 1) & (vor == 0), index=P.index)


def immer(sym):
    P = kurse(sym)
    c = P.c.values
    return pd.Series(np.r_[0.0, c[1:] / c[:-1] - 1], index=P.index)


def portfolio(werte, ein=10, aus=4, sommer="IEF", kosten=1e-4):
    rs, es = [], []
    for s in werte:
        r, e = halte(s, lambda ix: drin_maske(ix, ein, aus), kosten)
        rs.append(r)
        es.append(e)
    R = pd.concat(rs, axis=1)
    winter = R.mean(axis=1)                         # fehlende Werte (XLC vor 2018) → Anteil der anderen
    ein_tage = pd.concat(es, axis=1).fillna(False)
    if sommer:
        rI, eI = halte(sommer, lambda ix: ~drin_maske(ix, ein, aus), kosten)
        # Sommer-Tage: ganzes Kapital in IEF. Wechseltage: beide Teilrenditen (Aus/Ein) – Summe ist korrekt,
        # weil am Wechseltag das eine bis zur Eröffnung, das andere ab Eröffnung gehalten wird.
        port = winter.add(rI.reindex(winter.index).fillna(0), fill_value=0)
        n = ein_tage.sum(axis=1) + eI.reindex(winter.index).fillna(False).astype(int)
    else:
        port = winter
        n = ein_tage.sum(axis=1)
    return port, n


def halten(werte):
    return pd.concat([immer(s) for s in werte], axis=1).mean(axis=1)


def bericht(name, port, n=None):
    zeilen = []
    for zn, von, bis in ZEITEN:
        r = zeitraum(port, von, bis)
        sh, summe, jp, jahre = kennzahlen(r)
        eq = (1 + r).cumprod()
        dd = (eq / eq.cummax() - 1).min()
        nt = int(zeitraum(n, von, bis).sum()) if n is not None else 0
        zeilen.append(f"{zn}: Sharpe {sh:+.2f} Endwert {eq.iloc[-1]-1:+.1%} Einbruch {dd:+.0%} Trades {nt} "
                      f"Jahre+ {jp:.0%}")
    print(f"{name}\n   " + "\n   ".join(zeilen))
    return [kennzahlen(zeitraum(port, v, b))[0] for _, v, b in ZEITEN]


def jahre(port):
    j = port.groupby(port.index.year).apply(lambda r: (1 + r).prod() - 1)
    print("   Jahre: " + ", ".join(f"{y} {v:+.0%}" for y, v in j.items()))


def teil_b(werte):
    rows = []
    for s in werte:
        P = kurse(s)
        c = P.c
        mend = c.groupby([c.index.year, c.index.month]).last()   # Schluss letzter Handelstag je Monat
        for y in range(2016, 2026):
            try:
                som = mend[(y, 10)] / mend[(y, 4)] - 1
                win = mend[(y + 1, 4)] / mend[(y, 10)] - 1
            except KeyError:
                continue
            rows.append((s, y + 1, win - som, win, som))
    df = pd.DataFrame(rows, columns=["wert", "jahr", "diff", "winter", "sommer"])
    for zn, a, b in [("Entw 17-22", 2017, 2022), ("Prüf 23-24", 2023, 2024), ("Rest 25-26", 2025, 2026)]:
        d = df[(df.jahr >= a) & (df.jahr <= b)]
        t = d["diff"].mean() / d["diff"].std() * np.sqrt(len(d))
        # Jahre als Einheit (Werte sind stark korreliert → ehrlicher t-Wert über Jahres-Mittel)
        jm = d.groupby("jahr")["diff"].mean()
        tj = jm.mean() / jm.std() * np.sqrt(len(jm)) if len(jm) > 1 else float("nan")
        print(f"   {zn}: Winter Ø {d.winter.mean():+.1%}, Sommer Ø {d.sommer.mean():+.1%}, Diff Ø {d['diff'].mean():+.1%} "
              f"(n={len(d)}, t naiv {t:+.1f}, t über Jahre {tj:+.1f}); je Jahr: "
              + ", ".join(f"{j} {v:+.1%}" for j, v in jm.items()))
    return df


if __name__ == "__main__":
    print("== Vergleich ==")
    bericht("SPY halten", immer("SPY"))
    h = halten(WERTE)
    bericht("15 Werte ganzjährig gleich gewichtet", h)
    jahre(h)
    print("\n== Hauptregel: Nov–Apr in 15 Werten, Mai–Okt in IEF ==")
    p, n = portfolio(WERTE)
    bericht("Hauptregel", p, n)
    jahre(p)
    p2, n2 = portfolio(WERTE, kosten=2e-4)
    bericht("Kosten x2", p2, n2)
    print("\n== Teil B (Winter minus Sommer je Wert und Jahr) ==")
    teil_b(WERTE)
    print("\n== Nachbarn ==")
    pa, na = portfolio(WERTE, ein=9, aus=5)
    bericht("Okt–Mai drin (Wechsel Ende Sep / Ende Mai)", pa, na)
    pb, nb = portfolio(WERTE, sommer=None)
    bericht("Sommer Bargeld", pb, nb)
    jahre(pb)
    pc, nc = portfolio(["SPY"])
    bericht("nur SPY (Sommer IEF)", pc, nc)
    print("\n== Diagnose: IEF im Sommer allein ==")
    rI, eI = halte("IEF", lambda ix: ~drin_maske(ix), 1e-4)
    bericht("IEF nur Mai–Okt", rI, eI)
