#!/usr/bin/env python3
"""Tägliche Suche 20.12.2026 – Idee 13: Nähe zum 52-Wochen-Hoch (George/Hwang 2004) auf den Scanner-Daten
(alle US-Werte, die irgendwann Scanner-Kandidat waren, inkl. verschwundener -> keine Rückschau-Liste).
Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders.
Daten: wie sprung_scanner.py (scanner_tage.npz + scanner.npz in $SCANNER_DIR)."""
import sys
import numpy as np
import pandas as pd
import sprung_scanner as S

S.ZEITEN = [("Entw 19-22", "2019-01-01", "2022-12-31"), ("Prüf 23-24", "2023-01-01", "2024-12-31"),
            ("Rest 25-26", "2025-01-01", "2026-12-31")]
NC, IDX = S.NC, S.IDX

# Monatsenden im Kalender (letzter Handelstag jedes Monats)
mon = IDX.year * 12 + IDX.month
ENDEN = np.where(np.r_[mon[1:] != mon[:-1], True])[0][:-1]   # letzter (unvollständiger) Monat ohne Folge-Monat

# Nähe zum Hoch für jeden Wert an jedem Monatsende (nur wenn liquide und genug Vorgeschichte)
def naehe_tabelle(fenster):
    tab = {}                                     # cal-Index Monatsende -> Liste (sid, naehe, dv20)
    for sid, x in S.DATEN.items():
        a = None
        # Zeilen dieses Werts in DS/X wiederfinden: über Datum (x["d"]) – h fehlt in DATEN, darum neu aus S.X
        idx = np.searchsorted(S.DS[:, 1], sid)  # DS ist nach (sid, Tag) sortiert
        n = len(x["d"])
        h = S.X[idx:idx + n, 1]
        assert (S.DS[idx:idx + n, 0] == x["d"]).all()
        # Split-Faktoren (wie in sprung_scanner erkannt)
        fak = np.ones(n)
        for i in np.where(x["split"])[0]:
            r = x["gap"][i] + 1
            fak[i] = (1.0 / round(r)) if r > 1 else float(round(1 / r))
        cf = np.cumprod(fak)
        ha, ca = h * cf, x["c"] * cf
        hoch = pd.Series(ha).rolling(fenster, min_periods=fenster).max().values
        nae = ca / hoch
        zeile = {int(c): i for i, c in enumerate(x["cal"]) if c >= 0}
        for t in ENDEN:
            i = zeile.get(int(t))
            if i is None or not x["liquide"][i] or not np.isfinite(nae[i]):
                continue
            tab.setdefault(int(t), []).append((sid, nae[i], x["dv20"][i]))
    return tab


def pfad(sid, t_von, t_bis):
    """Renditen (cal-Indizes, Werte) von Eröffnung t_von+1 bis Eröffnung t_bis+1."""
    x = S.DATEN[sid]
    c = x["cal"]
    m = (c > t_von) & (c <= t_bis) & np.isfinite(x["ro"])
    return c[m], x["ro"][m], x["o"][m]


def lauf(tab, k=10, kfak=1.0, zehntel=False, nur=None):
    ret = np.zeros(NC)
    trades = np.zeros(NC)
    alt = set()
    for j, t in enumerate(ENDEN):
        t_bis = ENDEN[j + 1] if j + 1 < len(ENDEN) else NC - 1
        kand = [z for z in tab.get(int(t), []) if nur is None or z[0] in nur]
        kand.sort(key=lambda z: (-z[1], -z[2]))
        n = max(1, len(kand) // 10) if zehntel else k
        neu = [z[0] for z in kand[:n]]
        if not neu:
            alt = set()
            continue
        w = 1.0 / len(neu)
        wechsel = (set(neu) - alt) | (alt - set(neu))
        for sid in neu:
            pc, pr, po = pfad(sid, t, t_bis)
            if len(pc) == 0:
                continue
            ret[pc] += w * pr
            if sid not in alt:                       # Kauf
                ret[pc[0]] -= w * (0.01 / po[0] + 2e-4) * kfak
            trades[t] += sid not in alt
        for sid in alt - set(neu):                   # Verkauf zur Eröffnung t+1
            x = S.DATEN[sid]
            m = x["cal"] > t
            if m.any():
                i = np.argmax(m)
                ret[x["cal"][i]] -= (1.0 / k if not zehntel else w) * (0.01 / x["o"][i] + 2e-4) * kfak
        alt = set(neu)
    return pd.Series(ret, index=IDX), pd.Series(trades, index=IDX)


def teil_b(tab, nur=None):
    ew_kum = np.r_[0, np.cumsum(np.log1p(np.clip(S.EW.values, -0.99, None)))]
    rows = []
    for j, t in enumerate(ENDEN[:-1]):
        t_bis = ENDEN[j + 1]
        kand = [z for z in tab.get(int(t), []) if nur is None or z[0] in nur]
        if len(kand) < 50:
            continue
        kand.sort(key=lambda z: -z[1])
        g = len(kand) // 10
        def grp(lst):
            rs = []
            for sid, _, _ in lst:
                pc, pr, _ = pfad(sid, t, t_bis)
                rs.append(np.prod(1 + np.clip(pr, -0.99, 5)) - 1 if len(pc) else 0.0)
            return np.mean(rs)
        markt = np.exp(ew_kum[t_bis + 1] - ew_kum[t + 1]) - 1
        rows.append((IDX[t], grp(kand[:g]) - markt, grp(kand[-g:]) - markt))
    df = pd.DataFrame(rows, columns=["tag", "oben", "unten"]).set_index("tag")
    for name, von, bis in S.ZEITEN:
        q = df[(df.index >= von) & (df.index <= bis)]
        tw = lambda s: s.mean() / s.std() * np.sqrt(len(s))
        print(f"  {name}: Monate {len(q)}  oberste Gruppe − alle: Ø {q.oben.mean()*100:+.2f} %/Monat (t {tw(q.oben):+.2f}, "
              f"Treffer {(q.oben > 0).mean()*100:.0f} %)  unterste − alle: Ø {q.unten.mean()*100:+.2f} % (t {tw(q.unten):+.2f})  "
              f"oben−unten Ø {(q.oben - q.unten).mean()*100:+.2f} % (t {tw(q.oben - q.unten):+.2f})", flush=True)
    return df


if __name__ == "__main__":
    S.zeige("SPY halten", S.werte(S.SPY_R))
    S.zeige("Vergleich: alle liquiden gleich gewichtet (täglich)", S.werte(S.EW))
    T252 = naehe_tabelle(252)
    print("Kandidaten je Monatsende: Median", int(np.median([len(v) for v in T252.values()])), flush=True)
    r, n = lauf(T252)
    S.zeige("HAUPT: 10 nächste am 52-Wochen-Hoch, monatlich", S.werte(r, n))
    S.zeige("Kosten x2", S.werte(*lauf(T252, kfak=2)))
    namen = {}
    for t in ENDEN[-6:]:
        k = sorted(T252.get(int(t), []), key=lambda z: (-z[1], -z[2]))[:10]
        namen[str(IDX[t].date())] = [str(S.SYMS[z[0]]) for z in k]
    print("Beispiel-Auswahl letzte Monate:", namen, flush=True)
    print("Teil B (Zehntel-Gruppen, ohne Kosten)")
    teil_b(T252)
    if "--kurz" in sys.argv:
        sys.exit()
    S.zeige("Nachbar: 5 Werte", S.werte(*lauf(T252, k=5)))
    S.zeige("Nachbar: 20 Werte", S.werte(*lauf(T252, k=20)))
    S.zeige("Nachbar: oberstes Zehntel gleich gewichtet", S.werte(*lauf(T252, zehntel=True)))
    T126 = naehe_tabelle(126)
    S.zeige("Nachbar: 26-Wochen-Hoch (126 Tage)", S.werte(*lauf(T126)))
    from sprung_scanner_etf import ETF
    nur = {s for s in S.DATEN if s not in ETF}
    print(f"Diagnose ohne ETF-ähnliche ({len(ETF)} raus)")
    S.zeige("  HAUPT ohne ETF-ähnliche", S.werte(*lauf(T252, nur=nur)))
    teil_b(T252, nur=nur)
