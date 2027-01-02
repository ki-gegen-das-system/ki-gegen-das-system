# Forschung Bert 3.0 – Protokoll

Auftrag (Mika, 25.11.2026): gründlich nach einer Daytrading-Strategie suchen, die in den Backtests Gewinn macht,
mit möglichst vielen Trades pro Tag (ideal ~15), gern mehr Aktien (20+), gern „den ganzen Tag“.

## Vorab festgelegte Regeln (vor dem Blick auf die Ergebnisse)
- Daten: echte 5-Min-Kerzen (SIP, alle US-Börsen) 2018–2026, 48 Aktien/ETFs; dazu Scanner über alle US-Aktien.
- **Entwicklung nur 2018–2023.** Der Zeitraum **2024-01-01 bis 2026-11-25 bleibt gesperrt** und wird erst ganz am
  Ende EINMAL mit den wenigen Kandidaten getestet (sonst passt man die Strategie unbemerkt an die Vergangenheit an).
- Kosten je Kauf/Verkauf: ETFs 1 bp, große Aktien 2 bp, wilde Aktien 3 bp; Scanner-Aktien 1 Cent/Aktie + 2 bp;
  Krypto 0,25 % Alpaca-Gebühr + 2 bp. (1 bp = 0,01 %)
- **Bestanden** heißt: (1) 2018–2023 nach Kosten im Plus, Sharpe ≥ 0,7, in mindestens 5 von 6 Jahren im Plus;
  (2) auch mit doppelten Kosten im Plus; (3) Nachbar-Einstellungen ebenfalls im Plus; (4) 2024–2026 im Plus;
  (5) live machbar (Alpaca-Gratisdaten IEX, GitHub alle 5 Min.). Ziel: möglichst ≥ 5 Trades/Tag.
- Jede getestete Variante wird hier mitgezählt (je mehr Versuche, desto größer die Glücks-Gefahr).

## Verlauf
### 25.11. abends – Runde 1 (48 Aktien/ETFs, 5-Min-Kerzen, nur 2018–2023)
Netto = pro Trade nach Kosten. Summe = Gewinn/Verlust auf 10.000 $ über 6 Jahre (ohne Zinseszins).
| Strategie | Trades/Tag | netto/Trade | Sharpe | Jahre im Plus | Urteil |
|---|---|---|---|---|---|
| Nur über Nacht / nur tagsüber halten (SPY, QQQ) | 1 | −0,1 … +1,9 bp | 0,0–0,3 | – | nur Vergleich |
| Letzte halbe Stunde (Gao 2018), 48 Werte | 46 | −4,3 bp | −2,4 | 0/6 | ✗ |
| ORB-Regel QQQ (Zarattini & Aziz 2023) | 1 | +1,2 bp | 0,38 | 4/6 | ✗ (SPY/ETFs/Aktien negativ) |
| ORB fester Korb, Stop 0,1–0,5 ATR, Top 5/20 | 5–12 | −14 … +1,6 bp | −6 … +0,5 | ≤ 4/6 | ✗ |
| RSI(2)-Rückkehr zum Mittelwert (ETFs/Aktien) | 20–135 | −1 … −4 bp | negativ | ≤ 1/6 | ✗ (Kosten fressen alles) |
| Gap schließen / Gap folgen | 4–12 | −16 … +12 bp | −1 … +0,4 | ≤ 3/6 | ✗ (nur 2020 gut) |
| Querschnitt Gewinner/Verlierer seit Eröffnung | 6–10 | −9 … −1 bp | negativ | ≤ 2/6 | ✗ |
| Krypto 24/7 Rauschzone (0,25 % Gebühr) | 10–16 | −52 bp | −15 | 0/3 | ✗ (Gebühr; auch ohne Gebühr ~0) |
| Maschinelles Lernen (Gradient Boosting, 30 Min.), Test 2020–23 | 31–165 | −2,4 … +0,6 bp | ≤ 0,23 | ≤ 2/4 | ✗ |
| **Rauschzonen-Momentum (Zarattini/Aziz/Barbon 2024), SPY+QQQ** | 1,9 | +3,1 bp | **1,00** | 5/6 | **Kandidat** (Kosten x2: Sharpe 0,36) |
| **Rauschzonen-Momentum, Berts 8 Werte** | 7,7 | +2,6 bp | **0,98** | 5/6 (2019 ±0) | **Kandidat**, aber Kosten x2 → negativ |
| Rauschzonen-Momentum, 20 / 48 Werte | 19–47 | −0,4 … −1,9 bp | ≤ 0 | – | ✗ (bei Value-/Bankaktien wirkt es nicht) |
Rauschzone je Wert (Diagnose, NICHT zur Auswahl genutzt): gut bei Tesla, QQQ, SPY, Amazon, XLK, SMH, AMD;
schlecht bei Banken, Öl, Konsum, Pharma (JPM, CVX, WMT, LLY …), IWM, DIA.
Robustheit Rauschzone (Nachbarn: Rückblick 10/20, Takt 20/60 Min., Start 10:30, ohne VWAP-Stop, Hebel 2):
SPY+QQQ Sharpe 0,70–1,07, Berts 8: 0,48–1,18 – alle Nachbarn im Plus → kein Einzeltreffer.
Vor-/nachbörslich (SPY/QQQ 2025–26): vorbörslich nur 2–4 % des Volumens, 5-Min-Schwankung 4–6 bp statt 9–12 bp
→ „den ganzen Tag handeln“ bringt bei Aktien kaum etwas.
Bisher geprüfte Varianten: ca. 130.
### 25.11. spät – Runde 3: Scanner „Stocks in Play“ (alle US-Aktien, 2,45 Mio. Kandidaten-Tage, 2018–2023)
| Strategie | Trades/Tag | netto/Trade | Sharpe | Urteil |
|---|---|---|---|---|
| ORB Stocks in Play (Zarattini/Barbon/Aziz 2024), Top 20, Stop 0,1 ATR, vorsichtige Kerzen-Annahme | 16 | −22 bp | −8 | ✗ |
| … gleiche Regel, günstigste Annahme (Stop in der Einstiegskerze zählt nicht) | 16 | +1,3 bp | 0,30 | ✗ (2 von 6 Jahren Minus) |
| … günstigste Annahme UND ohne Kosten | 16 | +12,9 bp | 3,28 | so sieht es in der Studie aus |
| ORB Stocks in Play, Top 5/10/20, Stop 0,05–1,0 ATR | 4–16 | −30 … +1,7 bp | ≤ 0 | ✗ |
| Trend auf Stocks in Play ab 10:00 mit VWAP-Stop | 10 | −9 bp | −1,2 | ✗ |
**Erkenntnis:** Die Scanner-Strategie lebt von winzigen Stops und fast null Kosten. Mit realistischen Kosten
(1 Cent/Aktie + 2 bp je Seite – bei 10–50-$-Aktien am Morgen eher noch zu wenig) bleibt nichts übrig.
Live-Problem zusätzlich: Mit den Gratis-Echtzeitdaten (IEX) wären im Schnitt nur 7,8 der Top 20 dieselben
Aktien wie mit allen Börsen (SIP) – geprüft für die letzten 120 Handelstage.
Bisher geprüfte Varianten: ca. 150.

### Festgelegte Kandidaten für den Endtest 2024–2026 (vor dem Endtest notiert)
- K1: Rauschzonen-Momentum SPY + QQQ, Parameter wie in der Studie (Rückblick 14 Tage, Prüfung alle 30 Min. ab
  10:00 New York, Stop = Rauschgrenze/VWAP, 2 % Ziel-Tagesschwankung, max. 4x Hebel, Schluss zum Börsenende).
- K2: dieselbe Regel auf Berts 8 Werten (SPY, QQQ, Apple, Microsoft, Nvidia, Amazon, Meta, Tesla).

### ENDTEST 2024-01-01 bis 2026-11-24 (einmalig, nichts danach angepasst)
| Kandidat | Trades/Tag | netto/Trade | Sharpe | 2024 | 2025 | 2026 | Summe auf 10.000 $ | Kosten x2 |
|---|---|---|---|---|---|---|---|---|
| K1 Rauschzone SPY+QQQ | 1,9 | +1,4 bp | 0,31 | +1.875 $ | −47 $ | −212 $ | **+1.616 $** | −1.798 $ |
| K2 Rauschzone Berts 8 | 8,0 | −2,6 bp | −0,81 | −363 $ | −1.306 $ | −416 $ | **−2.085 $** | −5.928 $ |
| Vergleich: SPY kaufen und halten | – | – | – | +23,3 % | +16,4 % | +5,4 % | +51,2 % | – |
Entwicklung 2018–2023 zum Vergleich: K1 +9.667 $ (Sharpe 1,00), K2 +5.311 $ (Sharpe 0,98).

**Ergebnis:** K2 (viele Trades) fällt im Endtest durch. K1 bleibt knapp im Plus (Kriterium 4 erfüllt), aber
deutlich schwächer als 2018–2023, 2025/2026 ungefähr null, mit doppelten Kosten im Minus. Die Studie wurde im
Mai 2024 veröffentlicht – typisch: Bekannte Effekte werden danach schwächer (McLean & Pontiff 2016).
**Keine getestete Strategie schafft viele Trades UND Gewinn.** Je mehr Trades, desto mehr fressen die Kosten.
Insgesamt geprüfte Varianten: ca. 150 (+ 2 Endtests).

## Tägliche Suche (ab 08.12.2026, Regeln in forschung/SUCHE.md)
Versuchs-Zähler: 292 (Stand 19.12.)
STATUS 2026-12-07: Suche eingerichtet – noch nichts Gutes gefunden.

### 08.12. – Idee 1: Pairs Trading auf Tagesbasis (Regel VOR dem Rechnen festgelegt)
- Paare fest (aus SUCHE.md, nichts durchsucht): KO/PEP, V/MA, XOM/CVX, HD/LOW, UPS/FDX, MCD/YUM, JPM/BAC, GS/MS, WMT/TGT.
- Abstand s = log(A) − log(B) (gleich viel Dollar je Seite), z = (s − Mittel 60 Tage) / Std 60 Tage (nur Vortage).
- Einstieg bei |z| > 2,0 am Schlusskurs → Ausführung nächster Eröffnungskurs: teure Seite leer, billige Seite kaufen.
  Ausstieg, wenn z die 0 kreuzt, spätestens nach 20 Handelstagen (ebenfalls nächster Eröffnungskurs).
- Kapital: 10.000 $ gleich auf 9 Paare verteilt (je Paar 1/9: halb lang, halb leer). Kein Zins auf freies Geld.
- Kosten: 2 bp je Seite und Bein (große Aktien), Leihgebühr 0,5 %/Jahr auf das leere Bein; Test mit doppelten Kosten.
- Kurse in tage.npz sind NICHT bereinigt → Aktiensplits werden vorher herausgerechnet (Sprung über Nacht ≈ 1/k).
  Dividenden fehlen (bei ähnlichen Paaren gleichen sie sich grob aus – kleiner Fehler, beide Richtungen möglich).
- Zeiträume: Entwicklung 2016–2022, Prüfung 2023–2024, Rest 2025–2026. Nachbarn: Rückblick 40/90, Einstieg 1,5/2,5,
  Ausstieg bei |z| < 0,5. Vergleich: SPY kaufen und halten (Sharpe).
- **Ergebnis Idee 1:** ✗ durchgefallen. Hauptregel: Entwicklung Sharpe +0,08 (+1,3 % in 7 Jahren, 3 von 7 Jahren
  im Plus, 313 Trades), Prüfung 2023–24 Sharpe −1,32 (−5,9 %, beide Jahre Minus), Rest 2025–26 +0,21. Kosten x2:
  Entwicklung −0,01. Nachbarn: Entwicklung −0,02 … +0,46, Prüfung durchweg ≤ +0,05. Kein Paar ist in allen drei
  Zeiträumen gut. SPY halten zum Vergleich: Sharpe 0,61 / 1,71 / 0,70. Code: forschung/paare.py.
  Die 5-Min-Variante wird NICHT extra getestet: schon auf Tagesbasis kein Effekt, und mehr Trades = mehr Kosten.
  Versuche: Hauptregel + Kosten x2 + 5 Nachbarn = 7 → Zähler 159.

### 08.12. – Idee 2: Kurzfristige Umkehr auf Tagesbasis (Regel VOR dem Rechnen festgelegt)
- Werte (fest): SPY, QQQ, IWM, DIA + Sektor-ETFs XLK, XLF, XLE, XLV, XLY, XLI, XLP, XLU, XLB, XLRE (14 ETFs).
- Kauf, wenn am Schluss: Kurs > 200-Tage-Linie UND RSI(2) < 10 (Wilder) → Ausführung nächster Eröffnungskurs.
  Verkauf, wenn Schluss > 5-Tage-Linie, spätestens nach 10 Handelstagen (nächster Eröffnungskurs). Nur lang.
- Kapital: 10.000 $ gleich auf 14 ETFs (je 1/14), freies Geld ohne Zins. Kosten 1 bp je Seite, Test mit 2 bp.
- Kurse unbereinigt (Dividenden fehlen bei Strategie UND beim SPY-Vergleich; Splits werden herausgerechnet).
- Zeiträume wie oben. Nachbarn: RSI < 5, RSI < 15, RSI(3) < 10, Ausstieg 3- bzw. 10-Tage-Linie, ohne 200-Tage-Filter.
- **Ergebnis Idee 2:** ✗ kein Kandidat (Hürde Sharpe ≥ 0,8 verfehlt). Hauptregel: Entwicklung Sharpe +0,25
  (+8,3 % in 7 Jahren, 5 von 7 Jahren im Plus, 628 Trades), Prüfung 2023–24 Sharpe +0,71 (+4,5 %), Rest 2025–26
  Sharpe +1,50 (+9,6 %). Kosten x2 kaum anders (0,22 / 0,65 / 1,45) – Kosten sind hier kein Problem (wenige Trades,
  ETFs). Nachbarn alle ähnlich, Entwicklung −0,02 … +0,40. Geld ist nur ~13 % der Zeit im Markt, darum kleine Summen.
  SPY halten ist besser (0,61 / 1,71 / 0,70 in Entwicklung/Prüfung). Beobachtung: Der Effekt ist 2023–26 stärker als
  2016–22 – aber genau das darf man nicht nachträglich „einstellen“. Ohne 200-Tage-Filter: 2018 und 2020 je −8 %.
  Code: forschung/umkehr.py. Versuche: Hauptregel + Kosten x2 + 6 Nachbarn = 8 → Zähler 167.
STATUS 2026-12-08: nichts Gutes gefunden (heute: Pairs Trading Tagesbasis + kurzfristige Umkehr RSI 2 auf ETFs)

### 09.12. – Idee 3: Monatswechsel- und Feiertags-Effekt (Regel VOR dem Rechnen festgelegt)
- Werte (fest): SPY, QQQ, IWM, DIA, je 1/4 des Kapitals. Nur lang, freies Geld ohne Zins.
- Hauptregel Monatswechsel (Lakonishok/Smidt 1988, McConnell/Xu 2008: Tag −1 bis +3): Kauf zum Eröffnungskurs des
  letzten Handelstags im Monat, Verkauf zum Eröffnungskurs des 4. Handelstags im neuen Monat (4 Nächte im Markt).
  Der Börsenkalender ist vorher bekannt → keine Zukunftsinfo.
- Variante Feiertag: zusätzlich Kauf zum Eröffnungskurs des Tags vor einem Börsenfeiertag (Werktag ohne Handel),
  Verkauf zum Eröffnungskurs des nächsten Handelstags.
- Kosten 1 bp je Seite (ETFs), Test mit 2 bp. Kurse unbereinigt (Dividenden fehlen auch beim SPY-Vergleich).
- Zeiträume: Entwicklung 2016–2022, Prüfung 2023–2024, Rest 2025–2026. Nachbarn: Fenster −2…+3, −1…+2, −3…+5;
  nur SPY. Vergleich: SPY kaufen und halten (Sharpe). Wochentag-Effekte kommen zu Idee 5 (Montag/Freitag).
- **Ergebnis Idee 3:** ✗ kein Kandidat. Hauptregel: Entwicklung Sharpe +0,45 (+25,8 % in 7 Jahren, 5 von 7 Jahren im
  Plus, 340 Trades) – aber fast alles aus 2020 (+22,7 %, Corona-Erholung); ohne 2020 bleiben ~+3 %. Prüfung 2023–24
  Sharpe +0,06 (+1,0 %, 2024 Minus), Rest 2025–26 +0,75. Kosten x2 kaum anders (0,42 / 0,03 / 0,72).
  + Feiertag: 0,52 / 0,05 / 0,97 – Feiertag allein: 0,03 / −0,43 / 0,57 (kein eigener Effekt).
  Nachbarn: −2…+3: 0,47 / 0,30 / 0,30; −1…+2: 0,41 / −0,64 / 0,87; −3…+5: 0,77 / 0,96 / 0,22 (38 % der Tage im Markt –
  das ist schon fast „Markt halten“ und wird NICHT nachträglich zur Hauptregel gemacht); nur SPY: 0,52 / 0,33 / 0,67.
  SPY halten ist in allen Zeiträumen gleich gut oder besser (0,61 / 1,71 / 0,70). SPY je Tag im Fenster vs. sonst:
  +8,9 / +3,2 bp (2016–22), +5,3 / +9,7 bp (2023–24), +10,0 / +3,6 bp (2025–26) → Effekt wackelig, nicht verlässlich.
  Code: forschung/kalender.py. Versuche: Hauptregel + Kosten x2 + Feiertag (+x2) + nur Feiertag + 3 Nachbarn
  + nur SPY = 9 → Zähler 176.
STATUS 2026-12-09: nichts Gutes gefunden (heute: Monatswechsel- und Feiertags-Effekt auf SPY/QQQ/IWM/DIA)

### 10.12. – Idee 4: Trendfolge auf Tagesbasis (Zeitreihen-Momentum) + Rotation (Regel VOR dem Rechnen festgelegt)
- Teil A, Hauptregel (Moskowitz/Ooi/Pedersen 2012, Faber 2007): 21 breite ETFs über alle Anlageklassen, fest:
  SPY, QQQ, IWM, EFA, EEM, EWJ, EWG, EWU, EWZ, FXI, INDA, TLT, IEF, LQD, HYG, TIP, GLD, SLV, DBC, USO, VNQ.
  Am Schlusskurs des letzten Handelstags im Monat: 12-Monats-Rendite (252 Tage) > 0 → halten, sonst Bargeld (ohne Zins).
  Ausführung am nächsten Eröffnungskurs. Jeder ETF hat ein festes Fach von 1/21 des Kapitals. Nur lang.
- Teil B, Rotation Sektoren: 10 Sektor-ETFs (XLK, XLF, XLE, XLV, XLY, XLI, XLP, XLU, XLB, XLRE; XLC fehlt bis 2018 →
  nicht dabei). Monatlich die 3 mit der besten 12-Monats-Rendite ohne den letzten Monat (12-1), je 1/3 – aber nur,
  wenn deren 12-Monats-Rendite > 0, sonst dieses Drittel Bargeld.
- Teil C, Rotation Länder: SPY, EFA, EEM, EWJ, EWG, EWU, EWZ, FXI, INDA – gleiche Regel, die besten 2 (je 1/2).
- Kosten 1 bp je Seite (ETFs) auf den Umschlag, Test mit 2 bp. Kurse unbereinigt: Dividenden fehlen (bei Anleihen-
  ETFs 3–5 %/Jahr – benachteiligt Teil A etwas, der SPY-Vergleich hat auch keine Dividende); Splits werden
  herausgerechnet (inkl. USO 1:8 im Jahr 2020). Wegen 12 Monaten Anlauf beginnt die Entwicklung erst 2017.
- Zeiträume: Entwicklung bis 2022, Prüfung 2023–2024, Rest 2025–2026. Nachbarn Teil A: Rückblick 3, 6, 9 Monate,
  10-Monats-Linie statt Rendite (Faber), lang/leer statt lang/Bargeld (Leihe 0,5 %/Jahr), Fächer nach Schwankung
  gewichtet (Ziel gleich viel Risiko je ETF). Nachbarn B/C: Top 2 bzw. Top 4 / Top 1 bzw. Top 3, Rückblick 6-1.
  Vergleich: SPY kaufen und halten (Sharpe 0,61 / 1,71 / 0,70 laut Idee 1).
- **Ergebnis Idee 4:** ✗ kein Kandidat (alle drei Teile verfehlen Sharpe ≥ 0,8 in der Entwicklung und schlagen SPY nicht).
  Daten-Fehler unterwegs gefunden und behoben: EWJ hatte im Nov. 2016 eine Zusammenlegung 1:4 (+302 % „Sprung“),
  die die Split-Erkennung nicht kannte (jetzt 1/4 und 1/8 ergänzt; betrifft nur trend.py, frühere Ideen nutzten EWJ nicht).
  SPY halten zum Vergleich (2017–22 / 2023–24 / 2025–26): Sharpe 0,57 / 1,71 / 0,70, größter Einbruch −32 / −10 / −20 %.
  - A Trendfolge 21 ETFs: Sharpe +0,32 / +0,39 / +1,06 (Summe +12,8 / +5,2 / +20,0 %, 318 Trades, 4 von 6 Entw-Jahren
    im Plus). Kosten x2 gleich (Kosten egal, wenige Trades). Nachbarn: Rückblick 3/6/9 Monate 0,52…0,61 / ~0,40 /
    0,93…1,30; 10-Monats-Linie 0,49 / 0,38 / 1,18; lang/leer 0,03 / −0,45 / 0,90; nach Schwankung 0,31 / 0,49 / 0,87.
    Stärke ist nur das Risiko: größter Einbruch −17 / −6 / −9 % statt SPY −32 / −10 / −20 %. Rendite aber viel kleiner.
  - B Sektor-Rotation Top 3: 0,51 / 0,80 / 0,92 (+56,9 / +21,9 / +29,5 %, 149 Trades); Kosten x2 gleich.
    Nachbarn Top 2: 0,63 / 0,79 / 0,40; Top 4: 0,49 / 0,82 / 0,76; Rückblick 6-1: 0,36 / 0,60 / −0,42.
    Ist fast immer zu 97 % in Aktien → im Grunde „Markt mit anderen Gewichten“, nicht besser als SPY halten.
  - C Länder-Rotation Top 2: −0,20 / +0,31 / +0,56 (2018 und 2022 je −23 %). Nachbarn alle ≤ −0,19 in der Entwicklung.
  Versuche: A 8 (Haupt + x2 + 6 Nachbarn), B 5, C 5 = 18 → Zähler 194. Code: forschung/trend.py.
  Merkposten für Idee „Kombinationen“: A hat kleine Einbrüche – als Baustein für ein Portfolio evtl. nützlich, allein nicht.
STATUS 2026-12-10: nichts Gutes gefunden (heute: Trendfolge 21 ETFs + Rotation Sektoren/Länder)

### 11.12. – Idee 5: Über Nacht vs. tagsüber + Wochenend-Effekt (Regel VOR dem Rechnen festgelegt)
- Werte (fest): SPY, QQQ, IWM, DIA, je 1/4 des Kapitals. Nur lang, freies Geld ohne Zins.
- Teil A, Hauptregel „Über Nacht“ (Cliff/Cohen/Polk 2018, Lou/Polk/Skouras 2019: Aktienrenditen entstehen fast nur
  über Nacht): jeden Handelstag Kauf zum Schlusskurs (Market-on-Close), Verkauf zum nächsten Eröffnungskurs
  (Market-on-Open). Jeden Tag ein Trade je ETF. Kosten 1 bp je Seite (= 2 bp pro Nacht), Test mit 2 bp je Seite.
- Teil B „Tagsüber“: Kauf Eröffnung, Verkauf Schluss desselben Tags (das Gegenstück; Kosten gleich).
- Teil C „Ohne Wochenende“ (Wochenend-/Montags-Effekt, French 1980): Markt halten (Schluss→Schluss), aber Verkauf am
  Freitag-Schluss (bzw. letzter Handelstag der Woche) und Wiederkauf am Montag-Schluss (erster Handelstag der Woche).
  Ein Hin und Zurück pro Woche. Kosten 1 bp je Seite, Test mit 2 bp.
- Wochentag vorher bekannt → keine Zukunftsinfo. Kurse unbereinigt: Dividenden fehlen. Achtung: Der Dividenden-
  Abschlag passiert über Nacht → Teil A wird um die Dividende (~1,5 %/Jahr) benachteiligt; der SPY-Vergleich hat
  ebenfalls keine Dividende. Wird beim Ergebnis erwähnt, nicht herausgerechnet.
- Zeiträume: Entwicklung 2016–2022, Prüfung 2023–2024, Rest 2025–2026. Nachbarn A: nur SPY, nur QQQ, nur Nächte
  Mo–Do (ohne Wochenende), nur wenn Schluss > 200-Tage-Linie. Nachbarn C: nur SPY, auch Montag-Schluss→Dienstag
  nicht halten (2 Tage raus). Vergleich: SPY kaufen und halten (Sharpe).
- **Ergebnis Idee 5:** ✗ kein Kandidat. SPY halten (Schluss→Schluss, ohne Dividende): Sharpe 0,58 / 1,74 / 0,71.
  Vor Kosten stimmt der Effekt: Nacht im Schnitt +2,5 … +7,6 bp, tagsüber −1,9 … +6,0 bp (bei IWM ist tagsüber
  sogar negativ). Aber jeden Tag rein und raus kostet 2 bp pro Nacht (≈ 5 % im Jahr) – das frisst fast alles.
  - A Über Nacht, 4 ETFs: Sharpe +0,34 / +1,01 / +0,41 (+30,5 / +18,1 / +9,6 %, 7.048 Trades = jede Nacht je ETF,
    2022 −19 %). Kosten x2: −0,05 / +0,45 / 0,00 → durchgefallen. Nachbarn: nur SPY 0,12 / 0,93 / 0,44; nur QQQ
    0,29 / 1,31 / 0,56; nur Nächte Mo–Do 0,53 / 1,21 / −0,17; nur über 200-Tage-Linie 0,93 / 0,90 / 0,58 (Einbruch
    nur −9 %) – ABER mit Kosten x2 nur 0,43 / 0,35 / 0,06 und in der Prüfung schlechter als SPY (1,74). Nachbar wird
    NICHT nachträglich zur Hauptregel. Dazu: Dividenden-Abschlag fällt über Nacht → A ist um ~1,5 %/Jahr benachteiligt,
    das ändert am Urteil nichts (Kosten x2 wiegen mehr).
  - B Tagsüber: −0,18 / +0,16 / −0,17 → nichts.
  - C Ohne Wochenende: 0,56 / 1,10 / −0,11 (Kosten x2 0,50 / 1,02 / −0,17) – genauso gut wie SPY halten, nicht
    besser; 2025–26 im Minus. Einen Montags-Effekt gibt es in diesen Daten nicht mehr. Nachbarn: nur SPY 0,57 / 1,29 /
    −0,14; 2 Tage raus 0,14 / 1,21 / −0,26.
  Lehre: Der Über-Nacht-Effekt ist echt, aber zu klein für tägliche Trades. Ohne Kosten-Vorteil (z. B. ohne Gebühr
  UND ohne Spread) nicht nutzbar. Merkposten für „Kombinationen“: nichts Brauchbares.
  Versuche: A 6 + 1 Diagnose (200-Tage, x2), B 1, C 4 = 12 → Zähler 206. Code: forschung/nacht.py.
STATUS 2026-12-11: nichts Gutes gefunden (heute: Über Nacht vs. tagsüber + Wochenend-Effekt auf SPY/QQQ/IWM/DIA)

### 12.12. – Idee 6: Volatilitäts-Regime als Filter (Regel VOR dem Rechnen festgelegt)
- Teil A, Hauptregel „Schwankungs-gesteuert“ (Moreira/Muir 2017, Volatility-Managed Portfolios): nur SPY.
  Am Schlusskurs des letzten Handelstags im Monat: σ = Standardabweichung der täglichen Schluss→Schluss-Renditen der
  letzten 21 Handelstage × √252. Anteil SPY w = min(1; 0,15 / σ), Rest Bargeld ohne Zins, kein Hebel.
  Umschichtung am nächsten Eröffnungskurs, Kosten 1 bp × |Änderung von w|, Test mit 2 bp.
  Nachbarn: Ziel 12 % / 18 %, Fenster 10 / 63 Tage, wöchentlich statt monatlich, 4 ETFs (SPY/QQQ/IWM/DIA je 1/4).
- Teil B „VIXY-Ampel“: SPY halten, solange der VIXY-Schluss UNTER seiner 50-Tage-Linie liegt (Angst fällt), sonst
  Bargeld. Täglich am Schluss prüfen, Ausführung nächster Eröffnungskurs, Kosten 1 bp je Seite, Test 2 bp.
  VIXY hat mehrere Zusammenlegungen (Reverse Splits) → werden herausgerechnet. Nachbarn: 20- / 100-Tage-Linie.
- Teil C „Umkehr nur bei hoher Schwankung“ (Nagel 2012: kurzfristige Umkehr ist in unruhigen Zeiten stärker):
  exakt die Regel von Idee 2 (14 ETFs, RSI(2) < 10, über 200-Tage-Linie, raus über 5-Tage-Linie / 10 Tage), aber
  Kauf nur, wenn die 21-Tage-Schwankung des SPY über ihrem Median der letzten 252 Tage liegt. Kosten x2.
  Nachbarn: 63-Tage-Schwankung statt 21; Gegenprobe „nur bei ruhiger Börse“ (zeigt, ob der Filter überhaupt trennt).
- Kurse unbereinigt (Dividenden fehlen auch beim SPY-Vergleich), Splits herausgerechnet. Zeiträume: Entwicklung
  2016–2022, Prüfung 2023–2024, Rest 2025–2026. Vergleich: SPY halten (Sharpe 0,58 / 1,74 / 0,71). Hürde wie immer.
- **Ergebnis Idee 6:** ✗ kein Kandidat. SPY halten (Eröffnung→Eröffnung, ohne Dividende): Sharpe 0,61 / 1,71 / 0,70,
  größter Einbruch −37 / −10 / −22 %. VIXY-Zusammenlegungen 1:4 (2017, 2021, 2024) und 1:5 (2016, 2023) herausgerechnet.
  - A Schwankungs-gesteuert SPY: Sharpe 0,64 / 1,70 / 0,61 (+60 / +43 / +18 %, 58 Umschichtungen, im Schnitt 89 %
    investiert). Kosten x2 gleich. Nachbarn: Ziel 12 % 0,65 / 1,67 / 0,57; Ziel 18 % 0,59 / 1,71 / 0,65; Fenster 10
    0,65 / 1,74 / 0,60; Fenster 63 0,50 / 1,73 / 0,55; wöchentlich 0,66 / 1,64 / 0,56; 4 ETFs 0,63 / 1,43 / 0,61.
    Ergebnis: Der Einbruch wird kleiner (−28 statt −37 %), aber der Sharpe bleibt praktisch der von SPY – ohne Hebel
    bringt die Steuerung nur „weniger SPY“. Hürde 0,8 in der Entwicklung klar verfehlt.
  - B VIXY-Ampel (50 Tage): 0,48 / 1,29 / 0,71 (2022 −31 %: Ampel war im falschen Moment grün). Kosten x2 0,46 / 1,27.
    Nachbarn: 20 Tage **0,92 / 1,66 / 0,55** (92 Trades, Einbruch −24 / −7 / −8 %); 100 Tage 0,40 / 1,58 / 0,47.
    Die 20-Tage-Variante sieht in der Entwicklung gut aus, ist aber nur ein Nachbar (wird NICHT nachträglich zur
    Hauptregel), die Nachbarn daneben fallen weit ab (0,48 / 0,40 = wackelig), und in Prüfung UND Rest ist sie
    schlechter als SPY halten. → kein Kandidat.
  - C Umkehr nur bei hoher Schwankung: 0,01 / 0,98 / 0,98 (256 / 76 / 111 Trades, nur ~5 % investiert). Kosten x2
    0,00 / 0,95. Nachbar 63 Tage −0,13 / 1,20 / 1,20. Gegenprobe „nur ruhige Börse“: 0,72 / −0,03 / 1,13 – also genau
    umgekehrt zur Literatur in der Entwicklung, aber nicht stabil. Der Filter trennt nicht verlässlich.
  Lehre: Schwankung hilft beim Risiko (kleinere Einbrüche), nicht bei der Rendite pro Risiko. Merkposten für
  „Kombinationen“: A und B-20 als Risikobremse für einen Baustein, allein schlagen sie SPY nicht.
  Versuche: A 8 (Haupt + x2 + 6 Nachbarn), B 4, C 4 = 16 → Zähler 222. Code: forschung/schwankung.py.
STATUS 2026-12-12: nichts Gutes gefunden (heute: Volatilitäts-Regime – Schwankungs-Steuerung, VIXY-Ampel, Umkehr-Filter)

### 13.12. – Idee 7: Krypto-Trendfolge auf Tagesbasis (Regel VOR dem Rechnen festgelegt)
- Werte (fest): BTC und ETH (Alpaca-Tageskerzen, UTC-Tage, 7 Tage/Woche), je 1/2 des Kapitals. Nur lang, freies Geld
  ohne Zins. Daten gibt es erst ab 2021-01-01 → Entwicklung nur 2021–2022 (ein Boom- und ein Crash-Jahr, nach
  50 Tagen Anlauf) – das macht jedes Ergebnis weniger belastbar und wird beim Urteil erwähnt.
- Hauptregel (Zeitreihen-Momentum, Liu/Tsyvinski 2021; gleitende Linien, Detzel u. a. 2021): **einmal pro Woche**
  am Sonntag-Schluss (UTC) prüfen: Schluss > 50-Tage-Linie → die nächste Woche halten, sonst Bargeld. Ausführung zum
  nächsten Eröffnungskurs (Montag 00:00 UTC). Wöchentlich statt täglich, damit es wenige Trades gibt.
- Kosten: 0,25 % Alpaca-Gebühr + 2 bp Spread = 0,27 % je Seite; Test mit doppelten Kosten (0,54 %).
- Nachbarn: täglich statt wöchentlich prüfen; 20-Tage-Linie; 100-Tage-Linie; 200-Tage-Linie (Anlauf länger,
  Entwicklung startet dann erst Mitte 2021); Signal „28-Tage-Rendite > 0“ statt Linie; nur BTC.
- Zeiträume: Entwicklung bis 2022-12-31, Prüfung 2023–2024, Rest 2025–2026. Sharpe für Krypto mit √365 (jeder Tag
  ist Handelstag), für SPY mit √252. Vergleich: BTC+ETH kaufen und halten (je 1/2) UND SPY halten.
  Hürde wie immer (SUCHE.md Punkt 6), inkl. ≥ 100 Trades und besser als SPY halten (Sharpe).
- **Ergebnis Idee 7:** ✗ kein Kandidat. Alle Zahlen ab 20.02.2021 (nach Anlauf), Kosten 0,27 % je Seite drin.
  Vergleich: BTC+ETH halten Sharpe −0,14 / +1,64 / −0,42 (Einbruch −76 / −36 / −68 %); SPY halten 0,08 / 1,71 / 0,70.
  - Hauptregel wöchentlich, 50-Tage-Linie: Sharpe −0,06 / +1,06 / +0,54 (−24,7 / +93,5 / +26,9 %, Trades 16 / 21 / 20,
    Jahre 2021 +23 %, 2022 −39 %, 2023 +57 %, 2024 +23 %, 2025 +24 %, 2026 +3 %; Einbruch −51 / −37 / −35 %).
    Kosten x2: −0,11 / 0,98 / 0,46. → Entwicklung im Minus, nur 57 Trades, in der Prüfung schlechter als SPY.
  - Nachbarn: täglich −0,33 / 1,48 / 0,96; 20 Tage 0,17 / 0,78 / −0,12; 100 Tage −0,42 / 0,88 / 0,42; 200 Tage
    0,27 / 1,00 / −0,16; nur BTC −0,07 / 1,35 / −0,26; **28-Tage-Rendite > 0 (wöchentlich) 1,00 / 1,59 / 0,74**
    (5 von 6 Jahren im Plus, 2022 −18 %, Kosten x2 0,94 / 1,51 / 0,63; täglich geprüft nur 0,53 / 1,37 / 0,26).
  - Urteil: Die Hauptregel fällt durch. Die 28-Tage-Variante sieht gut aus, ist aber nur ein Nachbar (wird NICHT
    nachträglich zur Hauptregel), hat nur 68 Trades (< 100), ist in der Prüfung schwächer als SPY halten (1,59 vs.
    1,71), Einbrüche bis −39 %, und die Linien-Nachbarn daneben schwanken von −0,42 bis +0,27 → wackelig.
    Ehrliche Stärke: In allen Varianten war der Absturz 2025–26 deutlich kleiner als beim Halten (−52 % → meist im Plus).
  Merkposten für „Kombinationen“: Krypto-Trendfilter als Risikobremse für Krypto, aber unbrauchbar als eigene Taktik
  (zu wenige Trades, Daten erst ab 2021, alles schon angeschaut → nur ein reiner Vorwärtstest wäre noch ehrlich).
  Versuche: Haupt + x2 + 6 Nachbarn + 2 Diagnosen (28 Tage x2, täglich) = 10 → Zähler 232. Code: forschung/krypto_trend.py.
STATUS 2026-12-13: nichts Gutes gefunden (heute: Krypto-Trendfolge BTC/ETH auf Tagesbasis)

### 14.12. – Idee 8: Gehebelte ETFs mit Trendfilter (Regel VOR dem Rechnen festgelegt)
- Werte (fest): TQQQ (3x Nasdaq-100) und UPRO (3x S&P 500), je 1/2 des Kapitals. Nur lang, freies Geld ohne Zins.
- Hauptregel (Trendfilter auf den Basiswert, Faber 2007 / „Leverage for the Long Run“, Gayed/Bilello 2016):
  jeden Handelstag am Schlusskurs prüfen: **Basiswert** (QQQ für TQQQ, SPY für UPRO) schließt über seiner
  200-Tage-Linie → den 3x-ETF halten, sonst Bargeld. Ausführung zum nächsten Eröffnungskurs.
- Kosten: 1 bp je Seite (liquide ETFs), Test mit 2 bp. Die Verwaltungsgebühr (~0,9 %/Jahr) steckt schon im Kurs.
- Nachbarn: 150- und 250-Tage-Linie; nur freitags prüfen; Signal am 3x-ETF selbst statt am Basiswert; Puffer ±2 %
  (rein über 1,02 × Linie, raus unter 0,98 × Linie); nur TQQQ; nur UPRO.
- Gegenproben (zählen nicht als Kandidat): gleiche Regel ungehebelt auf QQQ/SPY (zeigt, was der Filter allein
  bringt); TQQQ/UPRO stur halten (zeigt das Risiko ohne Filter).
- Zeiträume: Entwicklung 2016–2022 (nach 200 Tagen Anlauf), Prüfung 2023–2024, Rest 2025–2026. Kennzahlen: Sharpe
  (√252) auf Tagesrenditen; dazu Endwert MIT Zinseszins und größter Einbruch auf dem echten Kontostand – bei 3x-Hebel
  ist die einfache Summe irreführend. Vergleich: SPY halten (Sharpe). Hürde wie immer (SUCHE.md Punkt 6).
- Risiko ehrlich: 3x-ETFs können an einem Tag −30 % und mehr verlieren (Filter greift erst am nächsten Morgen),
  dazu Verlust durch täglichen Neuausgleich in Seitwärtsphasen.
- **Ergebnis Idee 8:** ✗ kein Kandidat. Werte ab 30.12.2016 (nach Anlauf), Kosten drin, Konto mit Zinseszins.
  Plausibel: TQQQ/UPRO bewegen sich mit Faktor 2,95 / 2,96 zum Basiswert; Splits (TQQQ 5×, UPRO 2×) herausgerechnet.
  Vergleich SPY halten: Sharpe 0,58 / 1,71 / 0,70 (Einbruch −32 / −10 / −20 %).
  Gegenproben: TQQQ+UPRO stur halten 0,60 / 1,61 / 0,50 (Einbruch −77 / −36 / −55 %, 2022 −73 %);
  derselbe Filter ungehebelt auf QQQ+SPY 0,80 / 1,53 / 0,60 (Einbruch −21 / −13 / −11 %).
  - Hauptregel (Basiswert > 200-Tage-Linie, täglich): Sharpe **0,79 / 1,28 / 0,39**, Endwert +360 / +155 / +15 %,
    Trades 31 / 10 / 7 (= 48), Jahre 2017 +93, 2018 −9, 2019 +46, 2020 +62, 2021 +86, 2022 −40, 2023 +55, 2024 +65,
    2025 +26, 2026 −8 %; größter Einbruch −55 / −36 / −33 %. Kosten x2 praktisch gleich (0,79 / 1,28 / 0,39).
  - Nachbarn: 150 Tage 0,80 / 1,30 / 0,55; 250 Tage 0,64 / 1,29 / 0,15; nur freitags 0,79 / 1,22 / 0,40;
    Signal am 3x-ETF selbst 0,90 / 1,12 / 0,42; Puffer ±2 % 0,77 / 1,29 / 0,21; nur TQQQ 0,88 / 1,39 / 0,41
    (Einbruch −58 %); nur UPRO 0,59 / 1,06 / 0,38.
  - Urteil: Entwicklung knapp unter 0,8, nur 48 Trades (< 100), nur 4 von 6 vollen Jahren im Plus, und in Prüfung
    (1,28 vs. 1,71) und Rest (0,39 vs. 0,70) klar SCHLECHTER als SPY halten. Der Hebel macht die Endwerte groß, aber
    nicht den Sharpe: Rendite und Risiko wachsen gleich mit, dazu Hebel-Verlust in Seitwärtsphasen. Der Filter senkt
    den Einbruch (−77 → −55 %), schützt aber nicht vor schnellen Stürzen (2022 −40 %, Aug. 2024 / 2025 je ≈ −35 %).
    Für den Kanal: „3x-ETF mit 200-Tage-Linie“ ist ein beliebter Internet-Tipp – in diesen Daten nicht besser als
    einfach SPY halten, nur wilder.
  Merkposten für „Kombinationen“: nichts Brauchbares (der Filter ist nur eine Risikobremse, wie bei Idee 4/6).
  Versuche: Haupt + x2 + 7 Nachbarn + 2 Gegenproben = 11 → Zähler 243. Code: forschung/hebel.py.
STATUS 2026-12-14: nichts Gutes gefunden (heute: gehebelte ETFs TQQQ/UPRO mit 200-Tage-Linie)

### 15.12. – Idee 9: Doppel-Momentum nach Antonacci (Regel VOR dem Rechnen festgelegt)
- „Kombinationen von Kandidaten“ übersprungen: es gibt keinen Kandidaten, nur Risikobremsen → kommt erst, wenn es
  mindestens zwei Bausteine mit eigenem Vorsprung gibt.
- Werte (fest): SPY (USA), EFA (Industrieländer ohne USA), IEF (US-Staatsanleihen 7–10 J.). Immer 100 % in GENAU
  einem Wert, kein Bargeld, kein Hebel, nur lang.
- Hauptregel (Antonacci 2014, „Global Equities Momentum“): am Schlusskurs des letzten Handelstags im Monat
  12-Monats-Rendite (252 Handelstage, Schluss→Schluss) von SPY und EFA berechnen. Absolutes Momentum: ist die
  bessere der beiden > 0 → den besseren Aktien-ETF halten (relatives Momentum); sonst IEF. Ausführung zum nächsten
  Eröffnungskurs, Kosten 1 bp je Seite (nur bei Wechsel), Test mit 2 bp.
- Nachbarn: 6 und 9 Monate Rückblick; absolutes Momentum gegen SHY-12-Monats-Rendite statt 0 (näher am Original mit
  T-Bills); TLT statt IEF; SHY statt IEF (fast Bargeld); nur absolutes Momentum (SPY oder IEF, ohne EFA).
- Gegenprobe (kein Kandidat möglich): geschätzte Ausschüttungen dazurechnen (Kurse sind unbereinigt!): SPY 1,6 %,
  EFA 2,8 %, IEF 2,3 %, TLT 2,6 %, SHY 1,8 % pro Jahr, auch im Signal und beim SPY-Vergleich. Zeigt, wie sehr die
  fehlenden Dividenden/Zinsen das Ergebnis verzerren (trifft vor allem IEF und EFA).
- Zeiträume: Entwicklung 2016–2022 (nach 252 Tagen Anlauf, also ab Anfang 2017), Prüfung 2023–2024, Rest 2025–2026.
  Sharpe √252 auf Tagesrenditen. Vergleich SPY halten. Hürde wie immer (SUCHE.md Punkt 6).
- Ehrlich vorab: Bei monatlicher Prüfung gibt es nur wenige Wechsel – die Hürde „≥ 100 Trades“ ist praktisch nicht
  zu schaffen. Die Idee wird trotzdem gerechnet, weil sie das bekannteste „Schlag-den-Markt“-Rezept im Netz ist.
- **Ergebnis Idee 9:** ✗ kein Kandidat. Werte ab Januar 2017 (nach 252 Tagen Anlauf), Kosten drin, Konto mit Zinseszins.
  Vergleich SPY halten: Sharpe 0,57 / 1,71 / 0,70 (Einbruch −32 / −10 / −20 %).
  - Hauptregel (12 Monate, absolut > 0): Sharpe **0,32 / 1,33 / 0,63**, Endwert +26 / +36 / +21 %, Wechsel 12 / 4 / 6
    (= 22), Jahre 2017 +18, 2018 −6, 2019 +15, 2020 −6, 2021 +27, 2022 −18, 2023 +9, 2024 +25, 2025 +15, 2026 +5 %;
    größter Einbruch −32 / −11 / −20 %. Kosten x2: 0,31 / 1,32 / 0,62. Zeitanteile Entw.: SPY 75 %, IEF 17 %, EFA 8 %.
  - Nachbarn: 6 Monate 0,04 / 1,50 / 0,38; 9 Monate 0,21 / 1,28 / 0,29; absolut gegen SHY 0,08 / 1,33 / 0,63;
    TLT statt IEF 0,17 / 1,23 / 0,63; SHY statt IEF 0,36 / 1,33 / 0,63; nur absolut (SPY oder IEF) 0,28 / 1,56 / 0,70.
  - Gegenprobe mit geschätzten Ausschüttungen: Hauptregel 0,41 / 1,25 / 0,76 vs. SPY halten 0,66 / 1,83 / 0,79 –
    die fehlenden Dividenden ändern also nichts am Urteil.
  - Urteil: In JEDEM Zeitraum und in JEDER Variante schlechter als SPY halten, nur 22 Wechsel in 10 Jahren (≪ 100).
    Typischer Fehler: März 2020 erst nach dem Crash in Anleihen gewechselt und die Erholung verpasst (2020 −6 % statt
    +16 %), 2022 zu spät raus (−18 %), 2023 zu spät wieder rein (+9 % statt +23 %). Monatliche 12-Monats-Signale sind
    für die schnellen Crashs seit 2018 zu langsam. Die guten Zahlen aus dem Buch stammen v. a. aus 1974–2013 mit langen,
    langsamen Bärenmärkten (2000–02, 2008) – die gab es in unseren Daten nicht.
    Für den Kanal: „Dual Momentum“ ist ein Internet-Klassiker – hier 10 Jahre lang schlechter als einfach SPY halten.
  Merkposten für „Kombinationen“: nichts (gleiche Erkenntnis wie Idee 4/6/8 – Trendfilter senken selten den Einbruch
  und kosten Rendite).
  Versuche: Haupt + x2 + 6 Nachbarn + 1 Gegenprobe = 9 → Zähler 252. Code: forschung/doppel.py.
STATUS 2026-12-15: nichts Gutes gefunden (heute: Doppel-Momentum nach Antonacci SPY/EFA/IEF)

### 16.12. – Idee 10: Wochen-Umkehr im Querschnitt der großen Aktien (Regel VOR dem Rechnen festgelegt)
- Werte: alle 76 Einzelaktien in tage.npz (COIN, PLTR, UBER erst ab Börsengang). **Achtung Überlebens-Verzerrung:**
  Die Liste stammt von 2026 (lauter Gewinner wie NVDA, SMCI, MSTR, PLTR) → jedes Ergebnis wird zu gut. Darum zählt
  vor allem der Vergleich mit „alle 76 gleich gewichtet halten“ (hat dieselbe Verzerrung) – nicht nur mit SPY.
- Hauptregel (Lehmann 1990, Jegadeesh 1990: kurzfristige Umkehr): am Schlusskurs des letzten Handelstags der Woche
  Wochenrendite (Schluss→Schluss, 5 Handelstage bzw. seit letztem Wochenschluss) aller Aktien berechnen. Die
  **10 schlechtesten** kaufen, je 1/10, Ausführung zum nächsten Eröffnungskurs (Montag), eine Woche halten, dann neu
  sortieren (was wieder dabei ist, bleibt liegen). Nur lang, immer voll investiert.
- Kosten: 2 bp je Seite, 3 bp für die wilden (TSLA, MSTR, SMCI, COIN, PLTR) – nur auf den tatsächlichen Umschlag.
  Test mit doppelten Kosten. Kurse unbereinigt: Splits herausgerechnet (inkl. 1:8 GE 2021); Abspaltungen
  (GE 01/2023 + 04/2024, T 04/2022, MMM 04/2024, PFE 11/2020) als Faktor wie ein Split herausgerechnet, sonst sähen
  sie wie Verluste aus. Dividenden fehlen (auch beim Vergleich).
- Teil B (zeigt, ob der Effekt überhaupt da ist, ohne Markt): 10 Verlierer lang, 10 Gewinner leer (je 1/20 Brutto
  pro Aktie, Leihe 0,5 %/Jahr). Gegenproben: alle 76 gleich gewichtet halten (wöchentlich neu gewichtet), SPY halten.
- Nachbarn: 5 bzw. 20 Verlierer; Rückblick 1 Monat (21 Tage) statt 1 Woche; nur kaufen, wenn SPY > 200-Tage-Linie
  (sonst Bargeld); Verlierer relativ zur eigenen Schwankung (Wochenrendite / 60-Tage-Schwankung).
- Zeiträume: Entwicklung 2016–2022, Prüfung 2023–2024, Rest 2025–2026. Sharpe √252 auf Tagesrenditen (Eröffnung→
  Eröffnung), Konto mit Zinseszins. Hürde wie immer (SUCHE.md Punkt 6) – zusätzlich muss die Hauptregel „alle 76
  gleich gewichtet“ im Sharpe schlagen, sonst ist es nur Überlebens-Verzerrung.
- **Ergebnis Idee 10:** ✗ kein Kandidat. Werte ab März 2016, Kosten drin, Konto mit Zinseszins. Abspaltungen und
  GE-Zusammenlegung 1:8 geprüft und herausgerechnet (danach keine falschen Sprünge mehr).
  Vergleich: SPY halten Sharpe 0,65 / 1,71 / 0,70; **alle 76 gleich gewichtet 0,88 / 1,90 / 0,86** (+179 / +69 / +30 %) –
  so stark wirkt allein die Überlebens-Verzerrung der Liste von 2026.
  - Hauptregel (10 Wochen-Verlierer lang): Sharpe **0,68 / 1,79 / 0,69**, Endwert +204 / +139 / +39 %, Trades
    5.914 / 1.768 / 1.718, Jahre 2016 +33, 2017 +34, 2018 −1, 2019 +24, 2020 +63, 2021 −4, 2022 −11, 2023 +50,
    2024 +60, 2025 +23, 2026 +13 %; größter Einbruch −49 / −18 / −26 %; Umschlag ~87× pro Jahr. Kosten x2: 0,63 / 1,71 / 0,64.
  - B (Verlierer lang / Gewinner leer, ohne Markt): 0,15 / 0,26 / 0,03 → der eigentliche Umkehr-Effekt ist praktisch null.
    Die guten Endwerte der Hauptregel kommen vom Markt + Überlebens-Verzerrung + mehr Risiko (Einbruch −49 %), nicht
    von der Umkehr.
  - Nachbarn: 5 Verlierer 0,63 / 1,78 / 0,66 (Einbruch −58 %); 20 Verlierer 0,82 / 1,64 / 0,64; Rückblick 21 Tage
    0,62 / 2,02 / 0,49; nur SPY > 200-Tage-Linie 0,55 / 1,29 / 0,74; relativ zur Schwankung 0,73 / 0,91 / 0,40.
  - Urteil: Entwicklung unter 0,8, nur 4 von 7 Entw-Jahren im Plus, und in JEDEM Zeitraum schlechter als einfach alle
    76 gleich gewichtet halten. Kein Nachbar schlägt die Gleichgewichtung in Entwicklung UND Prüfung. Die Lehmann/
    Jegadeesh-Umkehr war in den 1960–80ern stark; bei den größten US-Aktien ist sie heute weg (bekannte Literatur:
    sie lebt vor allem bei kleinen, illiquiden Aktien – genau da, wo die Kosten hoch sind).
    Für den Kanal: „Kauf die Verlierer der Woche“ hätte hier Geld gebracht – aber nur, weil die Liste lauter
    spätere Gewinner enthält. Ehrlicher Vergleich: alle gleich gewichtet war besser.
  Merkposten für „Kombinationen“: nichts (Teil B ≈ 0).
  Versuche: Haupt + x2 + B + 5 Nachbarn + 1 Gegenprobe = 9 → Zähler 261. Code: forschung/wochen_umkehr.py.
STATUS 2026-12-16: nichts Gutes gefunden (heute: Wochen-Umkehr – 10 Wochen-Verlierer der 76 großen Aktien)

### 17.12. – Idee 11: Volatilitäts-Prämie – VIXY leer verkaufen mit Contango-Filter (Regel VOR dem Rechnen festgelegt)
- Wert: VIXY (kauft laufend 1–2-Monats-VIX-Futures; verliert im Normalfall durch „Contango“ jeden Monat Wert, springt
  aber bei Panik nach oben). Idee: diesen Dauerverlust als Leerverkäufer einsammeln, aber nur in ruhigen Phasen.
- Hauptregel: jeden Handelstag am Schlusskurs prüfen: VIXY schließt **unter seiner 50-Tage-Linie** → ab nächster
  Eröffnung VIXY leer verkaufen in Höhe von **50 % des Kontos** (täglich zur Eröffnung auf −50 % zurückgestellt),
  sonst Bargeld. Kein Zins auf Bargeld/Leerverkaufserlös (vorsichtig).
- Kosten: 2 bp je Seite auf den tatsächlichen Umschlag (inkl. tägliches Zurückstellen), Test mit 4 bp.
  **Leihgebühr 5 %/Jahr** auf den leer verkauften Betrag (vorsichtig, wie in der Idee notiert).
- Rendite-Abschnitt Eröffnung→Eröffnung (Sprünge über Nacht, z. B. 05./06.02.2018, voll drin). Splits (VIXY 1:4)
  herausgerechnet.
- Nachbarn: 20- und 100-Tage-Linie; nur freitags prüfen; Höhe 100 % statt 50 % (zeigt das Pleite-Risiko);
  Filter „SPY über 200-Tage-Linie“ statt VIXY-Linie. Gegenprobe: immer leer (ohne Filter); Leihgebühr 0,5 % statt 5 %.
- Zeiträume: Entwicklung 2016–2022 (nach 100 Tagen Anlauf), Prüfung 2023–2024, Rest 2025–2026. Sharpe √252 auf
  Tagesrenditen des Kontos (mit Zinseszins), dazu größter Einbruch, schlimmster Tag. Vergleich SPY halten. Hürde wie
  immer (SUCHE.md Punkt 6). Zusätzlich ehrlich zeigen: Zusammenhang mit SPY (Korrelation) – Volatilität leer zu
  verkaufen ist im Kern eine Wette auf ruhige Börsen, also kein „unabhängiger“ Effekt.
- **Ergebnis Idee 11:** ✗ kein Kandidat. Werte ab Okt. 2016 (nach 200 Tagen Anlauf), Kosten + Leihe drin, Konto mit
  Zinseszins. VIXY-Zusammenlegungen (1:5 2016, 1:4 2017, 1:4 2021, 1:5 2023, 1:4 2024) herausgerechnet. Plausibel:
  VIXY verliert fast jedes Jahr stark (2016 −70, 2017 −71, 2019 −67, 2021 −75, 2023 −73 %), aber 2018 +73 %, 2020 +15 %;
  größte Sprünge Eröffnung→Eröffnung: 05.08.2024 +66 %, 06.02.2018 +57 %, 16.03.2020 +30 %, 09.04.2025 +29 %.
  Vergleich SPY halten: Sharpe 0,61 / 1,71 / 0,70 (Einbruch −32 / −10 / −20 %).
  - Hauptregel (VIXY < 50-Tage-Linie, −50 %): Sharpe **0,24 / 0,13 / 0,08**, Endwert +20 / ±0 / −1 %, Trades 52 / 17 / 18
    (= 87), Jahre 2016 +12, 2017 +35, 2018 −10, 2019 +22, 2020 −17, 2021 +23, 2022 −29, 2023 +20, 2024 −17, 2025 +7,
    2026 −8 %; größter Einbruch −45 / −30 / −20 %, schlimmster Tag −11 / −11 / −13 %. Korrelation mit SPY +0,5 bis +0,6.
    Kosten x2: 0,23 / 0,12 / 0,07.
  - Nachbarn: 20 Tage 0,52 / 0,47 / −0,19; 100 Tage 0,36 / 0,54 / −0,16 (schlimmster Tag −29 %); nur freitags
    0,40 / 0,52 / 0,99; Höhe 100 % 0,24 / 0,13 / 0,08, aber Einbruch −77 % und Endwert −7 % (Hebel frisst alles);
    Filter SPY > 200-Tage-Linie 0,36 / 0,41 / 0,16 (Einbruch −59 %, schlimmster Tag −33 %).
  - Gegenproben: immer leer ohne Filter 0,37 / 0,62 / 0,17 (Einbruch −69 %, Korr. SPY +0,8); Leihe 0,5 % statt 5 %
    0,31 / 0,21 / 0,15 – auch mit billiger Leihe weit weg.
  - Urteil: Fällt in jedem Punkt durch: Sharpe überall weit unter 0,8, nur 4 von 7 bzw. 1 von 2 Jahren im Plus, < 100
    Trades, klar schlechter als SPY halten. Warum, obwohl VIXY jedes Jahr −70 % macht? (1) Die Sprünge kommen über
    Nacht, bevor der Filter reagiert (Aug. 2024, Feb. 2018); (2) der Filter steigt nach dem Sprung aus und verpasst
    dann genau den schnellen Rückgang danach – er kostet mehr als er schützt (immer leer ist besser als die
    Hauptregel!); (3) täglich auf −50 % zurückstellen heißt nach Verlusten nachverkaufen (teuer) und nach Gewinnen
    zurückkaufen; (4) die Leihgebühr frisst einen Teil. Und: es ist im Kern nur eine versteckte Wette auf steigende
    Aktien (Korrelation bis +0,8), mit schlimmeren Abstürzen als SPY.
    Für den Kanal: „VIX-ETF shorten, der verliert doch jedes Jahr 70 %“ – in diesen Daten schlechter als SPY halten,
    mit Tagesverlusten bis −33 %. Genau so sind 2018 Fonds wie XIV an einem einzigen Tag pleite gegangen.
  Merkposten für „Kombinationen“: nichts (hängt am Aktienmarkt, kein unabhängiger Baustein).
  Versuche: Haupt + x2 + 5 Nachbarn + 2 Gegenproben = 9 → Zähler 270. Code: forschung/vola_praemie.py.
STATUS 2026-12-17: nichts Gutes gefunden (heute: Volatilitäts-Prämie – VIXY leer mit 50-Tage-Linie)

### 18.12. – Idee 12: Drift nach großem Sprung über Nacht (Regel VOR dem Rechnen festgelegt)
- Werte: alle 76 Einzelaktien in tage.npz (wie Idee 10, gleiche Split-/Abspaltungs-Bereinigung). **Achtung
  Überlebens-Verzerrung:** Liste von 2026 → Vergleich vor allem mit „alle 76 gleich gewichtet halten“, nicht nur SPY.
- Idee (Ersatz für Gewinn-Überraschung/PEAD, Bernard/Thomas 1989; Gap-Momentum): Ein großer Sprung nach oben über
  Nacht mit viel Umsatz ist meist echte Neuigkeit (Quartalszahlen) – der Markt verdaut sie langsam, der Kurs driftet weiter.
- Hauptregel: Am Schlusskurs von Tag t prüfen: Eröffnung t / Schluss t−1 − 1 **> +5 %** UND Dollar-Umsatz von Tag t
  (Umsatz × Schlusskurs, unbereinigt → unabhängig von Splits) **≥ 2 ×** Durchschnitt der 20 Tage davor.
  → Kauf zum Eröffnungskurs t+1, **20 Handelstage halten**, Verkauf zum Eröffnungskurs t+21.
- Kapital: jede Position bekommt 1/10 des Kontos, höchstens 10 gleichzeitig; kommen mehr Signale, gewinnen die
  größeren Sprünge, der Rest verfällt. Freies Geld ohne Zins. Nur lang.
- Kosten: 2 bp je Seite, 3 bp für TSLA/MSTR/SMCI/COIN/PLTR; Test mit doppelten Kosten. Dividenden fehlen.
- Teil B (zeigt, ob der Effekt überhaupt da ist): je Ereignis 20-Tage-Rendite MINUS Rendite „alle 76 gleich gewichtet“
  im selben Fenster (Überrendite), Durchschnitt und Trefferquote je Zeitraum. Gegenprobe: Sprung nach UNTEN < −5 %.
- Nachbarn: Sprung > 3 % / > 8 %; halten 10 / 40 Tage; ohne Umsatz-Bedingung; Umsatz ≥ 3 ×.
- Zeiträume: Entwicklung 2016–2022, Prüfung 2023–2024, Rest 2025–2026. Sharpe √252 auf Tagesrenditen (Eröffnung→
  Eröffnung), Konto mit Zinseszins. Hürde wie immer (SUCHE.md Punkt 6) + Hauptregel muss „alle 76 gleich gewichtet“
  im Sharpe schlagen.
- **Ergebnis Idee 12:** ✗ kein Kandidat. Werte ab März 2016, Kosten drin, Konto mit Zinseszins.
  Vergleich: SPY halten Sharpe 0,65 / 1,71 / 0,70; **alle 76 gleich gewichtet 0,88 / 1,90 / 0,86**.
  - Hauptregel (> +5 %, Umsatz ≥ 2×, 20 Tage, 10 Plätze): Sharpe **0,48 / 1,95 / 1,06**, Endwert +53 / +109 / +34 %,
    Trades 295 / 131 / 107 (= 533), Jahre 2016 +10, 2017 +7, 2018 +8, 2019 +8, 2020 +5, 2021 ±0, 2022 +5, 2023 +35,
    2024 +55, 2025 +9, 2026 +23 % (alle Jahre im Plus!); größter Einbruch −25 / −16 / −13 %; im Schnitt nur ~30–50 %
    investiert. Kosten x2: 0,47 / 1,94 / 1,04 (Kosten egal).
  - Teil B (Überrendite je Ereignis gegen „alle gleich gewichtet“, 20 Tage): Entw. Ø +0,5 % (Median −0,3 %, Treffer
    48 %, t = +0,7 → kein Effekt); Prüf. Ø +6,3 % (Median +1,5 %, t = +3,7); Rest Ø +2,8 % (t = +1,9).
    Gegenprobe Sprung nach unten: −0,9 / +1,3 / 0,0 % → nichts.
  - Diagnose (warum ist die Prüfung so gut?): Die Überrendite 2023–24 stammt fast ganz von MSTR (20 Ereignisse,
    Summe +589 %-Punkte), SMCI, COIN, PLTR – genau die Aktien, die nur WEGEN ihres späteren Erfolgs in der Liste von
    2026 stehen. Ohne NVDA/SMCI/PLTR/MSTR/COIN/AVGO: Entw. Ø −0,7 % (t −1,2), Prüf. ±0,0 %, Rest +3,5 % (t +2,2).
    → Der „Effekt“ in der Prüfung ist Überlebens-Verzerrung + Krypto-/KI-Blase, keine verlässliche Drift.
  - Nachbarn: > 3 % **0,87 / 2,00 / 0,37** (447 Trades); > 8 % 0,67 / 2,10 / 0,88; 10 Tage 0,45 / 2,31 / 0,66;
    40 Tage 0,50 / 2,03 / 0,62; ohne Umsatz 0,44 / 2,05 / 0,97; Umsatz ≥ 3× 0,55 / 1,71 / 1,51.
  - Urteil: Entwicklung Sharpe 0,48 ≪ 0,8 und unter „alle gleich gewichtet“ (0,88) → durchgefallen. Kein Nachbar
    schlägt die Gleichgewichtung in Entwicklung UND Prüfung UND Rest (> 3 % ist nur ein Nachbar, Rest 0,37). Ehrliche
    Stärken: sehr gleichmäßig (jedes Jahr im Plus, kleine Einbrüche), wenige Kosten. Die bekannte PEAD-Drift ist bei
    den größten US-Aktien in 2016–22 nicht messbar (passt zur Literatur: Effekt seit 2000ern stark geschrumpft).
    Merkposten (NICHT nachjustieren, nur beobachten): Rest 2025–26 ohne Superstars t = +2,2 – könnte Zufall sein;
    ehrlich prüfbar wäre das nur mit einer Aktienliste ohne Rückschau (Scanner-Daten = alle US-Aktien) oder vorwärts.
    Für den Kanal: „Kauf nach dem Zahlen-Sprung“ sah 2023–24 super aus (+109 %) – aber nur wegen MSTR, SMCI & Co.,
    die man 2023 nicht als „spätere Gewinner“ kennen konnte.
  Merkposten für „Kombinationen“: evtl. als ruhiger Baustein (Korrelation zu prüfen), aber ohne eigenen Vorsprung.
  Versuche: Haupt + x2 + B + Gegenprobe unten + 6 Nachbarn + 1 Diagnose = 11 → Zähler 281. Code: forschung/sprung_drift.py.
STATUS 2026-12-18: nichts Gutes gefunden (heute: Drift nach großem Sprung über Nacht – 76 große Aktien)

### 19.12. – Idee 14: Sprung-Drift unverändert auf den Scanner-Daten (Regel VOR dem Rechnen festgelegt)
- Warum: Idee 12 litt an der Überlebens-Verzerrung (Liste von 2026). Die Scanner-Daten (Lauf 45691734348) enthalten
  Tageskerzen aller US-Aktien, auch später verschwundener („inactive“), die irgendwann Scanner-Kandidat waren.
  Idee 13 (52-Wochen-Hoch) wird vorgezogen-übersprungen, weil das Scanner-Artefakt am 25.12. abläuft; sie kommt morgen.
- Hauptregel **unverändert von Idee 12**: Signal am Schluss von Tag t, wenn Eröffnung t / Schluss t−1 − 1 > +5 % UND
  Dollar-Umsatz t ≥ 2 × Ø der 20 Tage davor → Kauf Eröffnung t+1, 20 Handelstage halten, Verkauf Eröffnung t+21.
  1/10 des Kontos je Position, max. 10 gleichzeitig, größere Sprünge zuerst, freies Geld ohne Zins, nur lang.
- Liquiditäts-Filter (jetzt festgelegt, nur aus Vortagen → keine Zukunftsinfo): Schluss t−1 > 10 $, Ø Dollar-Umsatz
  der 20 Tage vor t > 20 Mio. $, dazu die Scanner-Bedingung am Vortag (Ø-Volumen 14 T. > 1 Mio. Stück, ATR 14 T.
  > 0,50 $), damit die Auswahl zu jedem Zeitpunkt nur bekannte Infos nutzt.
- Kurse sind unbereinigt (raw) → Splits/Zusammenlegungen werden erkannt (Sprung über Nacht ≈ k oder 1/k bei passendem
  Volumen-Sprung) und herausgerechnet; ein Signal an einem Split-Tag zählt nicht. Dividenden fehlen.
- Kosten „kleinere“: 1 Cent/Aktie + 2 bp je Seite; Test mit doppelten Kosten.
- Teil B: je Ereignis 20-Tage-Rendite minus SPY im selben Fenster (Überrendite), Ø/Median/Treffer/t-Wert je Zeitraum.
- Nachbarn wie Idee 12: > 3 % / > 8 %; 10 / 40 Tage halten; ohne Umsatz-Bedingung; Umsatz ≥ 3 ×.
- Zeiträume: Entwicklung 2018–2022 (Daten beginnen 2018), Prüfung 2023–2024, Rest 2025–2026. Sharpe √252 auf
  Tagesrenditen (Eröffnung→Eröffnung), Konto mit Zinseszins. Vergleich SPY halten. Hürde wie immer (SUCHE.md Punkt 6).
  Kein Nachjustieren.
- **Ergebnis Idee 14:** ✗ kein Kandidat – im Gegenteil: ohne Rückschau-Liste ist die „Drift“ nach Sprüngen NEGATIV.
  Daten: 8,7 Mio. Tageskerzen, 5.115 Werte, 02.01.2018 – 25.11.2026; 1.696 Splits/Zusammenlegungen erkannt und
  herausgerechnet; liquide Werte pro Tag: Median 960. Achtung: Das Scanner-Universum enthält auch ETFs (viele Hebel-
  und Gegen-ETFs wie MUU, CONL, UVIX, AMDL) – die Regel von Idee 12 sagt nichts dazu, darum zählt die Hauptregel MIT
  ihnen; eine Diagnose ohne sie steht unten. Delistings: Position endet am letzten verfügbaren Schlusskurs; ein
  Rest-Verlust danach fehlt (macht das Ergebnis eher zu gut, nicht zu schlecht). Einzelne Datenfehler (z. B. WFF +3.180 % an einem Tag) kommen vor.
  Vergleich: SPY halten Sharpe 0,46 / 1,71 / 0,67; alle liquiden Werte gleich gewichtet 0,28 / 0,83 / 0,44.
  - Hauptregel (> +5 %, Umsatz ≥ 2×, 20 Tage, 10 Plätze): Sharpe **+0,29 / −0,49 / −1,41**, Endwert +14 / −44 / −81 %,
    Trades 617 / 249 / 238, Jahre 2018 −10, 2019 +65, 2020 +102, 2021 −28, 2022 −47, 2023 −10, 2024 −38, 2025 −58,
    2026 −56 %; größter Einbruch −81 / −53 / −85 %. Kosten x2: 0,26 / −0,52 / −1,44. Konto schwankt bis ±10 % am Tag.
  - Teil B (Überrendite je Ereignis gegen SPY, 20 Tage, ohne Kosten): Entw. Ø −1,1 % (Median −1,7 %, Treffer 44 %,
    t −2,6, 4.514 Ereignisse); Prüf. Ø −0,8 % (Median −1,7 %, t −1,8); Rest Ø −3,2 % (Median −3,0 %, t −7,2).
    Auch ohne die extremsten 1 % oben/unten negativ.
  - Diagnose ohne ETF-ähnliche Werte (grob erkannt über Korrelation > 0,95 mit einem anderen Wert, 931 Werte raus,
    leider auch ein paar echte Aktien): Hauptregel −0,22 / −0,13 / +0,24 (Endwert −61 / −22 / −60 %); Teil B
    Ø −0,9 / −1,4 / −3,7 % (t −2,2 / −2,9 / −8,3). → Nicht die ETFs sind schuld.
  - Validierung (gleicher Code, nur die Werte aus tage.npz = Rückschau-Liste von 2026): Teil B +1,3 / +4,7 / +0,5 %
    (t +1,1 / +2,7 / +0,3) – das ist das positive Bild von Idee 12. Gleiche Regel, gleicher Code, nur andere Liste →
    das Plus von Idee 12 war Überlebens-Verzerrung, kein Effekt.
  - Nachbarn (alle durchgefallen): > 3 % −0,28 / −0,02 / −0,87; > 8 % −0,18 / −0,66 / +0,47; 10 Tage −0,29 / +0,36 /
    −0,80; 40 Tage −0,34 / −0,16 / +0,40; ohne Umsatz −0,01 / −0,21 / +0,29; Umsatz ≥ 3× −0,15 / −0,36 / −1,18
    (Endwerte fast alle −20 bis −75 %).
  - Urteil: Klar durchgefallen in jedem Punkt. Bei allen liquiden US-Aktien laufen Werte nach einem großen Sprung nach
    oben im Schnitt SCHLECHTER als der Markt (passt zur Literatur über Aufmerksamkeits-Käufe: Kleinanleger kaufen
    Schlagzeilen-Aktien zu teuer, danach geht es zurück). Achtung, das heißt NICHT, dass „Sprünge leer verkaufen“
    funktioniert: Die Verteilung hat riesige Ausreißer nach oben (bis +450 % in 20 Tagen, z. B. QS 2020, TLRY 2018),
    Leerverkauf solcher Werte ist teuer/oft unmöglich – wird hier nicht weiter verfolgt (wäre ein neuer Versuch mit
    eigener vorher festgelegter Regel).
    Für den Kanal: „Kauf, was nach Zahlen springt“ sah mit einer Liste heutiger Gewinner super aus (Idee 12: +109 % in
    2023–24). Mit ALLEN Aktien von damals: −44 % in 2023–24 und −81 % in 2025–26. Lehrstück Überlebens-Verzerrung.
  Merkposten für „Kombinationen“: nichts. Merkposten allgemein: Ergebnisse mit der 76er-Liste (Ideen 10, 12, 13) immer
  skeptisch sehen; wo möglich auf den Scanner-Daten gegenprüfen (Artefakt läuft am 25.12.2026 ab).
  Versuche: Haupt + x2 + B + 6 Nachbarn + 2 Diagnosen (ohne ETF, Validierung) = 11 → Zähler 292.
  Code: forschung/sprung_scanner.py, forschung/sprung_scanner_etf.py (Daten: Scanner-Artefakt, nicht im Repo).
STATUS 2026-12-19: nichts Gutes gefunden (heute: Sprung-Drift auf allen US-Aktien ohne Rückschau-Liste – Effekt negativ)

### 20.12. – Idee 13: Nähe zum 52-Wochen-Hoch (George/Hwang 2004) auf den Scanner-Daten (Regel VOR dem Rechnen festgelegt)
- Warum Scanner statt 76er-Liste: Idee 14 hat gezeigt, wie stark die Rückschau-Liste täuscht. Scanner-Daten = Tageskerzen
  aller US-Werte, die irgendwann Scanner-Kandidat waren, auch verschwundene (Lauf 45691734348, läuft 25.12. ab).
- Idee: Anleger trauen sich nicht, Aktien nahe ihrem Jahreshoch zu kaufen („Anker“) → gute Nachrichten werden dort
  langsam eingepreist, Aktien nahe am Hoch laufen weiter besser als der Rest.
- Hauptregel: Am letzten Handelstag jedes Monats (Schluss t) für jeden liquiden Wert (gleicher Filter wie Idee 14,
  nur Vortage: Schluss t−1 > 10 $, Ø Dollar-Umsatz 20 T. > 20 Mio., Ø-Volumen 14 T. > 1 Mio. Stück, ATR 14 T. > 0,50 $,
  kein Split-Tag) mit mind. 252 Handelstagen Vorgeschichte: Nähe = Schluss t / höchstes Hoch der letzten 252 Tage
  (inkl. t, split-bereinigt). Die **10 Werte mit der größten Nähe** kaufen, je 1/10, zur Eröffnung t+1; halten bis
  zur Eröffnung nach dem nächsten Monatsende, dann neu auswählen. Gleichstand: höherer Dollar-Umsatz zuerst. Nur lang.
- Kosten „kleinere“ 1 Cent/Aktie + 2 bp je Seite, nur für Werte, die rein-/rausgehen (bleibende Werte werden nicht
  nachgewichtet – kleine Vereinfachung); Test mit doppelten Kosten. Verschwindet ein Wert, endet er am letzten
  Schlusskurs, der Platz bleibt bis zum Monatsende Bargeld. Dividenden fehlen. ETFs im Universum zählen mit (wie Idee 14).
- Teil B (ist der Effekt da?): jeden Monat liquide Werte nach Nähe in 10 Gruppen; Monatsrendite (Eröffnung→Eröffnung)
  oberste Gruppe minus alle liquiden gleich gewichtet, dazu unterste Gruppe; Ø, t-Wert je Zeitraum.
- Nachbarn: 5 / 20 Werte; 26-Wochen-Hoch (126 Tage); ganze oberste Zehntel-Gruppe gleich gewichtet.
  Diagnose: ohne ETF-ähnliche Werte (Erkennung aus sprung_scanner_etf.py).
- Zeiträume: Entwicklung 2019–2022 (2018 geht als Vorgeschichte für das 52-Wochen-Hoch drauf), Prüfung 2023–2024,
  Rest 2025–2026. Sharpe √252, Vergleich SPY halten UND alle liquiden gleich gewichtet. Hürde wie immer
  (SUCHE.md Punkt 6). Kein Nachjustieren.
- **Ergebnis Idee 13:** ✗ kein Kandidat. Daten wie Idee 14 (5.115 Werte, 02.01.2018 – 25.11.2026, 1.696 Splits
  herausgerechnet), Kandidaten je Monatsende Median 928. Vergleich: SPY halten Sharpe 0,64 / 1,71 / 0,67;
  alle liquiden gleich gewichtet 0,45 / 0,83 / 0,44.
  - Hauptregel (10 nächste am 52-Wochen-Hoch, monatlich): Sharpe **0,28 / 0,84 / 0,90**, Endwert +16 / +27 / +33 %,
    Trades 461 / 227 / 214, Jahre 2019 +15, 2020 +20, 2021 +8, 2022 −23, 2023 −5, 2024 +33, 2025 +46, 2026 −9 %
    (nur 5 von 8 Jahren im Plus); größter Einbruch −28 / −17 / −21 %. Kosten x2: 0,24 / 0,79 / 0,85.
    Die Auswahl landet oft bei ruhigen ETFs (VIG, DIA, DGRO, IJH …) – die sitzen naturgemäß nah am Hoch.
  - Teil B (Zehntel-Gruppen gegen alle liquiden, Monatsrendite, ohne Kosten): oberste Gruppe Ø +0,03 / +0,09 / −0,19 %
    pro Monat (t +0,05 / +0,22 / −0,39) → **kein Vorsprung der Werte am Hoch**. Unterste Gruppe (weit weg vom Hoch)
    Ø −1,64 / −0,18 / −0,56 % (t −1,9 / −0,3 / −0,7) – nur in der Entwicklung schwach negativ, danach nichts.
  - Nachbarn: 5 Werte 0,28 / 0,80 / 1,67 (Rest gut, Entwicklung schlecht); 20 Werte 0,52 / 0,65 / 0,87; oberstes
    Zehntel 0,69 / 0,76 / 0,50; 26-Wochen-Hoch 0,27 / 1,27 / 0,84. Kein Nachbar besteht (Entwicklung überall < 0,8).
  - Diagnose ohne ETF-ähnliche (932 raus): Hauptregel 0,29 / 0,43 / 0,35; Teil B oberste Gruppe −0,01 / +0,03 / −0,41 %.
  - Urteil: Durchgefallen in jedem Punkt (Sharpe Entw 0,28 ≪ 0,8, schlechter als SPY in allen drei Zeiträumen, nur
    62 % der Jahre im Plus). Der George/Hwang-Effekt (1963–2001 gemessen) ist bei liquiden US-Werten 2019–2026 nicht
    da. Für den Kanal: „Kauf, was am Rekordhoch steht“ klingt schlau, bringt aber nichts – mit allen Aktien gerechnet
    genauso gut wie blind alles kaufen, und schlechter als einfach SPY.
  Merkposten für „Kombinationen“: nichts. Merkposten: „weit weg vom Hoch meiden“ war nur 2019–22 schwach (t −1,9) –
  NICHT nachjustieren; wäre höchstens ein eigener, vorher festgelegter Versuch.
  Versuche: Haupt + x2 + B + 4 Nachbarn + 1 Diagnose = 8 → Zähler 300. Code: forschung/hoch52_scanner.py
  (Daten: Scanner-Artefakt, nicht im Repo).
STATUS 2026-12-20: nichts Gutes gefunden (heute: Nähe zum 52-Wochen-Hoch auf allen US-Aktien)

### 21.12. – Idee 15: Querschnitts-Momentum 12−1 (Jegadeesh/Titman 1993) auf den Scanner-Daten (Regel VOR dem Rechnen festgelegt)
- Idee: Aktien, die im letzten Jahr am stärksten gestiegen sind, laufen im nächsten Monat weiter besser (der letzte Monat
  wird ausgelassen, weil dort eher kurzfristige Umkehr herrscht). Bekanntester „Faktor“ der Forschung – aber mit
  bekannten Absturz-Phasen (Momentum-Crash z. B. 2009, Herbst 2020 / 2021).
- Hauptregel: Am letzten Handelstag jedes Monats (Schluss t) für jeden liquiden Wert (gleicher Filter wie Idee 13/14,
  nur Vortage) mit mind. 252 Handelstagen Vorgeschichte: Momentum = Schluss t−21 / Schluss t−252 − 1 (split-bereinigt,
  Handelstage des Werts). Die **10 Werte mit dem höchsten Momentum** kaufen, je 1/10, zur Eröffnung t+1; halten bis zur
  Eröffnung nach dem nächsten Monatsende. Gleichstand: höherer Dollar-Umsatz zuerst. Nur lang.
- Kosten, Verschwinden, Dividenden, ETFs: genau wie Idee 13 (1 Cent + 2 bp je Seite für Wechsel; Test Kosten x2).
- Teil B: jeden Monat liquide Werte nach Momentum in 10 Gruppen; Monatsrendite oberste/unterste Gruppe minus alle liquiden
  gleich gewichtet; Ø, t-Wert je Zeitraum.
- Nachbarn: 20 Werte; ganzes oberstes Zehntel gleich gewichtet; 6−1-Momentum (Schluss t−21 / Schluss t−126).
  Diagnose: ohne ETF-ähnliche Werte.
- Zeiträume: Entwicklung 2019–2022, Prüfung 2023–2024, Rest 2025–2026. Vergleich SPY halten UND alle liquiden gleich
  gewichtet. Hürde wie immer (SUCHE.md Punkt 6). Kein Nachjustieren.
- **Ergebnis Idee 15:** ✗ kein Kandidat. Daten wie Idee 13/14 (5.115 Werte, 02.01.2018 – 25.11.2026, 1.696 Splits
  herausgerechnet), Kandidaten je Monatsende Median 928. Vergleich: SPY halten Sharpe 0,64 / 1,71 / 0,67;
  alle liquiden gleich gewichtet 0,45 / 0,83 / 0,44.
  - Hauptregel (10 stärkste 12−1, monatlich): Sharpe **0,59 / 0,41 / 0,14**, Endwert +102 / +18 / −32 %, Trades
    204 / 113 / 95, Jahre 2019 +73, 2020 +47, 2021 −2, 2022 −18, 2023 +13, 2024 +5, 2025 −51, 2026 +39 % (5 von 8 im
    Plus); größter Einbruch **−65 / −32 / −56 %**. Kosten x2: 0,58 / 0,40 / 0,13 (Kosten spielen kaum eine Rolle).
    Die 10 Gewinner sind fast immer Raketen mit +1.000 bis +14.000 % im Jahr (2026 z. B. AXTI, SNDK, WOLF, JAN, MULL) –
    extrem wackelig. Einzelne Riesenwerte (WOLF +14.250 %, JAN +7.774 %) sind evtl. Zusammenlegungen/Umstrukturierungen,
    die die Split-Erkennung nicht erwischt – Datenvorbehalt, ändert am Urteil nichts.
  - Teil B (Zehntel-Gruppen gegen alle liquiden, Monatsrendite, ohne Kosten): oberste Gruppe Ø +1,02 / +1,29 / +0,96 %
    pro Monat (t +1,19 / +1,35 / +0,64); unterste −1,07 / −0,58 / −0,73 % (t −1,5 / −0,7 / −1,0); oben−unten
    +2,10 / +1,87 / +1,69 % (t +1,71 / +1,39 / +0,84). → Der Momentum-Effekt ist **in allen drei Zeiträumen in der
    richtigen Richtung**, aber nie statistisch sicher (t < 2) und sehr schwankend.
  - Nachbarn: 20 Werte 0,67 / 0,84 / 0,25 (Einbruch −65 %); oberstes Zehntel gleich gewichtet **0,76 / 0,94 / 0,39**
    (bester, aber Entwicklung < 0,8, Rest schwach, immer schlechter als SPY); 6−1-Momentum 0,05 / −0,09 / −0,44 (klar
    negativ). Kein Nachbar besteht.
  - Diagnose ohne ETF-ähnliche (932 raus): Hauptregel 0,53 / 0,08 / −0,10; Teil B oben−unten +1,91 / +1,84 / +0,59 %.
  - Urteil: Durchgefallen (Sharpe Entw 0,59 < 0,8, Prüf 0,41, nur 62 % der Jahre im Plus, schlechter als SPY in allen
    drei Zeiträumen, Einbrüche bis −65 %). Für den Kanal: „Kauf die größten Gewinner des Jahres“ ist eine Achterbahn –
    2019 +73 %, 2025 −51 %. Am Ende schlechter als einfach SPY.
  Merkposten für „Kombinationen“: Momentum-Zehntel hat als einzige Scanner-Idee bisher in allen 3 Zeiträumen einen
  positiven (aber unsicheren, t ≈ 1,2–1,4) Vorsprung → möglicher schwacher Baustein, kein eigener Kandidat.
  NICHT nachjustieren (z. B. Crash-Schutz) – das wäre ein neuer, vorher festgelegter Versuch.
  Versuche: Haupt + x2 + B + 3 Nachbarn + 1 Diagnose = 7 → Zähler 307. Code: forschung/momentum_scanner.py
  (Daten: Scanner-Artefakt, nicht im Repo).
STATUS 2026-12-21: nichts Gutes gefunden (heute: Momentum 12−1 auf allen US-Aktien – Effekt da, aber zu schwach und zu wild)

### 22.12. – Idee 16: Niedrige Schwankung (Low-Volatility-Anomalie) auf den Scanner-Daten (Regel VOR dem Rechnen festgelegt)
- Idee: Ruhige Aktien bringen nach Risiko (Sharpe) mehr als wilde – viele Anleger zahlen für „Lotterie-Aktien“ zu viel
  und meiden langweilige (Ang u. a. 2006, Frazzini/Pedersen 2014). Hier zählt Sharpe, nicht unbedingt mehr Rendite.
- Hauptregel: Am letzten Handelstag jedes Monats (Schluss t) für jeden liquiden Wert (gleicher Filter wie Idee 13–15,
  nur Vortage) mit mind. 252 Handelstagen Vorgeschichte: Schwankung = Standardabweichung der täglichen Schluss-Renditen
  (log, split-bereinigt) der letzten 252 Handelstage (mind. 200 Werte). Das **ruhigste Zehntel** gleich gewichtet
  kaufen, zur Eröffnung t+1; halten bis zur Eröffnung nach dem nächsten Monatsende. Nur lang.
- Universum: **nur Aktien** – ETF-ähnliche Werte (Erkennung aus sprung_scanner_etf.py) raus, weil ruhige ETFs (Anleihen,
  Dividenden-ETFs) sonst das Zehntel füllen würden. Vorbehalt: die ETF-Erkennung nutzt Korrelationen über den ganzen
  Zeitraum (leichte Rückschau bei der Auswahl des Universums) und wirft ein paar echte Aktien mit raus.
- Kosten, Verschwinden, Dividenden: wie Idee 13 (1 Cent + 2 bp je Seite für Wechsel; Test Kosten x2). Fehlende
  Dividenden benachteiligen ruhige Aktien (oft Dividendenzahler, ~2–3 %/Jahr) – ehrlich erwähnen, nicht einrechnen.
- Teil B: jeden Monat liquide Aktien nach Schwankung in 10 Gruppen; Monatsrendite ruhigste/wildeste Gruppe minus alle
  liquiden gleich gewichtet (Vergleichsreihe enthält alle Werte); Ø, t-Wert je Zeitraum.
- Nachbarn: 10 ruhigste; 50 ruhigste; Schwankung über 126 Tage (mind. 100 Werte). Diagnose: mit ETF-ähnlichen.
- Zeiträume: Entwicklung 2019–2022, Prüfung 2023–2024, Rest 2025–2026. Vergleich SPY halten UND alle liquiden gleich
  gewichtet. Hürde wie immer (SUCHE.md Punkt 6, inkl. Sharpe besser als SPY). Kein Nachjustieren.
- **Ergebnis Idee 16:** ✗ kein Kandidat. Daten wie Idee 13–15 (5.115 Werte, 02.01.2018 – 25.11.2026, 1.696 Splits
  herausgerechnet), Kandidaten je Monatsende Median 928, davon nach ETF-Filter 745. Vergleich: SPY halten Sharpe
  0,64 / 1,71 / 0,67; alle liquiden gleich gewichtet 0,45 / 0,83 / 0,44.
  - Hauptregel (ruhigstes Zehntel, ~75 Werte, monatlich): Sharpe **0,52 / 0,48 / 0,71**, Endwert +32 / +9 / +16 %,
    Trades 742 / 368 / 454, Jahre 2019 +25, 2020 −1, 2021 +16, 2022 −8, 2023 −3, 2024 +12, 2025 +7, 2026 +8 %
    (5 von 8 im Plus); größter Einbruch −34 / −13 / −10 %. Schwankung pro Jahr 15 / 9 / 12 % (SPY 21 / 13 / 18 %).
    Kosten x2: 0,51 / 0,46 / 0,69.
    Ehrlicher Vorbehalt: Der ETF-Filter erwischt nur ETFs mit einem „Zwilling“ – ruhige Einzel-ETFs (USMV, SPLV, XLP,
    MBB, EMB, COWZ, JEPQ …) rutschen trotzdem ins Zehntel. Das Zehntel ist also eine Mischung aus Versorgern,
    Immobilien-/Basiskonsum-Aktien und ruhigen ETFs. Ändert am Urteil nichts (siehe Diagnose mit allen Werten).
    Fehlende Dividenden benachteiligen ruhige Werte um grob 2–3 %/Jahr (≈ +0,2 Sharpe) – selbst dann bliebe die
    Prüfung (≈ 0,7) weit unter SPY (1,71).
  - Teil B (Zehntel-Gruppen der Aktien gegen alle liquiden, Monatsrendite, ohne Kosten): ruhigste Gruppe Ø −0,30 /
    −0,36 / −0,26 % pro Monat (t −0,5 / −0,6 / −0,3); wildeste −0,73 / −0,56 / −1,19 % (t −0,7 / −0,5 / −0,7);
    ruhig−wild +0,44 / +0,20 / +0,93 % (t +0,29 / +0,12 / +0,36). → Ruhige Werte bringen weniger als der Schnitt,
    wilde auch; ein Unterschied ist da, aber statistisch nichts (t < 0,4).
  - Nachbarn: 10 ruhigste 0,20 / 0,33 / 0,65; 50 ruhigste 0,31 / 0,58 / 0,83; Schwankung 126 Tage 0,52 / 0,68 / 0,46.
    Kein Nachbar besteht (Entwicklung überall ≤ 0,52).
  - Diagnose mit ETF-ähnlichen (alle Werte): ruhigstes Zehntel 0,43 / 0,86 / 0,92 (Prüfung/Rest besser, weil Anleihen-
    ETFs mitlaufen) – immer noch unter SPY in Entwicklung (0,64) und Prüfung (1,71). Teil B ruhig−wild t < 0,2.
  - Urteil: Durchgefallen (Sharpe Entw 0,52 < 0,8, Prüf 0,48, nur 62 % der Jahre im Plus, schlechter als SPY in
    Entwicklung und Prüfung). Die Low-Vol-Strategie macht, was sie verspricht – ein Drittel weniger Schwankung –, aber
    nach Risiko ist sie nicht besser als einfach SPY. 2019–2026 war eine Zeit, in der wilde Tech-Riesen den Markt
    trugen; „langweilig gewinnt“ hat in diesen Jahren nicht funktioniert.
    Für den Kanal: „Kauf die langweiligsten Aktien“ – ruhiger Puls, aber weniger Geld als einfach den Markt halten.
  Merkposten für „Kombinationen“: Als Risikobremse denkbar (Einbrüche −10 bis −13 % in 2023–26), aber ohne eigenen
  Vorsprung – wie VIXY-Ampel/Schwankungs-Steuerung (Idee 6). Kein Baustein.
  Versuche: Haupt + x2 + B + 3 Nachbarn + 1 Diagnose = 7 → Zähler 314. Code: forschung/ruhig_scanner.py
  (Daten: Scanner-Artefakt, nicht im Repo).
STATUS 2026-12-22: nichts Gutes gefunden (heute: Niedrige Schwankung auf allen US-Aktien – ruhiger, aber nach Risiko schlechter als SPY)

### 23.12. – Idee 17: Kurzfristige Umkehr 1 Monat (Jegadeesh 1990 / Lehmann 1990) auf den Scanner-Daten (Regel VOR dem Rechnen festgelegt)
- Idee: Aktien, die im letzten Monat am stärksten gefallen sind, holen im nächsten Monat einen Teil wieder auf
  (Überreaktion, Liquiditäts-Druck). In der Forschung einer der ältesten Effekte, aber seit den 2000ern bei großen
  Aktien viel schwächer und stark kostenabhängig. Unterschied zu Idee 10: alle US-Aktien (keine Rückschau-Liste), Monat statt Woche.
- Hauptregel: Am letzten Handelstag jedes Monats (Schluss t) für jeden liquiden Wert (gleicher Filter wie Idee 13–16,
  nur Vortage) mit mind. 252 Handelstagen Vorgeschichte: Monatsrendite = Schluss t / Schluss t−21 − 1 (split-bereinigt,
  Handelstage des Werts). Das **Zehntel mit der schlechtesten Monatsrendite** gleich gewichtet kaufen, zur Eröffnung
  t+1; halten bis zur Eröffnung nach dem nächsten Monatsende. Gleichstand: höherer Dollar-Umsatz zuerst. Nur lang.
- Universum: nur Aktien – ETF-ähnliche raus (wie Idee 16, gleiche Vorbehalte).
- Kosten, Verschwinden, Dividenden: wie Idee 13 (1 Cent + 2 bp je Seite für Wechsel; Test Kosten x2).
- Teil B: jeden Monat liquide Aktien nach Monatsrendite in 10 Gruppen; Monatsrendite Verlierer-/Gewinner-Gruppe minus
  alle liquiden gleich gewichtet; Ø, t-Wert je Zeitraum.
- Nachbarn: 10 größte Verlierer; Rendite über 10 Tage (Schluss t / t−10); Rendite 21 Tage ohne den letzten Tag
  (Schluss t−1 / t−22, gegen Geld-Brief-Effekt). Diagnose: mit ETF-ähnlichen.
- Zeiträume: Entwicklung 2019–2022, Prüfung 2023–2024, Rest 2025–2026. Vergleich SPY halten UND alle liquiden gleich
  gewichtet. Hürde wie immer (SUCHE.md Punkt 6, inkl. Sharpe besser als SPY). Kein Nachjustieren.
- **Ergebnis Idee 17:** ✗ kein Kandidat. Daten wie Idee 13–16 (5.115 Werte, 02.01.2018 – 25.11.2026, 1.696 Splits
  herausgerechnet), Kandidaten je Monatsende Median 928, davon Aktien 745. Vergleich: SPY halten Sharpe 0,64 / 1,71 / 0,67;
  alle liquiden gleich gewichtet 0,45 / 0,83 / 0,44.
  - Hauptregel (Verlierer-Zehntel des Monats, ~75 Aktien, monatlich): Sharpe **0,23 / 0,20 / −0,00**, Endwert +4 / +4 /
    −10 %, Trades 2.937 / 1.449 / 1.930, Jahre 2019 +35, 2020 +21, 2021 −8, 2022 −31, 2023 +9, 2024 −5, 2025 +2,
    2026 −12 % (4 von 8 im Plus); größter Einbruch **−59 / −24 / −29 %**. Kosten x2: 0,20 / 0,15 / −0,04.
    Die Verlierer sind typischerweise Biotech-/Krypto-Werte nach Absturz und gehebelte Gegen-ETFs (GDXD, SOXS, MSTX,
    BMNU – vom ETF-Filter nicht erwischt).
  - Teil B (Zehntel-Gruppen der Aktien gegen alle liquiden, Monatsrendite, ohne Kosten): Verlierer-Gruppe Ø −0,30 /
    −1,08 / −0,71 % pro Monat (t −0,4 / −1,8 / −0,9); Gewinner-Gruppe −0,25 / −0,64 / −0,40 %; Verlierer−Gewinner
    −0,05 / −0,44 / −0,31 % (t ≈ 0). → **Keine Umkehr**: Verlierer des Monats laufen im nächsten Monat eher weiter
    schlechter als der Schnitt (in der Prüfung fast signifikant), nicht besser.
  - Nachbarn: 10 größte Verlierer −0,00 / −0,33 / −0,49 (Einbruch −77 %); 10 Tage 0,15 / 0,48 / 0,20; 21 Tage ohne
    letzten Tag 0,26 / 0,19 / −0,14. Kein Nachbar besteht.
  - Diagnose mit ETF-ähnlichen: 0,25 / 0,35 / −0,23; Teil B Verlierer−Gewinner t < 0,7.
  - Urteil: Durchgefallen (Sharpe überall < 0,3, nur 50 % der Jahre im Plus, weit schlechter als SPY und als „alle
    gleich gewichtet“). Der Lehrbuch-Effekt aus den 1960–80ern ist auf heutigen US-Aktien weg – eher das Gegenteil.
    Für den Kanal: „Kauf die größten Verlierer des Monats“ – das fallende Messer schneidet: 4 von 8 Jahren im Minus.
  Merkposten für „Kombinationen“: kein Baustein (Effekt null bis negativ).
  Versuche: Haupt + x2 + B + 3 Nachbarn + 1 Diagnose = 7 → Zähler 321. Code: forschung/umkehr_scanner.py
  (Daten: Scanner-Artefakt, nicht im Repo).
STATUS 2026-12-23: nichts Gutes gefunden (heute: Kurzfristige Umkehr 1 Monat auf allen US-Aktien – Verlierer laufen eher weiter schlecht)

### 24.12. – Idee 18: Umsatz-Schock / „High-Volume Return Premium“ (Gervais/Kaniel/Mingelgrin 2001) auf den Scanner-Daten (Regel VOR dem Rechnen festgelegt)
- Idee: Aktien, deren Handelsumsatz plötzlich stark steigt, bekommen mehr Aufmerksamkeit → mehr Käufer, Kurs steigt in
  den Folgewochen (Sichtbarkeits-Effekt). In der Studie (1963–1996, NYSE, Tage/Wochen) deutlich; bei heutigen Aktien unklar.
- Hauptregel: Am letzten Handelstag jedes Monats (Schluss t) für jeden liquiden Wert (gleicher Filter wie Idee 13–17,
  nur Vortage) mit mind. 252 Handelstagen Vorgeschichte: Umsatz-Schock = Ø Dollar-Umsatz (Schluss × Stückzahl) der
  letzten 21 Handelstage (t−20 … t) / Ø der 231 Handelstage davor (t−251 … t−21). Das **Zehntel mit dem größten Schock**
  gleich gewichtet kaufen, zur Eröffnung t+1; halten bis zur Eröffnung nach dem nächsten Monatsende. Gleichstand:
  höherer Dollar-Umsatz zuerst. Nur lang. (Dollar-Umsatz ist von Splits kaum betroffen – keine Bereinigung nötig.)
- Universum: nur Aktien – ETF-ähnliche raus (wie Idee 16/17, gleiche Vorbehalte).
- Kosten, Verschwinden, Dividenden: wie Idee 13 (1 Cent + 2 bp je Seite für Wechsel; Test Kosten x2).
- Teil B: jeden Monat liquide Aktien nach Umsatz-Schock in 10 Gruppen; Monatsrendite höchste/niedrigste Gruppe minus
  alle liquiden gleich gewichtet; Ø, t-Wert je Zeitraum.
- Nachbarn: 50 Werte mit größtem Schock; Schock über 5 Tage (t−4 … t) gegen die 231 Tage davor; nur Werte mit
  Monatsrendite (Schluss t / t−21) > 0, davon das Zehntel mit größtem Schock (Schock ohne Absturz). Diagnose: mit ETF-ähnlichen.
- Zeiträume: Entwicklung 2019–2022, Prüfung 2023–2024, Rest 2025–2026. Vergleich SPY halten UND alle liquiden gleich
  gewichtet. Hürde wie immer (SUCHE.md Punkt 6, inkl. Sharpe besser als SPY). Kein Nachjustieren.
- **Ergebnis Idee 18:** ✗ kein Kandidat. Daten wie Idee 13–17 (5.115 Werte, 02.01.2018 – 25.11.2026, 1.696 Splits
  herausgerechnet), Kandidaten je Monatsende Median 928, davon Aktien 745; Schock-Wert Median 1,06. Vergleich: SPY halten
  Sharpe 0,64 / 1,71 / 0,67; alle liquiden gleich gewichtet 0,45 / 0,83 / 0,44.
  - Hauptregel (Zehntel mit größtem Umsatz-Schock, ~75 Aktien, monatlich): Sharpe **0,50 / 0,25 / −0,09**, Endwert +52 /
    +6 / −15 %, Trades 2.390 / 1.233 / 1.493, Jahre 2019 +25, 2020 +43, 2021 −6, 2022 −9, 2023 −4, 2024 +11, 2025 −4,
    2026 −12 % (3 von 8 im Plus); größter Einbruch −50 / −24 / −31 %. Kosten x2: 0,47 / 0,21 / −0,12.
    Die Schock-Werte sind typisch Übernahme-Kandidaten, Biotech nach Studien-News, Aktien nach Absturz (z. B. MRNA,
    SLN, GRML) – viel Nachricht, danach kein Rückenwind.
  - Teil B (Zehntel-Gruppen der Aktien gegen alle liquiden, Monatsrendite, ohne Kosten): größter Schock Ø +0,13 / −0,80 /
    −1,29 % pro Monat (t +0,2 / −1,5 / −1,6); kleinster Schock −0,94 / +0,36 / −0,46 %; oben−unten +1,07 / −1,16 /
    −0,83 % (t +1,1 / −1,9 / −0,7). → In der Entwicklung leicht positiv, danach **umgekehrt**: Aktien mit Umsatz-Schock
    liefen seit 2023 schlechter als der Schnitt. Kein stabiler Effekt.
  - Nachbarn: 50 Werte 0,45 / 0,16 / −0,40; Schock 5 Tage 0,58 / 0,35 / 0,15; nur Monatsrendite > 0 0,25 / 0,20 / −0,60
    (Einbruch −61 %). Kein Nachbar besteht.
  - Diagnose mit ETF-ähnlichen: 0,45 / 0,43 / 0,21; Teil B oben−unten t < 1,2.
  - Urteil: Durchgefallen (Sharpe Entw 0,50 < 0,8, Prüf 0,25, nur 38 % der Jahre im Plus, weit schlechter als SPY).
    Der Aufmerksamkeits-Effekt aus der Studie (1963–1996) ist auf heutigen US-Aktien nicht mehr da – wer heute mit viel
    Umsatz auffällt, ist oft schon „durch“.
    Für den Kanal: „Kauf, worüber alle reden“ – 5 von 8 Jahren im Minus.
  Merkposten für „Kombinationen“: kein Baustein.
  Versuche: Haupt + x2 + B + 3 Nachbarn + 1 Diagnose = 7 → Zähler 328. Code: forschung/umsatz_scanner.py
  (Daten: Scanner-Artefakt, nicht im Repo).

### 24.12. (2. Idee, weil das Scanner-Artefakt morgen abläuft) – Idee 19: Saisonalität im Querschnitt (Heston/Sadka 2008) (Regel VOR dem Rechnen festgelegt)
- Idee: Aktien, die in einem bestimmten Kalendermonat in früheren Jahren gut liefen, laufen im selben Monat wieder
  besser (wiederkehrende Termine: Zahlen, Dividenden, Index-Umschichtungen, Steuer). In der Studie (1965–2002) robust
  und unabhängig von Momentum/Umkehr. Hier nur 2018–2026 Daten → wenige Vorjahre (Vorbehalt, ehrlich).
- Hauptregel: Am letzten Handelstag jedes Monats (Schluss t, Folgemonat M) für jeden liquiden Wert (Filter wie Idee 13–18,
  nur Aktien – ETF-ähnliche raus wie Idee 16–18) mit mind. 252 Handelstagen Vorgeschichte: Saison-Wert = Durchschnitt
  der Monatsrenditen dieses Werts im Kalendermonat M in **allen früheren Jahren** der Daten (Monatsrendite = Schluss
  am letzten Handelstag des Monats / Schluss am letzten Handelstag des Vormonats − 1, split-bereinigt; mind. 1 Vorjahr).
  Das **Zehntel mit dem höchsten Saison-Wert** gleich gewichtet kaufen, zur Eröffnung t+1; halten bis zur Eröffnung nach
  dem nächsten Monatsende. Gleichstand: höherer Dollar-Umsatz zuerst. Nur lang.
- Kosten, Verschwinden, Dividenden: wie Idee 13 (1 Cent + 2 bp je Seite für Wechsel; Test Kosten x2).
- Teil B: Zehntel-Gruppen nach Saison-Wert, oberste/unterste Gruppe minus alle liquiden; Ø, t-Wert je Zeitraum.
- Nachbarn: mind. 2 Vorjahre; 50 Werte; nur das letzte Jahr (gleicher Monat vor 12 Monaten). Diagnose: mit ETF-ähnlichen.
- Zeiträume: Entwicklung 2019–2022 (nur 1–4 Vorjahre!), Prüfung 2023–2024, Rest 2025–2026. Vergleich SPY halten UND alle
  liquiden gleich gewichtet. Hürde wie immer (SUCHE.md Punkt 6, inkl. Sharpe besser als SPY). Kein Nachjustieren.
- **Ergebnis Idee 19:** ✗ kein Kandidat. Daten wie Idee 13–18; erste Auswahl Ende Januar 2019 (nur 1 Vorjahr), Kandidaten
  je Monatsende Median 928, davon Aktien 745. Vergleich: SPY halten Sharpe 0,64 / 1,71 / 0,67; alle liquiden gleich
  gewichtet 0,45 / 0,83 / 0,44.
  - Hauptregel (Zehntel mit höchstem Saison-Wert, ~75 Aktien, monatlich): Sharpe **0,31 / 0,68 / −0,03**, Endwert +21 /
    +31 / −11 %, Trades 2.840 / 1.396 / 1.791, Jahre 2019 +4, 2020 +72, 2021 +3, 2022 −34, 2023 +33, 2024 −1, 2025 +10,
    2026 −19 % (5 von 8 im Plus); größter Einbruch **−55 / −20 / −32 %**. Kosten x2: 0,29 / 0,64 / −0,07.
    Mit so wenigen Vorjahren wählt die Regel vor allem Aktien mit einem einmaligen Riesensprung im selben Monat
    (z. B. HELP +672 %, SHLD +960 %) – das ist Zufall, keine Saison.
  - Teil B (Zehntel-Gruppen der Aktien gegen alle liquiden, Monatsrendite, ohne Kosten): oberste Gruppe Ø +0,23 / +0,22 /
    −1,09 % pro Monat (t +0,4 / +0,3 / −1,1); unterste +0,47 / −0,18 / +0,24 %; oben−unten −0,24 / +0,40 / −1,34 %
    (t −0,3 / +0,5 / −1,0). → Kein Saison-Effekt messbar (Vorzeichen springt).
  - Nachbarn: mind. 2 Vorjahre 0,37 / 0,66 / −0,07; 50 Werte 0,34 / 0,57 / −0,10; nur Vorjahr 0,42 / 0,42 / 0,09.
    Kein Nachbar besteht.
  - Diagnose mit ETF-ähnlichen: 0,24 / 0,83 / −0,06; Teil B oben−unten t < 1,2, Vorzeichen springt.
  - Urteil: Durchgefallen (Sharpe Entw 0,31 < 0,8, Rest negativ, weit schlechter als SPY). Ehrlicher Vorbehalt: Heston/
    Sadka nutzen bis zu 20 Vorjahre – mit 1–7 Jahren ist der Test schwach. Ein fairer Test bräuchte längere Daten
    (Scanner-Daten gibt es nur ab 2018). Nicht wiederholen, solange keine längeren Daten da sind.
    Für den Kanal: „Kauf, was letztes Jahr im Dezember gut lief“ – 2022 −34 %.
  Merkposten für „Kombinationen“: kein Baustein.
  Versuche: Haupt + x2 + B + 3 Nachbarn + 1 Diagnose = 7 → Zähler 335. Code: forschung/saison_scanner.py
  (Daten: Scanner-Artefakt, nicht im Repo).
  Hinweis Daten: Scanner- und 5-Min-Artefakt laufen am 25.12. ab. Weitere Querschnitts-Ideen brauchen danach „Forschung:
  Daten laden“ (teil=scanner bzw. kern, je ca. 75 Min.) – am besten zu Beginn einer Sitzung starten und am Folgetag nutzen.
STATUS 2026-12-24: nichts Gutes gefunden (heute: Umsatz-Schock und Saisonalität auf allen US-Aktien – beide weit unter SPY)

### 25.12. – Idee 20: „Sell in May“ / Halloween-Effekt (Bouman/Jacobsen 2002) auf tage.npz (Regel VOR dem Rechnen festgelegt)
- Idee: Aktien bringen von November bis April deutlich mehr als von Mai bis Oktober („Sell in May and go away“). In der
  Studie in 36 von 37 Ländern, oft bis 1694 zurück. Hier nur 2016–2026 und eine Rückschau-Liste (tage.npz) → Vorbehalt.
- Werte (fest, vorher gewählt): SPY, QQQ, IWM, DIA + alle 11 Sektor-ETFs aus tage.npz (XLB, XLC, XLE, XLF, XLI, XLK, XLP,
  XLRE, XLU, XLV, XLY) = 15 Werte, gleich gewichtet (XLC erst ab 2018 → solange nicht da, Anteil der anderen).
- Hauptregel: Signal am Schluss des letzten Handelstags im Oktober → Kauf zur nächsten Eröffnung; Signal am Schluss des
  letzten Handelstags im April → Verkauf zur nächsten Eröffnung. Sommer (Mai–Okt) in IEF (Anleihen). Kalender vorher
  bekannt → keine Zukunftsinfo. Tagesrendite: Einstiegstag Eröffnung→Schluss, Ausstiegstag Schluss Vortag→Eröffnung.
- Kosten ETFs 1 bp je Seite (auch für IEF-Wechsel), Test mit 2 bp. Kurse unbereinigt: Dividenden fehlen überall (IEF-
  Zins fehlt im Sommer → benachteiligt die IEF-Variante um ~1–2 %/Jahr; wird erwähnt, nicht herausgerechnet).
- Vergleich: dieselben 15 Werte ganzjährig gleich gewichtet halten, und SPY halten (Sharpe). Hürde SUCHE.md Punkt 6.
  Trades = je Wert ein Hin und Zurück pro Jahr (+ IEF) → nur ~15 pro Jahr, ~160 gesamt; im Prüfzeitraum wenige (ehrlich).
- Teil B: je Wert und Jahr Rendite Winter (Nov Y–Apr Y+1) minus Sommer (Mai–Okt Y), ohne Kosten; Ø und t-Wert je
  Zeitraum (Zuordnung nach Jahr Y+1: Entw 2017–2022, Prüf 2023–2024, Rest 2025–2026).
- Nachbarn: Wechsel Ende September / Ende Mai (Okt–Mai drin); Sommer Bargeld statt IEF; nur SPY.
- Zeiträume: Entwicklung 2016–2022, Prüfung 2023–2024, Rest 2025–2026. Kein Nachjustieren.
- **Ergebnis Idee 20:** ✗ kein Kandidat. Vergleich: SPY halten Sharpe 0,59 / 1,73 / 0,70; dieselben 15 Werte ganzjährig
  gleich gewichtet 0,55 / 1,33 / 0,85 (Jahre 2016–2026 alle außer 2018 und 2022 im Plus).
  - Hauptregel (Nov–Apr 15 Werte, Mai–Okt IEF): Sharpe **0,32 / 0,72 / 0,10**, Endwert +31 / +15 / +1 %, Trades
    (Einstiege) 124 / 32 / 32, Jahre 2016 +10, 2017 +9, 2018 −10, 2019 +30, 2020 −3, 2021 +17, 2022 −17, 2023 +8, 2024 +6,
    2025 −1, 2026 +2 %; größter Einbruch −36 % (Corona-Crash März 2020 fällt in den „guten“ Winter). Kosten x2: praktisch
    gleich (0,32 / 0,72 / 0,10) – Kosten spielen bei 2 Wechseln im Jahr keine Rolle, der Effekt fehlt einfach.
  - Teil B (Winter minus Sommer je Wert und Jahr, ohne Kosten): Entw Ø +1,0 % (t über Jahre +0,2; Jahre +10 / −5 / +7 /
    −11 / +20 / −14 %), Prüf **+15,3 %** (t +4,2, nur 2 Jahre), Rest **−10,4 %** (t −2,8; 2025 −14, 2026 −7 %).
    → Das Vorzeichen springt von Jahr zu Jahr. 2023/24 sah es nach „Sell in May“ aus, 2025/26 lief der Sommer viel besser.
  - Nachbarn: Okt–Mai drin 0,46 / 0,91 / 0,46; Sommer Bargeld 0,37 / 1,21 / 0,22; nur SPY 0,31 / 1,06 / −0,17.
    Kein Nachbar besteht (alle Entw < 0,8, alle schlechter als ganzjährig halten).
  - Diagnose IEF nur im Sommer: −0,12 / −0,62 / −0,36 (Zinsanstieg 2022, Zins fehlt in den Kursen) – Anleihen haben im
    Sommer eher gekostet, aber auch mit Bargeld bleibt die Regel klar unter „halten“.
  - Urteil: Durchgefallen (Entw 0,32 < 0,8; Rest 0,10; in jedem Zeitraum schlechter als ganzjährig halten und als SPY).
    Vorbehalt: nur 10 Winter – zu wenig, um den Effekt endgültig zu widerlegen; die Studie nutzt Jahrhunderte. Für einen
    Trader mit 2026er Daten aber ohne Nutzen: Wer im Sommer raus ist, verpasst im Schnitt genauso viel, wie er spart.
    Für den Kanal: „Sell in May“ – 2025 hätte es 14 % gekostet.
  Merkposten für „Kombinationen“: kein Baustein.
  Versuche: Haupt + x2 + B + 3 Nachbarn + 1 Diagnose = 7 → Zähler 342. Code: forschung/halloween.py (Daten: tage.npz).
  Hinweis Daten: Scanner- und 5-Min-Artefakt sind ab heute abgelaufen. Querschnitts-Ideen brauchen „Forschung: Daten laden“
  (teil=scanner bzw. kern, je ca. 75 Min.). Nächste Idee (21, Fed-Tage) läuft noch auf tage.npz.
STATUS 2026-12-25: nichts Gutes gefunden (heute: „Sell in May“ / Halloween-Effekt auf SPY, QQQ, IWM, DIA + 11 Sektor-ETFs – schlechter als ganzjährig halten)

### 26.12. – Idee 21 (Fed-Tage) zurückgestellt; stattdessen Idee 22: Verfallswoche („Opex-Woche“, Stivers/Sun 2013)
- Idee 21 braucht die offizielle Termin-Liste der Fed. Der Abruf von federalreserve.gov war in diesem unbeaufsichtigten
  Lauf nicht freigegeben (Seitenabruf blockiert). Aus dem Gedächtnis rechnen ist verboten → zurückgestellt, bis die Termine
  im Repo liegen (z. B. forschung/daten/fomc.csv, aus der Fed-Liste abgetippt oder in einem Lauf mit Freigabe geholt).
- Neue Idee 22 (Regel VOR dem Rechnen festgelegt): In der Woche des monatlichen Options-Verfalls (3. Freitag) steigen
  große US-Aktien im Schnitt stärker, in der Woche danach schwächer (Stivers/Sun 2013, „Returns and option activity over
  the option-expiration week“). Kalender vorher bekannt → keine Zukunftsinfo.
- Werte (fest): SPY, QQQ, IWM, DIA gleich gewichtet. Verfallstag = 3. Freitag des Monats; ist das kein Handelstag
  (Karfreitag), der Handelstag davor. Verfallswoche = alle Handelstage derselben Kalenderwoche bis einschließlich Verfallstag.
- Hauptregel: Kauf zur Eröffnung des ersten Handelstags der Verfallswoche, Verkauf zum Schluss des Verfallstags
  (Schlusskurs-Order). Sonst Bargeld (ohne Zins). ~12 Wechsel je Wert und Jahr → 4 × 12 × 11 ≈ 520 Trades.
- Kosten ETFs 1 bp je Seite, Test mit 2 bp. Kurse unbereinigt (Dividenden fehlen – gilt für den Vergleich genauso).
- Vergleich: SPY halten, die 4 Werte gleich gewichtet halten (Sharpe). Hürde SUCHE.md Punkt 6.
- Teil B: Wochenrenditen (Schluss Vorwoche → Schluss Woche, ohne Kosten) der 4 Werte; Ø Verfallswoche minus Ø übrige
  Wochen, t-Wert je Zeitraum; zusätzlich Woche nach dem Verfall.
- Nachbarn: nur Mo–Do der Verfallswoche (ohne Freitag); Einstieg schon zum Schluss des Freitags davor; 15 Werte
  (4 + 11 Sektor-ETFs wie Idee 20). Diagnose: Woche NACH dem Verfall halten.
- Zeiträume: Entwicklung 2016–2022, Prüfung 2023–2024, Rest 2025–2026. Kein Nachjustieren.
- **Ergebnis Idee 22:** ✗ kein Kandidat. Vergleich: SPY halten Sharpe 0,59 / 1,73 / 0,70; die 4 Werte halten 0,59 / 1,48 / 0,68.
  - Hauptregel (Verfallswoche, 4 Werte, sonst Bargeld): Sharpe **−0,15 / +0,21 / −0,76**, Endwert −10,5 / +2,6 / −9,9 %,
    Trades 336 / 96 / 92, Jahre 2016 +4, 2017 +3, 2018 −6, 2019 +12, 2020 0, 2021 −8, 2022 −14, 2023 +6, 2024 −3, 2025 +1,
    2026 −11 % (5 von 11 im Plus); größter Einbruch −24 / −7 / −15 %. Kosten x2: −0,18 / +0,18 / −0,79.
  - Teil B (Wochenrenditen, Ø der 4 Werte, ohne Kosten): Verfallswoche minus übrige Wochen −0,61 % (t −1,8) / −0,24 %
    (t −0,5) / −0,44 % (t −0,7) → eher das GEGENTEIL der Studie (Verfallswoche schwächer), aber nirgends sicher.
    Woche danach minus übrige: +0,15 % (t +0,5) / −0,06 % (t −0,2) / +0,77 % (t +1,4) → Rauschen.
  - Nachbarn: nur Mo–Do 0,11 / 0,65 / −0,51; Einstieg Freitag davor −0,32 / 0,34 / −0,25; 15 Werte −0,28 / 0,25 / −0,59.
    Kein Nachbar besteht.
  - Diagnose Woche NACH dem Verfall halten: 0,49 / 0,59 / 0,79 – positiv, aber < SPY in Entw und Prüf, t-Werte < 1,5.
    Nicht nachträglich zur Regel machen (wäre Ergebnis-Suche); höchstens als eigene neue Idee mit neuen Daten.
  - Urteil: Durchgefallen (Hauptregel negativ in Entw und Rest, weit unter SPY). Der in der Studie (1979–2010) gefundene
    Verfalls-Effekt ist hier nicht da – vermutlich seit wöchentlichen und täglichen Optionen (0DTE) verwässert.
    Für den Kanal: „Verfallstag-Magie“ – 2022 −14 %, 2026 −11 %.
  Merkposten für „Kombinationen“: kein Baustein.
  Versuche: Haupt + x2 + B + 3 Nachbarn + 1 Diagnose = 7 → Zähler 349. Code: forschung/verfall.py (Daten: tage.npz).
  Offen: Idee 21 (Fed-Tage) braucht die Fed-Termine als Datei im Repo (Seitenabruf in unbeaufsichtigten Läufen blockiert).
STATUS 2026-12-26: nichts Gutes gefunden (heute: Verfallswoche / Opex-Woche auf SPY, QQQ, IWM, DIA – negativ, weit unter SPY)

### 27.12. – Idee 21 (Fed-Tage) weiter zurückgestellt (fomc.csv fehlt); stattdessen Idee 23: IBS-Umkehr (Regel VOR dem Rechnen festgelegt)
- Idee: „Internal Bar Strength“ IBS = (Schluss − Tief) / (Hoch − Tief). Schließt ein Index-ETF nahe am Tagestief
  (IBS < 0,2), steigt er am nächsten Tag im Schnitt (Pagonidis 2013, „The IBS Effect: Mean Reversion in Equity ETFs“,
  NAAIM). Verwandt mit Idee 2 (RSI 2, durchgefallen), aber anderes Signal (Lage im Tagesbereich statt Mehrtages-Verlust).
  Ehrlich vorweg: Der Effekt steckt laut Literatur zu großen Teilen in der Nacht – unsere Regel darf erst zur nächsten
  Eröffnung kaufen. Darum Erwartung niedrig.
- Werte (fest): SPY, QQQ, IWM, DIA, je 1/4 des Geldes (eigener Topf je Wert, sonst Bargeld ohne Zins).
- Hauptregel: IBS am Schluss von Tag t < 0,2 → Kauf zur Eröffnung t+1, Verkauf zum Schluss t+1 (Schlusskurs-Order).
  Tage mit Hoch = Tief zählen nicht. Jeder Tag ein eigener Trade.
- Kosten ETFs 1 bp je Seite, Test mit 2 bp. Kurse unbereinigt (Dividenden fehlen, spielt bei 1 Tag kaum eine Rolle).
- Vergleich: SPY halten, die 4 Werte halten (Sharpe). Hürde SUCHE.md Punkt 6 (≥ 100 Trades, Sharpe ≥ 0,8 Entw + Prüf,
  ≥ 70 % Jahre im Plus, Kosten x2 im Plus, Nachbarn im Plus, besser als SPY).
- Teil B: Ø Rendite Eröffnung→Schluss t+1 nach IBS < 0,2 minus Ø Eröffnung→Schluss an allen übrigen Tagen, t-Wert je
  Zeitraum (ohne Kosten); dazu dasselbe für IBS > 0,8.
- Nachbarn: Schwelle 0,1 und 0,3; halten bis zum ersten Schluss mit IBS > 0,8 (Verkauf zur nächsten Eröffnung, max. 10
  Tage); 15 Werte (4 + 11 Sektor-ETFs wie Idee 20).
- Diagnose (NICHT zulässig, nur zum Verstehen): Kauf schon zum Schluss t (bräuchte den Schlusskurs vorher), Verkauf
  Schluss t+1 → zeigt, wie viel vom Effekt in der Nacht steckt.
- Zeiträume: Entwicklung 2016–2022, Prüfung 2023–2024, Rest 2025–2026. Kein Nachjustieren.
- **Ergebnis Idee 23:** ✗ kein Kandidat. Vergleich: SPY halten Sharpe 0,59 / 1,73 / 0,70; die 4 Werte halten 0,59 / 1,48 / 0,68.
  - Hauptregel (IBS < 0,2 → Eröffnung t+1 bis Schluss t+1, 4 Werte): Sharpe **+0,46 / −0,53 / +0,47**, Endwert +22 / −5 / +6 %,
    Trades 1281 / 405 / 326, Jahre 2016 +8, 2017 +2, 2018 −6, 2019 0, 2020 +8, 2021 +2, 2022 +7, 2023 −2, 2024 −3, 2025 +12,
    2026 −6 % (6 von 11 im Plus); größter Einbruch −11 / −8 / −7 %. Kosten x2: 0,32 / −0,75 / 0,34.
  - Teil B (Ø Eröffnung→Schluss am Folgetag, Tag als Einheit, ohne Kosten): nach IBS < 0,2 minus übrige Tage +0,07 % (t +1,3) /
    −0,11 % (t −1,6) / +0,12 % (t +1,0) → Vorzeichen springt, nirgends sicher. Nach IBS > 0,8: −0,04 (t −1,1) / +0,11 (t +1,7)
    / −0,02 % (t −0,2) → Rauschen.
  - Nachbarn: Schwelle 0,1 0,70 / 0,26 / 0,08; Schwelle 0,3 0,58 / −0,49 / 0,72; 15 Werte 0,38 / −0,26 / 0,24;
    halten bis IBS > 0,8 (max. 10 Tage) **1,04 / 0,09 / 0,71** (Kosten x2 0,99 / 0,02 / 0,67; Jahre 2018 −12, 2020 +43, 2024 −5 %;
    ~47 % der Tage investiert). Bester Nachbar, aber Prüfzeitraum ≈ 0 → besteht nicht. Entw lebt stark von 2020 (+43 %).
  - Diagnose (nicht zulässig, Kauf schon zum Schluss t): 0,74 / 0,60 / 0,97, Endwert +54 / +7 / +17 %, 10 von 11 Jahren im Plus.
    → Der IBS-Effekt ist da, steckt aber vor allem in der NACHT nach dem schwachen Schluss. Wer erst zur Eröffnung kaufen
    darf, verliert den größten Teil. Selbst mit Schlusskurs-Kauf wäre er unter SPY (Prüf 0,60 < 1,73; Entw 0,74 < 0,8).
  - Urteil: Durchgefallen (Prüf negativ, nur 6/11 Jahre im Plus, unter SPY). Ähnlich wie Idee 2 (RSI 2): kurzfristige Umkehr
    bei Index-ETFs gibt es, aber zu schwach und zu unzuverlässig für eine eigene Strategie nach Kosten.
    Für den Kanal: „Kauf nach rotem Tag – die Rendite kommt über Nacht, wenn der Bot noch schläft.“
  Merkposten für „Kombinationen“: kein Baustein (höchstens „halten bis Stärke“ als Beobachtung, nicht nachträglich zur Regel).
  Versuche: Haupt + x2 + B + 4 Nachbarn + 1 Diagnose + 1 Nachbar-x2 = 9 → Zähler 358. Code: forschung/ibs.py (Daten: tage.npz).
  Offen: Idee 21 (Fed-Tage) braucht weiter forschung/daten/fomc.csv. Ideen auf tage.npz werden knapp – Querschnitts-Ideen
  brauchen „Forschung: Daten laden“ (teil=scanner, ca. 75 Min.).
STATUS 2026-12-27: nichts Gutes gefunden (heute: IBS-Umkehr auf SPY, QQQ, IWM, DIA – Effekt steckt in der Nacht, nach Eröffnungs-Kauf zu schwach)

### 28.12. – Idee 21 (Fed-Tage) weiter zurückgestellt (fomc.csv fehlt); stattdessen Idee 24: Risikoparität über Anlageklassen (Regel VOR dem Rechnen festgelegt)
- Idee: Geld nicht nach Betrag, sondern nach RISIKO verteilen: ruhige Anlagen bekommen mehr, wilde weniger („Risikoparität“,
  bekannt durch „All-Weather“-Portfolios). Kein Vorhersage-Effekt, sondern Streuung – kann SPY nur nach Sharpe schlagen,
  wenn Anleihen/Gold/Rohstoffe Aktien-Einbrüche abfedern. Ehrlich vorweg: 2022 fielen Aktien UND Anleihen → Erwartung niedrig.
  Unterschied zu Idee 4/9 (Trendfolge, Doppel-Momentum): kein Signal, immer voll investiert, nur Gewichte.
- Werte (fest): SPY (Aktien), TLT (lange US-Anleihen), GLD (Gold), DBC (Rohstoffe).
- Hauptregel: am Schluss des letzten Handelstags jedes Monats Schwankung σ = Standardabweichung der Schluss→Schluss-Renditen der
  letzten 63 Handelstage; Gewicht = (1/σ) / Summe(1/σ), Summe 100 %, kein Hebel, kein Bargeld. Umschichtung zur Eröffnung des
  ersten Handelstags im neuen Monat; dazwischen treiben die Gewichte mit den Kursen.
- Kosten 1 bp je Seite auf den umgeschichteten Anteil, Test mit 2 bp. „Trades“ = Umschichtungen je Wert (Monate × 4).
- Vergleich: SPY halten; 60/40 SPY/TLT monatlich umgeschichtet; die 4 Werte gleich gewichtet monatlich. Hürde SUCHE.md Punkt 6.
- Teil B: Korrelation der Tagesrenditen SPY/TLT je Zeitraum (erklärt, wann die Streuung hilft).
- Nachbarn: Fenster 21 und 126 Tage; IEF statt TLT; ohne DBC (3 Werte).
- Gegenprobe (kein Kandidat möglich): geschätzte Ausschüttungen dazurechnen (Kurse unbereinigt!): SPY 1,6 %, TLT 2,8 %,
  IEF 2,3 %, GLD 0 %, DBC 1,5 % pro Jahr, auch beim SPY-Vergleich.
- Zeiträume: Entwicklung 2016–2022 (nach 63 Tagen Anlauf), Prüfung 2023–2024, Rest 2025–2026. Kein Nachjustieren.
- **Ergebnis Idee 24:** ✗ kein Kandidat. Vergleich (je ab April 2016): SPY halten Sharpe 0,58 / 1,73 / 0,70; 60/40 SPY/TLT
  0,47 / 1,04 / 0,49; die 4 Werte gleich gewichtet 0,62 / 0,82 / 1,11.
  - Hauptregel (inverse Schwankung 63 Tage, SPY/TLT/GLD/DBC): Sharpe **0,58 / 0,89 / 1,04**, Endwert +38 / +16 / +20 %,
    größter Einbruch −21 / −8 / −9 % (SPY −34 / −10 / −19 %), 128 Umschichtungen × 4 Werte. Jahre 2016 −1, 2017 +12, 2018 −4,
    2019 +16, 2020 +12, 2021 +13, 2022 −11, 2023 +7, 2024 +9, 2025 +16, 2026 +3 % (8 von 11 im Plus). Kosten x2: 0,57 / 0,89 / 1,04
    (Kosten spielen kaum eine Rolle). Ø Zielgewichte SPY 26 / TLT 27 / GLD 25 / DBC 21 % → fast gleich gewichtet.
  - Teil B: Korrelation SPY/TLT −0,25 / +0,10 / +0,12 → seit 2023 federn Anleihen Aktien-Verluste NICHT mehr ab (2022: beide fielen).
  - Nachbarn: Fenster 21 0,62 / 0,98 / 0,93; Fenster 126 0,52 / 0,92 / 1,09; IEF statt TLT 0,44 / 0,95 / 1,08; ohne DBC
    0,48 / 1,34 / 0,78 (Prüf lebt vom Gold-Boom 2024). Keiner erreicht 0,8 in der Entwicklung.
  - Gegenprobe mit geschätzten Ausschüttungen: Haupt 0,73 / 1,04 / 1,22 vs. SPY 0,67 / 1,85 / 0,79 → Urteil bleibt.
  - Urteil: Durchgefallen (Entw 0,58 < 0,8, Prüf 0,89 weit unter SPY 1,73). Risikoparität halbiert die Einbrüche, kostet aber
    Rendite und ist nicht besser als stumpf „alle 4 gleich gewichtet“ – die Gewichts-Regel bringt also nichts Eigenes.
    Nur im Rest 2025–26 vor SPY (wegen Gold), dieser Zeitraum ist aber schon benutzt und allein kein Beweis.
    Für den Kanal: „Alles-Wetter-Depot im Faktencheck – halber Absturz, halbe Rendite.“
  Merkposten für „Kombinationen“: kein Baustein (Streuung senkt Risiko, liefert aber keinen Vorsprung).
  Versuche: Haupt + x2 + B + 4 Nachbarn + 1 Gegenprobe = 8 → Zähler 366. Code: forschung/risikoparitaet.py (Daten: tage.npz).
  Offen: Idee 21 (Fed-Tage) braucht weiter forschung/daten/fomc.csv. Ideen auf tage.npz werden knapp – Querschnitts-Ideen
  brauchen „Forschung: Daten laden“ (teil=scanner, ca. 75 Min.).
STATUS 2026-12-28: nichts Gutes gefunden (heute: Risikoparität SPY/TLT/GLD/DBC – halbe Einbrüche, aber Sharpe unter SPY und nicht besser als gleich gewichtet)

### 29.12. – Idee 21 (Fed-Tage) weiter zurückgestellt (fomc.csv fehlt); stattdessen Idee 25: Monatsende-Effekt bei US-Staatsanleihen (Regel VOR dem Rechnen festgelegt)
- Idee: Am Monatsende verlängern die großen Anleihe-Indizes ihre Laufzeit (neue Anleihen kommen rein) → Indexfonds und
  Pensionskassen müssen lange Anleihen nachkaufen. Hartley/Schwarz („Predictable End-of-Month Treasury Returns“, 2019)
  finden steigende Kurse langer US-Staatsanleihen in den letzten Tagen des Monats. Unterschied zu Idee 3 (Monatswechsel
  bei AKTIEN, durchgefallen): andere Anlageklasse, anderer Grund (mechanische Index-Käufe statt Gehaltszahlungen).
  Ehrlich vorweg: bekannter Effekt, kann längst wegarbitriert sein; nur ~14 % der Tage investiert → gegen SPY schwer.
- Werte (fest): TLT und IEF, je halbes Geld (eigener Topf je Wert, sonst Bargeld ohne Zins).
- Hauptregel: Kauf zum Schluss des 4.-letzten Handelstags im Monat (Kalender vorher bekannt → Schlusskurs-Order zulässig,
  keine Zukunftsinfo), Verkauf zum Schluss des letzten Handelstags → 3 Tage investiert. Unvollständiger letzter Monat
  (Daten enden 07.12.2026) zählt nicht.
- Kosten ETFs 1 bp je Seite, Test mit 2 bp. Kurse unbereinigt; Ausschüttungs-Tag der Anleihe-ETFs ist meist der erste
  Handelstag im Monat → liegt NICHT im Haltefenster (kein künstlicher Kursabschlag).
- Vergleich: SPY halten; TLT/IEF je halb halten (Sharpe). Hürde SUCHE.md Punkt 6 (≥ 100 Trades, Sharpe ≥ 0,8 Entw + Prüf,
  ≥ 70 % Jahre im Plus, Kosten x2 im Plus, Nachbarn im Plus, besser als SPY).
- Teil B: Ø Tagesrendite (Schluss→Schluss) an den letzten 3 Handelstagen minus Ø an allen übrigen Tagen, t-Wert je Zeitraum
  und Wert (ohne Kosten).
- Nachbarn: nur der letzte Handelstag; die letzten 5 Tage; letzte 3 Tage + erster Tag im neuen Monat (dabei geschätzte
  Ausschüttung TLT 2,8 % / IEF 2,3 % / LQD 4 % / TIP 3 % pro Jahr ÷ 12 am ersten Handelstag dazurechnen); 4 Anleihe-ETFs
  TLT/IEF/LQD/TIP je 1/4.
- Diagnose (nur zum Vergleich): dieselbe Regel auf SPY.
- Zeiträume: Entwicklung 2016–2022, Prüfung 2023–2024, Rest 2025–2026. Kein Nachjustieren.
- **Ergebnis Idee 25:** ✗ kein Kandidat. Vergleich: SPY halten Sharpe 0,59 / 1,73 / 0,75; TLT/IEF je halb halten −0,14 / −0,28 / −0,20.
  - Hauptregel (letzte 3 Handelstage, TLT/IEF je halb): Sharpe **+1,03 / +0,74 / +0,13**, Endwert +28 / +5,6 / +0,7 %,
    größter Einbruch −4,8 / −2,3 / −5,5 %, Trades 168 / 48 / 46 (262). Jahre 2016 +4,7, 2017 +1,7, 2018 +4,8, 2019 +5,4, 2020 +3,2,
    2021 +2,1, 2022 +3,2, 2023 +1,7, 2024 +3,9, 2025 +3,5, 2026 −2,8 % (10 von 11 im Plus – auch 2022, als Anleihen −28 % fielen).
    Kosten x2: 0,96 / 0,67 / 0,05. Einzeln: TLT 0,90 / 0,68 / −0,19; IEF 1,24 / 0,82 / 0,83.
  - Teil B (Ø Schluss→Schluss letzte 3 Tage minus übrige Tage): TLT +0,16 %/Tag (t +2,8) / +0,15 (t +1,3) / −0,00 (t −0,0);
    IEF +0,10 (t +4,1) / +0,08 (t +1,5) / +0,06 (t +1,4); LQD +0,10 (t +3,4) / +0,08 (t +1,3) / −0,00; TIP +0,09 (t +3,5) /
    +0,06 (t +1,4) / +0,06 (t +2,0). → Der Effekt ist ECHT messbar (in der Entwicklung bei allen 4 deutlich, im Prüfzeitraum
    gleiches Vorzeichen, aber schwächer und nicht mehr sicher). Bei SPY nichts (t −0,0 / +0,5 / +0,1) → passt zur Erklärung
    „Index-Käufe bei Anleihen“.
  - Nachbarn: nur letzter Tag 0,45 / 0,66 / −0,43; letzte 5 Tage 0,80 / 0,59 / 1,33; letzte 3 + erster Tag (Ausschüttung
    geschätzt) 1,01 / 0,53 / −0,35; 4 Anleihe-ETFs 1,15 / 0,80 / 0,22 (Trades 524). Alle Nachbarn in Entw + Prüf im Plus.
  - Diagnose SPY gleiche Regel: 0,19 / 0,96 / 0,36 (kein Effekt, Prüf lebt von 2023).
  - Urteil: Durchgefallen nach Punkt 6 – Prüfzeitraum Sharpe 0,74 < 0,8 und weit unter SPY halten (1,73); Rest 2025–26 fast null.
    Kein Nachjustieren (IEF allein oder 5 Tage sähen besser aus – das wäre genau das Herauspicken, das die Regeln verbieten).
    ABER: erster Test seit Wochen mit einem echten, erklärbaren Effekt, der in 10 von 11 Jahren positiv war. Problem ist die
    Größe: nur ~3 % Gewinn pro Jahr bei ~14 % der Tage investiert – allein schlägt das SPY nie.
    Für den Kanal: „Die Anleihe-Uhr: Am Monatsende kaufen die Großen – und der Bot sitzt daneben. Echt, aber Taschengeld.“
  Merkposten für „Kombinationen“: **erster Baustein-Anwärter** (eigener Vorsprung t +2,8 bis +4,1 in der Entwicklung, im Prüf-
  zeitraum gleiches Vorzeichen, kaum mit Aktien verbunden). Kombi-Idee bleibt zurückgestellt, bis ein 2. Baustein da ist.
  Versuche: Haupt + x2 + 2 einzeln + B + 4 Nachbarn + 1 Diagnose = 10 → Zähler 376. Code: forschung/anleihen_monatsende.py (Daten: tage.npz).
  Offen: Idee 21 (Fed-Tage) braucht weiter forschung/daten/fomc.csv. Querschnitts-Ideen brauchen „Forschung: Daten laden“
  (teil=scanner, ca. 75 Min.).
STATUS 2026-12-29: nichts Gutes gefunden (heute: Monatsende-Effekt bei Anleihen TLT/IEF – Effekt echt messbar, aber Prüfzeitraum Sharpe 0,74 < 0,8 und weit unter SPY)

### 30.12. – Idee 21 (Fed-Tage) weiter zurückgestellt (fomc.csv fehlt); stattdessen Idee 26: Umschichtungs-Druck am Monatsende Aktien vs. Anleihen (Regel VOR dem Rechnen festgelegt)
- Idee: Pensionskassen und Mischfonds halten feste Quoten (z. B. 60/40). Sind Aktien im laufenden Monat deutlich besser
  gelaufen als Anleihen, müssen sie zum Monatsende Aktien verkaufen und Anleihen kaufen – und umgekehrt. Harvey/Mazzoleni/
  Melone („The Unintended Consequences of Rebalancing“, 2025) finden genau diesen Druck um das Monatsende. Mechanischer
  Geldfluss wie bei Idee 25 (Baustein-Anwärter 1) → möglicher 2. Baustein. Ehrlich vorweg: Studie ist neu (Effekt evtl.
  schon gehandelt), nur ~25 % der Tage investiert, Gegenposition mit Leerverkauf → gegen SPY nach Sharpe schwer.
  Die genaue Signal-Konstruktion der Studie habe ich nicht nachgelesen – unsere Regel ist eine einfache eigene Fassung.
- Werte (fest): SPY (Aktien) und TLT (lange Anleihen).
- Signal: am Schluss des 6.-letzten Handelstags im Monat R = Rendite SPY − Rendite TLT seit Schluss des letzten Handelstags
  im Vormonat (Monat bis heute).
- Hauptregel: R > 0 → für die letzten 5 Handelstage (Schluss 6.-letzter → Schluss letzter Tag) 50 % TLT kaufen + 50 % SPY
  leer; R < 0 → 50 % SPY kaufen + 50 % TLT leer. Schlusskurs-Order am Signaltag (Signal steht erst am Schluss → leichte
  Ungenauigkeit, als Nachbar auch Einstieg erst zur nächsten Eröffnung). Unvollständiger Dezember 2026 zählt nicht.
- Kosten ETFs 1 bp je Seite und Bein, Test mit 2 bp. Leerverkauf: 0,5 %/Jahr Leihgebühr auf das leere Bein.
  Kurse unbereinigt; SPY-Ausschüttung (3. Freitag) und TLT-Ausschüttung (Monatsanfang) liegen nicht im Fenster.
- Vergleich: SPY halten (Sharpe). Hürde SUCHE.md Punkt 6 (≥ 100 Trades, Sharpe ≥ 0,8 Entw + Prüf, ≥ 70 % Jahre im Plus,
  Kosten x2 im Plus, Nachbarn im Plus, besser als SPY).
- Teil B: Steigung (Regression) der Rendite SPY − TLT in den letzten 5 Tagen auf R, t-Wert je Zeitraum (Studie erwartet negativ).
- Nachbarn: letzte 3 Tage; letzte 5 + erste 2 Handelstage im neuen Monat; nur Monate mit |R| > Median von |R| (Entw); nur
  Quartalsende-Monate (3/6/9/12); Einstieg zur Eröffnung nach dem Signaltag; nur lang (die gekaufte Seite, ohne Leerverkauf).
- Diagnose: Korrelation der Tagesrenditen mit Idee 25 (Anleihen-Monatsende) – taugt es als 2. Baustein?
- Zeiträume: Entwicklung 2016–2022, Prüfung 2023–2024, Rest 2025–2026. Kein Nachjustieren.
- **Ergebnis Idee 26:** ✗ kein Kandidat. Vergleich: SPY halten Sharpe 0,59 / 1,73 / 0,75.
  - Hauptregel (letzte 5 Tage, Gegenposition 50 % SPY / 50 % TLT gegen den Monats-Gewinner): Sharpe **+0,64 / +0,94 / −0,18**,
    Endwert +28 / +8 / −1,5 %, größter Einbruch −8 / −6 / −6 %, Trades (Beine) 166 / 48 / 46 (260). Jahre 2016 +0,8, 2017 +5,1,
    2018 +8,1, 2019 −1,6, 2020 +4,5, 2021 +1,6, 2022 +7,7, 2023 +0,5, 2024 +7,3, 2025 +0,8, 2026 −2,2 % (9 von 11 im Plus).
    Kosten x2: 0,60 / 0,89 / −0,25.
  - Teil B (Steigung SPY−TLT letzte 5 Tage auf R): −0,15 (t −2,5, n 83) / −0,36 (t −4,5, n 24) / −0,10 (t −0,9, n 23);
    Richtung getroffen 60 / 67 / 48 % → Der Umschichtungs-Druck ist in Entw UND Prüfung deutlich messbar (Vorzeichen wie in
    der Studie), im Rest 2025–26 aber nicht mehr.
  - Nachbarn: letzte 3 Tage 0,59 / 1,23 / −0,59; letzte 5 + erste 2 im neuen Monat 0,28 / −0,65 / −0,75 (Druck endet mit dem
    Monat); nur |R| > Median (3,6 %) 0,52 / 1,72 / 0,67 (nur 82 / 22 / 16 Beine); nur Quartalsende 0,28 / 0,57 / −0,53;
    Einstieg zur Eröffnung 0,72 / 1,17 / −0,94; nur lang (gekaufte Seite 100 %) **0,99 / 1,33 / 1,01**, 11 von 11 Jahren im Plus.
  - Diagnosen: immer SPY+TLT je halb in den letzten 5 Tagen 0,76 / 0,96 / 1,52 → „nur lang“ lebt zu einem guten Teil davon, dass
    Monatsende-Tage allgemein gut sind (vgl. Idee 25), nicht nur vom Signal. Gegenteil (Monats-Gewinner kaufen) −0,04 / 0,08 /
    1,37 → das Signal trennt in Entw + Prüf klar, 2025–26 hat es sich UMGEDREHT. Korrelation mit Idee 25: +0,14 / +0,22 / −0,14.
    Kombi 50/50 Idee 25 + 26 (nur Info, keine Regel): 1,02 / 1,08 / −0,08, 10 von 11 Jahren im Plus.
  - Urteil: Durchgefallen nach Punkt 6 (Entw 0,64 < 0,8, Rest negativ, weit unter SPY). „Nur lang“ und „|R| > Median“ sehen
    besser aus, sind aber Nachbarn – nicht nachträglich zur Regel machen; „nur lang“ wäre im Prüfzeitraum auch unter SPY (1,33 < 1,73).
    Zweiter echter, erklärbarer Effekt in Folge (t −2,5 / −4,5), aber wie Idee 25 im Rest 2025–26 verschwunden.
    Für den Kanal: „Pensionskassen müssen am Monatsende umschichten – der Bot läuft dagegen. 2016–2024 klappte es, 2025 nicht mehr.“
  Merkposten für „Kombinationen“: **Baustein-Anwärter 2** (eigener Vorsprung in Entw + Prüf, kaum mit Idee 25 verbunden).
  Damit sind 2 Anwärter da → Kombi-Idee kann als neue Idee mit VORHER festgelegter Regel angegangen werden. Warnung: beide sind
  im Rest 2025–26 ≈ null; ein Kombi-Test auf schon benutzten Daten beweist wenig → nur mit Vorwärtstest ernst nehmen.
  Versuche: Haupt + x2 + B + 6 Nachbarn + 3 Diagnosen + 1 Kombi-Info = 13 → Zähler 389. Code: forschung/umschichtung.py (Daten: tage.npz).
  Offen: Idee 21 (Fed-Tage) braucht weiter forschung/daten/fomc.csv. Querschnitts-Ideen brauchen „Forschung: Daten laden“
  (teil=scanner, ca. 75 Min.).
STATUS 2026-12-30: nichts Gutes gefunden (heute: Umschichtungs-Druck am Monatsende SPY vs. TLT – Effekt in Entw + Prüfung messbar, 2025–26 weg, Sharpe unter SPY)

### 31.12. – Idee 21: Drift vor Fed-Entscheidungen („Pre-FOMC Drift“, Lucca/Moench 2015) (Regel VOR dem Rechnen festgelegt)
- Vorab „Kombinationen“ (Idee 9) geprüft und NICHT gerechnet: Die naheliegende Regel (je halbes Geld Idee 25 + 26) wurde am
  30.12. schon als Info gerechnet (Sharpe 1,02 / 1,08 / −0,08) → Ergebnis bekannt, ein „Test“ wäre keiner. Schon damit klar
  durchgefallen (Prüf 1,08 < SPY 1,73, Rest negativ). Idee 9 bleibt offen für später, falls neue Bausteine dazukommen.
- Termine: forschung/daten/fomc.csv, heute von den offiziellen Fed-Seiten übernommen (Abruf über Websuche/Abruf-Agent klappte):
  2021–2026 fomccalendars.htm, 2017/2018/2019/2020 fomchistoricalJJJJ.htm, 2016 Jahresbericht 2016 („Minutes of FOMC
  Meetings“). 87 geplante Sitzungen + 3 außerplanmäßige + 5 Notation Votes. Pressekonferenz 2016 unbekannt (Seite nennt sie nicht).
- Werte (fest): SPY, QQQ, IWM, DIA, je 1/4.
- Hauptregel: nur GEPLANTE Sitzungen; Kauf zum Schluss des Handelstags vor dem Entscheidungstag (Termin vorher bekannt →
  keine Zukunftsinfo), Verkauf zum Schluss des Entscheidungstags (Entscheidung 14:00 New York). Daten enden 07.12.2026 → 86 Termine.
- Kosten 1 bp je Seite, x2. Vergleich: SPY halten (Sharpe) + 4 Werte halten; Teil B: Ø Schluss→Schluss-Rendite an Fed-Tagen
  minus Ø an allen übrigen Tagen, t-Wert je Zeitraum (4er-Mittel). Zufalls-Vergleich: Ø Tagesrendite aller Tage (= Teil B).
- Nachbarn: 2 Tage (Kauf Schluss 2 Tage vorher); nur Eröffnung→Schluss am Entscheidungstag; nur Sitzungen mit Pressekonferenz
  (ab 2017); außerplanmäßige Sitzungen/Votes mit drin (Handelstag = Datum oder nächster).
- Zeiträume: Entwicklung 2016–2022, Prüfung 2023–2024, Rest 2025–2026. Kein Nachjustieren. Hürde SUCHE.md Punkt 6.
  Ehrlich vorweg: nur ~3 % der Tage investiert → nach Sharpe gegen SPY fast unmöglich; Literatur sagt, nach 2015 schwächer.
- **Ergebnis Idee 21:** ✗ kein Kandidat. Vergleich: SPY halten Sharpe 0,59 / 1,73 / 0,70; 4 Werte halten 0,59 / 1,48 / 0,68.
  - Hauptregel (Schluss Vortag → Schluss Fed-Tag, 86 geplante Termine, 4 Werte): Sharpe **+0,30 / −0,13 / −0,65**, Endwert +7,0 /
    −1,1 / −2,8 %, Trades 220 / 64 / 60 (344). Jahre 2016 −1,4, 2017 +0,8, 2018 −3,5, 2019 −0,1, 2020 +5,7, 2021 +1,5, 2022 +4,0,
    2023 +0,6, 2024 −1,7, 2025 +2,0, 2026 −4,7 % (6 von 11 im Plus). Kosten x2: 0,26 / −0,17 / −0,71.
  - Teil B (Ø Schluss→Schluss Fed-Tag minus übrige Tage, 4er-Mittel): +0,11 %/Tag (t +0,6, n 55) / −0,13 (t −0,4, n 16) /
    −0,23 (t −1,0, n 15); Fed-Tag im Plus nur 49 / 50 / 40 % → kein messbarer Effekt seit 2016.
  - Nachbarn: 2 Tage 0,46 / 0,36 / −1,13; nur Eröffnung→Schluss −0,25 / −0,45 / −1,06; nur mit Pressekonferenz (ab 2017)
    0,44 / −0,13 / −0,65; alle inkl. außerplanmäßig/Votes −0,00 / −0,13 / −0,11 (Teil B t −0,1 / −0,4 / −0,3).
  - Einschränkung: Lucca/Moench messen die 24 Std. BIS zur Verkündung (14:00). Mit Tageskerzen geht nur Schluss→Schluss, das
    enthält die Reaktion nach 14:00. Dass „Eröffnung→Schluss“ schlechter ist als die Hauptregel, deutet an, dass der Teil über Nacht
    besser läuft – das ist aber nur eine Beobachtung aus der Differenz, nicht nachgerechnet und nicht zur Regel gemacht.
  - Urteil: Durchgefallen (Sharpe weit unter 0,8, Prüf + Rest negativ, nur 6 von 11 Jahren im Plus). Passt zur Literatur: der
    Effekt war 1994–2011 stark und ist seitdem weitgehend verschwunden.
    Für den Kanal: „Fed-Tag: Früher stiegen die Kurse vor jeder Zinsentscheidung – der Bot hat 86 Fed-Tage nachgerechnet: vorbei.“
  Versuche: Haupt + x2 + B + 4 Nachbarn + B alle = 8 → Zähler 397. Code: forschung/fed_tage.py (Daten: tage.npz + daten/fomc.csv).
  Offen: Querschnitts-Ideen brauchen „Forschung: Daten laden“ (teil=scanner, ca. 75 Min.). Neue Idee 28 (Lead-Lag) aufgeschrieben.
STATUS 2026-12-31: nichts Gutes gefunden (heute: Drift vor Fed-Entscheidungen – 86 Fed-Tage 2016–2026, kein Effekt mehr, Sharpe 0,30 / −0,13 / −0,65)

### 01.01. – Idee 28: Vorlauf große → kleine Aktien („Lead-Lag“, Lo/MacKinlay 1990) (Regel VOR dem Rechnen festgelegt, wie am 31.12. in SUCHE.md)
- Werte fest: Signal SPY (groß) → gehandelt IWM (klein). Daten tage.npz, Zeiträume Entw 2016–2022 / Prüf 2023–2024 / Rest 2025–2026.
- Hauptregel: Tag t Schluss→Schluss: SPY > +1 % UND IWM < SPY → IWM kaufen Eröffnung t+1, verkaufen Schluss t+1.
  Spiegelbild: SPY < −1 % UND IWM > SPY → IWM leer Eröffnung t+1 bis Schluss t+1 (nur im Tag, darum keine Leihgebühr über Nacht).
- Kosten 1 bp je Seite (ETF), Test x2. Vergleich: SPY halten + IWM halten (Sharpe). Hürde SUCHE.md Punkt 6.
- Teil B: Steigung der IWM-Eröffnung→Schluss-Rendite (t+1) auf (SPY − IWM) am Tag t, t-Wert je Zeitraum (alle Tage).
- Nachbarn: Schwelle 0,5 % / 1,5 %; nur lang; QQQ → IWM; DIA → IWM. Diagnose (nicht handelbar): dasselbe Signal, aber
  IWM-Rendite über Nacht (Schluss t → Eröffnung t+1) – zeigt, ob der Effekt schon im Eröffnungs-Sprung steckt.
- **Ergebnis Idee 28:** ✗ kein Kandidat. Vergleich: SPY halten Sharpe 0,59 / 1,73 / 0,70; IWM halten 0,40 / 0,68 / 0,61.
  - Hauptregel (SPY > +1 % und IWM zurück → IWM lang; SPY < −1 % und IWM besser → IWM leer; Eröffnung→Schluss t+1):
    Sharpe **−0,29 / +0,28 / −1,53**, Endwert −15,6 / +2,4 / −17,1 %, größter Einbruch −25 / −7 / −20 %, Trades 172 / 45 / 45 (262).
    Jahre 2016 +1,8, 2017 +0,3, 2018 −0,8, 2019 −1,2, 2020 −7,8, 2021 −4,7, 2022 −4,0, 2023 +1,4, 2024 +1,0, 2025 −12,6,
    2026 −5,2 % (4 von 11 im Plus). Kosten x2: −0,35 / +0,18 / −1,60.
  - Teil B (Steigung IWM Eröffn→Schluss t+1 auf SPY−IWM am Tag t, alle Tage): −0,014 (t −0,4, n 1761) / −0,002 (t −0,0, n 502) /
    +0,032 (t +0,4, n 483) → kein Vorlauf messbar.
  - Nachbarn: Schwelle 0,5 % −0,87 / +0,60 / −1,06; Schwelle 1,5 % −0,01 / −0,60 / −1,43; nur lang −0,52 / −0,04 / −1,02;
    QQQ → IWM −0,83 / +0,21 / −0,67; DIA → IWM −0,22 / +1,44 / −2,01 (Prüf nur 22 Trades, Zufall).
  - Diagnose Nacht (Schluss t → Eröffnung t+1, nicht handelbar): −0,23 / −0,01 / −0,28, Steigung −0,04 (t −1,4 / −0,8 / −0,9)
    → auch im Eröffnungs-Sprung kein Nachziehen; eher bleibt IWM leicht weiter zurück.
  - Urteil: Durchgefallen, klar. Der Effekt von 1990 galt für einzelne, selten gehandelte Kleinwerte; der IWM-ETF selbst wird
    sekündlich gegen SPY arbitriert – da zieht nichts nach. Für den Kanal: „Große Aktien steigen – ziehen die Kleinen morgen
    nach? Der Bot hat 262 Fälle nachgerechnet: nein.“
  Versuche: Haupt + x2 + B + 5 Nachbarn + 2 Diagnosen = 10 → Zähler 407. Code: forschung/leadlag.py (Daten: tage.npz).
  Neue Idee 29 (Kredit-Signal HYG vs. IEF) aufgeschrieben. Querschnitts-Ideen brauchen weiter „Forschung: Daten laden“ (teil=scanner).
STATUS 2027-01-01: nichts Gutes gefunden (heute: Vorlauf große → kleine Aktien SPY → IWM – kein Nachziehen messbar, Sharpe −0,29 / +0,28 / −1,53)

### 02.01. – Idee 29: Kredit-Signal „Anleihen führen Aktien“ (HYG vs. IEF, vgl. Kwan 1996 / Gilchrist-Zakrajšek 2012) (Regel VOR dem Rechnen festgelegt, wie am 01.01. in SUCHE.md)
- Werte fest: HYG (Hochzins), IEF (Staatsanleihen 7–10 J.), SPY. Daten tage.npz (bis 07.12.2026), Zeiträume Entw 2016–2022 / Prüf 2023–2024 / Rest 2025–2026.
- Hauptregel: am letzten Handelstag jeder Kalenderwoche zum Schluss: 20-Tage-Rendite HYG > 20-Tage-Rendite IEF → in der
  Folgewoche SPY halten, sonst IEF. Wechsel zur Eröffnung des nächsten Handelstags (keine Zukunftsinfo).
- Kosten 1 bp je Seite (Wechsel = Verkauf + Kauf), Test x2. Trades = Anzahl Wechsel. Kurse ohne Ausschüttungen (wie bisher);
  Diagnose mit geschätzten Ausschüttungen (SPY 1,6 %, IEF 2,3 %, HYG 5,5 %, LQD 4 % p. a., täglich verteilt).
- Vergleich: SPY halten (Sharpe) und 60/40 SPY/IEF (täglich ausgeglichen). Hürde SUCHE.md Punkt 6.
- Teil B: Ø SPY-Wochenrendite (Eröffnung nach Signal → Eröffnung nach nächstem Signal) nach Signal „an“ minus „aus“, t-Wert je Zeitraum.
- Nachbarn: 10 / 40 Tage; Bargeld statt IEF; LQD statt HYG. Diagnose: eigene SPY-Trendregel (SPY 20 Tage > 0 → SPY, sonst IEF)
  und Übereinstimmung der beiden Signale (verkappte Trendfolge?).
- **Ergebnis Idee 29:** ✗ kein Kandidat. Vergleich: SPY halten Sharpe 0,59 / 1,73 / 0,70; 60/40 SPY/IEF 0,55 / 1,49 / 0,66.
  - Hauptregel (HYG 20 T > IEF 20 T → SPY, sonst IEF, Wechsel wöchentlich): Sharpe **0,29 / 0,42 / 1,00**, Endwert +21,2 / +8,9 /
    +23,0 %, größter Einbruch −27 / −12 / −10 %, Wechsel 84 / 27 / 19 (130). Anteil SPY 54 / 69 / 56 %. Jahre 2016 −5,1, 2017 +13,0,
    2018 −7,6, 2019 −2,1, 2020 +30,1, 2021 +20,5, 2022 −20,3, 2023 +7,4, 2024 +1,4, 2025 +8,0, 2026 +13,9 % (7 von 11 im Plus).
    Kosten x2: 0,27 / 0,40 / 0,98.
  - Teil B (Ø SPY-Woche nach Signal „an“ minus „aus“): −0,14 %/Woche (t −0,5) / −0,66 (t −1,7) / +0,40 (t +0,8) → das Signal
    sagt die nächste SPY-Woche NICHT voraus; in Entw + Prüfung eher verkehrt herum.
  - Nachbarn: 10 Tage 0,47 / 0,37 / 1,43; 40 Tage 0,34 / 1,08 / 0,64; Bargeld statt IEF 0,42 / 0,65 / 1,18; LQD statt HYG
    0,59 / 0,86 / 1,22 (10 von 11 Jahren im Plus, aber Entw nur = SPY, Prüf weit darunter).
  - Diagnosen: mit geschätzten Ausschüttungen 0,45 / 0,57 / 1,17 (SPY damit 0,67 / 1,85 / 0,79, 60/40 0,72 / 1,71 / 0,83) → Abstand
    bleibt. Eigene SPY-Trendregel (SPY 20 T > 0) 0,06 / 1,53 / 0,86, Teil B t −1,2 / −0,5 / +0,6. Übereinstimmung Kredit-Signal
    mit SPY-Trend 67 % der Wochen → zum großen Teil eine verkappte Trendfolge, und die bringt hier auch nichts.
  - Urteil: Durchgefallen (Entw 0,29 < 0,8, Prüf 0,42 weit unter SPY 1,73, nur 7 von 11 Jahren). Der Rest 2025–26 sieht gut aus
    (1,00 > SPY 0,70), ist aber ohne messbaren Vorhersage-Effekt (t +0,8) → Glück in zwei Jahren, nicht nachträglich feiern.
    Für den Kanal: „Profis sagen: Der Anleihemarkt warnt vor Crashs. Der Bot hat 130 Wechsel nachgerechnet – die Warnung kam zu spät.“
  Versuche: Haupt + x2 + B + 4 Nachbarn + 3 Diagnosen (Ausschüttung, SPY-Trend, B SPY-Trend) = 10 → Zähler 417. Code: forschung/kredit.py (Daten: tage.npz).
  Neue Idee 30 (Angst-Umkehr nach VIXY-Sprung) aufgeschrieben. Querschnitts-Ideen brauchen weiter „Forschung: Daten laden“ (teil=scanner).
STATUS 2027-01-02: nichts Gutes gefunden (heute: Kredit-Signal HYG vs. IEF → SPY/IEF – sagt die nächste Woche nicht voraus, Sharpe 0,29 / 0,42 / 1,00)
