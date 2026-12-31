#!/usr/bin/env python3
"""Tägliche Suche 31.12.2026 – Idee 21: Drift vor Fed-Entscheidungen („Pre-FOMC Drift“, Lucca/Moench 2015) auf tage.npz.
Regel vorher in forschung/LOG.md festgelegt. Termine: forschung/daten/fomc.csv (offizielle Fed-Seiten). Forschung, keine Orders."""
import numpy as np
import pandas as pd
from paare import kurse, kennzahlen, zeitraum

VIER = ["SPY", "QQQ", "IWM", "DIA"]
ZEITEN = [("Entw 16-22", "2016-01-01", "2022-12-31"), ("Prüf 23-24", "2023-01-01", "2024-12-31"),
          ("Rest 25-26", "2025-01-01", "2026-12-31")]
F = pd.read_csv(__file__.rsplit("/", 1)[0] + "/daten/fomc.csv", parse_dates=["datum"], dtype={"pressekonferenz": str})


def termine(idx, art="geplant"):
    """Entscheidungstage als Positionen im Handelstag-Index (Datum oder nächster Handelstag)."""
    if art == "geplant":
        d = F[F.art == "geplant"].datum
    elif art == "pk":
        d = F[(F.art == "geplant") & (F.pressekonferenz == "ja")].datum
    else:
        d = F.datum
    pos = set()
    for x in d:
        i = idx.searchsorted(x)
        if i < len(idx) and (idx[i] - x).days <= 3:
            pos.add(i)
    return sorted(pos)


def halte(sym, art="haupt", kosten=1e-4, welche="geplant"):
    P = kurse(sym)
    idx = P.index
    o, c = P.o.values, P.c.values
    cc = np.r_[0.0, c[1:] / c[:-1] - 1]
    oc = c / o - 1
    r = np.zeros(len(c))
    ein = np.zeros(len(c), bool)
    for i in termine(idx, welche):
        if art == "haupt":          # Schluss Vortag → Schluss Entscheidungstag
            r[i] += cc[i] - 2 * kosten
            ein[i] = True
        elif art == "zwei":         # Schluss 2 Tage vorher → Schluss Entscheidungstag
            r[i - 1] += cc[i - 1] - kosten
            r[i] += cc[i] - kosten
            ein[i - 1] = True
        elif art == "oc":           # Eröffnung → Schluss Entscheidungstag
            r[i] += oc[i] - 2 * kosten
            ein[i] = True
    return pd.Series(r, index=idx), pd.Series(ein, index=idx)


def immer(sym):
    P = kurse(sym)
    return pd.Series(np.r_[0.0, P.c.values[1:] / P.c.values[:-1] - 1], index=P.index)


def portfolio(art="haupt", kosten=1e-4, welche="geplant"):
    rs, es = zip(*[halte(s, art, kosten, welche) for s in VIER])
    return pd.concat(rs, axis=1).fillna(0).mean(axis=1), pd.concat(es, axis=1).fillna(False).sum(axis=1)


def bericht(name, port, n=None):
    z = []
    for zn, von, bis in ZEITEN:
        r = zeitraum(port, von, bis)
        sh, _, jp, _ = kennzahlen(r)
        eq = (1 + r).cumprod()
        dd = (eq / eq.cummax() - 1).min()
        nt = int(zeitraum(n, von, bis).sum()) if n is not None else 0
        z.append(f"{zn}: Sharpe {sh:+.2f} Endwert {eq.iloc[-1]-1:+.1%} Einbruch {dd:+.0%} Trades {nt} Jahre+ {jp:.0%}")
    print(f"{name}\n   " + "\n   ".join(z))


def jahre(port):
    j = port.groupby(port.index.year).apply(lambda r: (1 + r).prod() - 1)
    print("   Jahre: " + ", ".join(f"{y} {v:+.1%}" for y, v in j.items()))


def teil_b(welche="geplant"):
    H = pd.concat([immer(s) for s in VIER], axis=1).mean(axis=1)
    pos = termine(H.index, welche)
    m = np.zeros(len(H), bool)
    m[pos] = True
    m = pd.Series(m, index=H.index)
    for zn, von, bis in ZEITEN:
        r, mm = zeitraum(H, von, bis), zeitraum(m, von, bis)
        a, b = r[mm], r[~mm]
        diff = a.mean() - b.mean()
        se = np.sqrt(a.var() / len(a) + b.var() / len(b))
        print(f"   {zn}: Fed-Tag Ø {a.mean():+.3%} (n={len(a)}, im Plus {(a > 0).mean():.0%}) vs übrige {b.mean():+.3%} "
              f"(n={len(b)}), Diff {diff:+.3%}, t {diff/se:+.1f}")


if __name__ == "__main__":
    print("== Vergleich ==")
    bericht("SPY halten", immer("SPY"))
    bericht("4 Werte halten", pd.concat([immer(s) for s in VIER], axis=1).mean(axis=1))
    print("\n== Hauptregel: Schluss Vortag → Schluss Fed-Tag, geplante Sitzungen, 4 Werte ==")
    p, n = portfolio()
    bericht("Hauptregel", p, n)
    jahre(p)
    bericht("Kosten x2", *portfolio(kosten=2e-4))
    print("\n== Teil B (Schluss→Schluss, ohne Kosten, 4er-Mittel) ==")
    teil_b()
    print("\n== Nachbarn ==")
    bericht("2 Tage", *portfolio("zwei"))
    bericht("nur Eröffnung→Schluss", *portfolio("oc"))
    q, m = portfolio(welche="pk")
    bericht("nur mit Pressekonferenz (ab 2017)", zeitraum(q, "2017-01-01", "2026-12-31"), zeitraum(m, "2017-01-01", "2026-12-31"))
    bericht("alle inkl. außerplanmäßig/Votes", *portfolio(welche="alle"))
    print("   Teil B alle inkl. außerplanmäßig:")
    teil_b("alle")
    idx = kurse("SPY").index
    t = termine(idx)
    print("\nKontrolle: Termine im Datenbereich", len(t), "erster", idx[t[0]].date(), "letzter", idx[t[-1]].date(),
          "Datenende", idx[-1].date())
