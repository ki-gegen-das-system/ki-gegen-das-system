"""Idee 14, Diagnosen (19.12.2026): (1) ETF-/Hebel-ETF-ähnliche Werte grob erkennen (Korrelation |r| > 0,95 mit
einem anderen Wert, gleich wild oder wilder bzw. später gestarteter Gegen-ETF) und ohne sie rechnen; erwischt auch
einige echte Aktien (Doppel-Notierungen, Ticker-Wechsel). (2) Validierung: nur die Werte aus tage.npz (Rückschau-Liste)."""
import numpy as np
from sprung_scanner import DATEN, NC, SYMS
ids = [s for s in DATEN]
M = np.full((NC, len(ids)), np.nan, np.float32)
for j, s in enumerate(ids):
    x = DATEN[s]; m = x["cal"] >= 0
    M[x["cal"][m], j] = np.clip(x["ro"][m], -0.9, 3)
ok = np.isfinite(M).astype(np.float32)
start = np.argmax(ok > 0, axis=0)
mu = np.nanmean(M, 0); sd = np.nanstd(M, 0)
Z = np.nan_to_num((M - mu) / np.where(sd > 0, sd, 1)).astype(np.float32)
N = ok.T @ ok
C = (Z.T @ Z) / np.maximum(N, 1)
np.fill_diagonal(C, 0); C[N < 120] = 0
etf = np.zeros(len(ids), bool)
for j in range(len(ids)):
    for k in np.where(np.abs(C[j]) > 0.95)[0]:
        if C[j, k] > 0 and sd[j] >= 0.75 * sd[k]:      # gleich wild oder wilder als ein Zwilling -> ETF/Hebel-ETF
            etf[j] = True
        if C[j, k] < 0 and start[j] >= start[k]:        # Gegen-ETF: der später gestartete
            etf[j] = True
ETF = {ids[j] for j in np.where(etf)[0]}
if __name__ == "__main__":
    import os
    import sprung_scanner as S
    print(len(ETF), "ETF-ähnliche von", len(ids))
    alle = dict(S.DATEN)
    S.DATEN = {s: x for s, x in alle.items() if s not in ETF or s == S.SPY_ID}
    S.zeige("Diagnose: HAUPT ohne ETF-ähnliche", S.werte(*S.lauf()))
    S.teil_b()
    D = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "daten", "tage.npz"))
    liste = {k[:-2] for k in D.files if k.endswith("_c")}
    S.DATEN = {s: x for s, x in alle.items() if str(SYMS[s]) in liste}
    print("Validierung: nur Werte aus tage.npz (Rückschau-Liste von 2026), Teil B")
    S.teil_b()
