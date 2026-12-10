#!/usr/bin/env python3
"""Tägliche Suche 10.12.2026 – Idee 4: Trendfolge auf Tagesbasis (Zeitreihen-Momentum) + Rotation Sektoren/Länder.
Regel vorher in forschung/LOG.md festgelegt. Forschung, keine Orders.
Signal am Schlusskurs des letzten Handelstags im Monat → Ausführung am nächsten Eröffnungskurs."""
import numpy as np
import pandas as pd
import paare
from paare import kurse, kennzahlen, zeitraum

paare.SPLITS += [1 / 8, 1 / 4]   # USO 1:8 (2020), EWJ 1:4 (Nov. 2016)

A = ["SPY", "QQQ", "IWM", "EFA", "EEM", "EWJ", "EWG", "EWU", "EWZ", "FXI", "INDA", "TLT", "IEF", "LQD", "HYG",
     "TIP", "GLD", "SLV", "DBC", "USO", "VNQ"]
B = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLI", "XLP", "XLU", "XLB", "XLRE"]
C = ["SPY", "EFA", "EEM", "EWJ", "EWG", "EWU", "EWZ", "FXI", "INDA"]
ZEITEN = [("Entw 17-22", "2017-01-01", "2022-12-31"), ("Prüf 23-24", "2023-01-01", "2024-12-31"),
          ("Rest 25-26", "2025-01-01", "2026-12-31")]
LEIHE = 0.005 / 252


def tabelle(werte):
    idx = kurse("SPY").index
    O = pd.DataFrame({s: kurse(s).o for s in werte}).reindex(idx).ffill()
    Cl = pd.DataFrame({s: kurse(s).c for s in werte}).reindex(idx).ffill()
    return O, Cl


def monatsende(idx):
    m = idx.to_period("M")
    return np.r_[m[1:] != m[:-1], False]   # letzter Handelstag im Monat (letzter Datentag zählt nicht)


def ausfuehren(W_sig, O, kosten):
    """W_sig: Zielgewichte, gesetzt am Signal-Tag (Monatsende). Gültig ab Eröffnung des Folgetags."""
    W = W_sig.shift(1)                      # ab nächstem Eröffnungskurs
    me = pd.Series(monatsende(O.index), index=O.index).shift(1).fillna(False).astype(bool)
    W = W.where(me).ffill().fillna(0)       # zwischen Monatsenden festhalten
    ro = (O.shift(-1) / O - 1).fillna(0)    # Eröffnung d → Eröffnung d+1
    umschlag = W.diff().abs().sum(axis=1).fillna(W.abs().sum(axis=1))
    leihe = W.clip(upper=0).abs().sum(axis=1) * LEIHE
    ret = (W * ro).sum(axis=1) - umschlag * kosten - leihe
    trades = (W.diff().fillna(W) != 0).sum(axis=1)
    return ret, trades, W


def teil_a(rb=252, art="rendite", lang_leer=False, risiko=False, kosten=1e-4):
    O, Cl = tabelle(A)
    if art == "linie":                      # Faber: Schluss über 10-Monats-Linie (≈ 210 Tage)
        sig = Cl > Cl.rolling(210).mean()
        ok = Cl.rolling(210).mean().notna()
    else:
        mom = Cl / Cl.shift(rb) - 1
        sig, ok = mom > 0, mom.notna()
    s = np.where(sig, 1.0, -1.0 if lang_leer else 0.0)
    s = pd.DataFrame(s, index=Cl.index, columns=Cl.columns).where(ok, 0.0)
    if risiko:
        vol = np.log(Cl).diff().rolling(60).std()
        g = (1 / vol).div((1 / vol).sum(axis=1), axis=0)   # gleich viel Risiko je Fach
        W = s * g.fillna(0)
    else:
        W = s / len(A)
    return ausfuehren(W, O, kosten)


def rotation(werte, top, rb=252, skip=21, kosten=1e-4):
    O, Cl = tabelle(werte)
    rang_mom = Cl.shift(skip) / Cl.shift(rb) - 1
    abs_mom = Cl / Cl.shift(rb) - 1
    rang = rang_mom.rank(axis=1, ascending=False)
    W = ((rang <= top) & (abs_mom > 0)).astype(float) / top
    W = W.where(rang_mom.notna().all(axis=1), 0.0, axis=0)
    return ausfuehren(W, O, kosten)


def auswertung(titel, res):
    ret, trades, W = res
    print(f"{titel}   (im Markt im Schnitt {W.abs().sum(axis=1)[W.abs().sum(axis=1) > 0].mean()*100:.0f} %)")
    out = {}
    for name, von, bis in ZEITEN:
        r = zeitraum(ret, von, bis)
        sh, summe, jp, jahre = kennzahlen(r)
        eq = (1 + r).cumprod()
        dd = (eq / eq.cummax() - 1).min()
        n = int(zeitraum(trades, von, bis).sum())
        out[name] = sh
        print(f"  {name}: Sharpe {sh:+.2f}  Summe {summe*100:+.1f} %  MaxDD {dd*100:.0f} %  Jahre+ {jp*100:.0f} %  "
              f"Trades {n}  " + " ".join(f"{y}:{v*100:+.1f}" for y, v in jahre.items()))
    return out


def spy_halten():
    P = kurse("SPY")
    ro = pd.Series(np.r_[P.o.values[1:] / P.o.values[:-1] - 1, 0], index=P.index)
    print("Vergleich SPY halten (ohne Dividende):")
    for name, von, bis in ZEITEN:
        r = zeitraum(ro, von, bis)
        eq = (1 + r).cumprod()
        print(f"  {name}: Sharpe {kennzahlen(r)[0]:+.2f}  Summe {r.sum()*100:+.1f} %  "
              f"MaxDD {(eq / eq.cummax() - 1).min()*100:.0f} %")


if __name__ == "__main__":
    O, _ = tabelle(sorted(set(A + B + C)))
    gross = (O.shift(-1) / O - 1).abs().max()
    print("Prüfung Splits – größte Tagesbewegung:", gross[gross > 0.25].round(2).to_dict())
    spy_halten()
    auswertung("A HAUPTREGEL: 21 ETFs, 12 Monate > 0, lang/Bargeld", teil_a())
    auswertung("A Kosten x2", teil_a(kosten=2e-4))
    for rb in [63, 126, 189]:
        auswertung(f"A Nachbar Rückblick {rb} Tage", teil_a(rb=rb))
    auswertung("A Nachbar 10-Monats-Linie", teil_a(art="linie"))
    auswertung("A Nachbar lang/leer", teil_a(lang_leer=True))
    auswertung("A Nachbar nach Schwankung gewichtet", teil_a(risiko=True))
    auswertung("B HAUPTREGEL Sektoren Top 3 (12-1)", rotation(B, 3))
    auswertung("B Kosten x2", rotation(B, 3, kosten=2e-4))
    auswertung("B Nachbar Top 2", rotation(B, 2))
    auswertung("B Nachbar Top 4", rotation(B, 4))
    auswertung("B Nachbar Rückblick 6-1", rotation(B, 3, rb=126))
    auswertung("C HAUPTREGEL Länder Top 2 (12-1)", rotation(C, 2))
    auswertung("C Kosten x2", rotation(C, 2, kosten=2e-4))
    auswertung("C Nachbar Top 1", rotation(C, 1))
    auswertung("C Nachbar Top 3", rotation(C, 3))
    auswertung("C Nachbar Rückblick 6-1", rotation(C, 2, rb=126))
