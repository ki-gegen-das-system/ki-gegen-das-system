#!/usr/bin/env python3
"""Tägliche Suche 12.12.2026 – Idee 6: Volatilitäts-Regime als Filter (Tagesbasis).
Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders."""
import numpy as np
import pandas as pd
import paare
from paare import kurse, kennzahlen, zeitraum
import umkehr

paare.SPLITS += [1 / 8, 1 / 4]   # VIXY 1:4 (2017, 2021, 2024), USO 1:8, EWJ 1:4

ZEITEN = [("Entw 16-22", "2016-01-01", "2022-12-31"), ("Prüf 23-24", "2023-01-01", "2024-12-31"),
          ("Rest 25-26", "2025-01-01", "2026-12-31")]


def sigma(c, fenster):
    return c.pct_change().rolling(fenster).std() * np.sqrt(252)


def gesteuert(sym, ziel=0.15, fenster=21, takt="M", kosten=1e-4):
    """Teil A: Anteil w = min(1, ziel/σ), neu festgelegt am letzten Handelstag der Periode, umgesetzt zur nächsten Eröffnung.
    Rendite: Abschnitt Eröffnung d → Eröffnung d+1 mit dem Anteil, der zur Eröffnung d gilt."""
    P = kurse(sym)
    s = sigma(P.c, fenster).values
    per = P.index.to_period(takt)
    letzt = np.r_[per[1:] != per[:-1], True]
    w_ziel = np.full(len(P), np.nan)
    for t in range(len(P)):
        if letzt[t] and not np.isnan(s[t]):
            w_ziel[t] = min(1.0, ziel / s[t])
    w_ziel = pd.Series(w_ziel).ffill().fillna(0).values
    w = np.r_[0, w_ziel[:-1]]                   # gilt ab Eröffnung des Folgetags
    ro = np.r_[P.o.values[1:] / P.o.values[:-1] - 1, 0]
    dw = np.abs(np.diff(np.r_[0, w]))
    ret = w * ro - dw * kosten
    return pd.Series(ret, index=P.index), pd.Series(dw > 1e-9, index=P.index), w.mean()


def ampel(sym="SPY", ma=50, kosten=1e-4):
    """Teil B: SPY halten, solange VIXY-Schluss < VIXY-ma-Tage-Linie."""
    P = kurse(sym)
    V = kurse("VIXY").c.reindex(P.index).ffill()
    sig = (V < V.rolling(ma).mean()).values.astype(float)
    sig[np.isnan(V.rolling(ma).mean().values)] = 0
    w = np.r_[0, sig[:-1]]
    ro = np.r_[P.o.values[1:] / P.o.values[:-1] - 1, 0]
    dw = np.abs(np.diff(np.r_[0, w]))
    ret = w * ro - dw * kosten
    return pd.Series(ret, index=P.index), pd.Series(np.diff(np.r_[0, w]) > 0, index=P.index), w.mean()


def umkehr_filter(fenster=21, hoch=True, kosten=1e-4):
    """Teil C: Idee-2-Regel, Einstieg nur bei hoher (bzw. niedriger) SPY-Schwankung."""
    S = kurse("SPY")
    s = sigma(S.c, fenster)
    med = s.rolling(252).median()
    ok = (s > med) if hoch else (s <= med)
    ok = ok & med.notna()
    rs, es, an = [], [], []
    for sym in umkehr.WERTE:
        P = kurse(sym)
        c = P.c
        r = umkehr.rsi(c, 2).values
        ma200 = c.rolling(200).mean().values
        ma5 = c.rolling(5).mean().values
        okv = ok.reindex(P.index).fillna(False).values
        cv = c.values
        sig = np.zeros(len(c))
        p, alt = 0, 0
        for t in range(len(c)):
            if np.isnan(ma200[t]) or np.isnan(r[t]):
                continue
            if p == 0:
                if r[t] < 10 and cv[t] > ma200[t] and okv[t]:
                    p, alt = 1, 0
            else:
                alt += 1
                if cv[t] > ma5[t] or alt >= 10:
                    p = 0
            sig[t] = p
        pos = np.r_[0, sig[:-1]]
        ro = np.r_[P.o.values[1:] / P.o.values[:-1] - 1, 0]
        d = np.abs(np.diff(np.r_[0, pos]))
        rs.append(pd.Series(pos * ro - d * kosten, index=P.index))
        es.append(pd.Series(np.diff(np.r_[0, pos]) > 0, index=P.index))
        an.append(pos.mean())
    return rs, es, np.mean(an)


def werte(port, E):
    out = {}
    for name, von, bis in ZEITEN:
        r = zeitraum(port, von, bis)
        sh, summe, jp, jahre = kennzahlen(r)
        k = np.cumsum(r.values)
        dd = (k - np.maximum.accumulate(k)).min()
        out[name] = (sh, summe, jp, int(zeitraum(E, von, bis).sum()), jahre, dd)
    return out


def lauf(fn, syms, **kw):
    rs, es, an = zip(*[fn(s, **kw) for s in syms])
    port = pd.concat(rs, axis=1).fillna(0).mean(axis=1)
    E = pd.concat(es, axis=1).fillna(False).sum(axis=1)
    return werte(port, E), np.mean(an)


def lauf_c(**kw):
    rs, es, an = umkehr_filter(**kw)
    port = pd.concat(rs, axis=1).fillna(0).mean(axis=1)
    E = pd.concat(es, axis=1).fillna(False).sum(axis=1)
    return werte(port, E), an


def zeige(titel, res):
    out, anteil = res
    print(f"{titel}   (Kapital im Markt im Schnitt: {anteil*100:.0f} %)")
    for k, (sh, summe, jp, n, jahre, dd) in out.items():
        print(f"  {k}: Sharpe {sh:+.2f}  Summe {summe*100:+.1f} %  Jahre+ {jp*100:.0f} %  Trades {n}  "
              f"Einbruch {dd*100:.0f} %  " + " ".join(f"{y}:{v*100:+.1f}" for y, v in jahre.items()))


def spy_halten():
    P = kurse("SPY")
    ro = pd.Series(np.r_[P.o.values[1:] / P.o.values[:-1] - 1, 0], index=P.index)
    zeige("Vergleich SPY halten (Eröffnung→Eröffnung, ohne Dividende)", (werte(ro, ro * 0), 1.0))


if __name__ == "__main__":
    kurse("VIXY", zeige=True)
    spy_halten()
    zeige("A HAUPTREGEL SPY, Ziel 15 %, 21 Tage, monatlich", lauf(gesteuert, ["SPY"]))
    zeige("A Kosten x2", lauf(gesteuert, ["SPY"], kosten=2e-4))
    zeige("A Nachbar Ziel 12 %", lauf(gesteuert, ["SPY"], ziel=0.12))
    zeige("A Nachbar Ziel 18 %", lauf(gesteuert, ["SPY"], ziel=0.18))
    zeige("A Nachbar Fenster 10", lauf(gesteuert, ["SPY"], fenster=10))
    zeige("A Nachbar Fenster 63", lauf(gesteuert, ["SPY"], fenster=63))
    zeige("A Nachbar wöchentlich", lauf(gesteuert, ["SPY"], takt="W-FRI"))
    zeige("A Nachbar 4 ETFs", lauf(gesteuert, ["SPY", "QQQ", "IWM", "DIA"]))
    zeige("B HAUPTREGEL VIXY < 50-Tage-Linie", lauf(ampel, ["SPY"]))
    zeige("B Kosten x2", lauf(ampel, ["SPY"], kosten=2e-4))
    zeige("B Nachbar 20-Tage-Linie", lauf(ampel, ["SPY"], ma=20))
    zeige("B Nachbar 100-Tage-Linie", lauf(ampel, ["SPY"], ma=100))
    zeige("C HAUPTREGEL Umkehr nur bei hoher Schwankung", lauf_c())
    zeige("C Kosten x2", lauf_c(kosten=2e-4))
    zeige("C Nachbar 63-Tage-Schwankung", lauf_c(fenster=63))
    zeige("C Gegenprobe nur ruhige Börse", lauf_c(hoch=False))
