# Tägliche Strategie-Suche (Auftrag Mika, 07.12.2026)

Mika: „Ich möchte der eine von 100 sein.“ Jeden Tag höchstens **60 Minuten** nach einer profitablen Taktik suchen,
so lange, bis eine gefunden ist – oder ehrlich feststeht, dass es nicht klappt. Mika nur melden, wenn etwas
**wirklich Interessantes** gefunden wurde. Sonst nur eine Zeile ins Protokoll (die tägliche Folge meldet sie).

## Ehrlichkeit zuerst (warum die Regeln so streng sind)
Wer jeden Tag weitersucht, findet irgendwann eine Strategie, die in der Vergangenheit gut aussah – rein zufällig.
Deshalb:
1. **Jeder Versuch wird gezählt** (Zähler unten). Je mehr Versuche, desto höher muss die Hürde sein.
2. **Ideen vor dem Rechnen aufschreiben** (Regel + Parameter) – nicht erst Parameter suchen, die gut aussehen.
3. **Daten getrennt:** entwickeln nur mit Daten bis **2022-12-31**; prüfen mit **2023–2024**; 2025–2026 sind
   der Rest-Endtest. ABER: 2024–2026 wurden am 25.11. schon einmal benutzt. Darum gilt am Ende IMMER:
4. **Vorwärtstest ist Pflicht.** Ein Kandidat gilt erst als „gefunden“, wenn er danach **mindestens 6 Wochen** auf
   NEUEN Daten (Probelauf ohne Orders, Kurse ab dem Tag des Fundes) im Plus bleibt. Vorher ist er nur „Kandidat“.
5. **Kosten immer drin** (siehe forschung/LOG.md: ETFs 1 bp, große Aktien 2 bp, wilde 3 bp, kleinere 1 Cent + 2 bp,
   Krypto 0,25 % je Seite) und Test mit **doppelten Kosten**. Leerverkauf über Nacht: +0,5 % pro Jahr Leihgebühr.
6. **Bestanden (Kandidat)** heißt: Entwicklung UND Prüfzeitraum im Plus, Sharpe ≥ 0,8 in beiden, mindestens 70 % der
   Jahre im Plus, mit doppelten Kosten noch im Plus, Nachbar-Einstellungen auch im Plus, mindestens 100 Trades.
   Zusätzlich muss er **besser als SPY kaufen und halten** sein (nach Risiko, also Sharpe) – sonst lohnt es nicht.
7. Nie Zahlen schönen, nie etwas als „gefunden“ melden, was nur Kandidat ist.

## Daten (alles schon vorhanden oder per Workflow holbar)
- `forschung/daten/tage.npz` – **Tageskerzen** ab 2016 für ~130 ETFs/Aktien + BTC/ETH (im Repo). Neu laden:
  Workflow „Forschung: Daten laden“ mit `teil=tage` (ca. 5 Min., schreibt die Datei ins Repo).
- **5-Min-Kerzen** (48 Werte, 2018–2026) und **Scanner-Daten** (alle US-Aktien): als Artefakt der Läufe
  45689545222 (kern) und 45691734348 (scanner), gültig bis ca. 25.12.2026 (danach abgelaufen → neu laden). Holen: Workflow „Forschung: Daten
  übertragen“ (`run_id`, `teil`) → legt einen Zweig `forschung-daten-<teil>` an → `git fetch --depth 1 origin
  forschung-daten-<teil>` und `git archive FETCH_HEAD | tar -x -C /home/claude/fl/daten` (große Dateien als
  `*.teil-*` → mit `cat` zusammensetzen) → danach IMMER Workflow „Forschung: temporäre Datenzweige löschen“.
  Abgelaufen? Neu laden mit „Forschung: Daten laden“ `teil=kern` (ca. 75 Min., Artefakt).
- Werkzeuge: `forschung/labor.py` (Raster, `auswerten()` mit Kosten, Zeiträume), `forschung/strategien.py`,
  `forschung/scanner_lab.py`, `backtest.py`/`strategie.py` (Bert 2.0). Alpaca ist aus der Arbeitsumgebung NICHT
  erreichbar – Daten nur über die Workflows. numpy/pandas/sklearn sind da, Installationen gehen nicht.
- Für Tageskerzen gilt: Signal am Schlusskurs → Ausführung am **nächsten** Eröffnungskurs (keine Zukunftsinfo).

## Schon getestet (nicht wiederholen, siehe forschung/LOG.md)
Rauschzonen-Momentum (Max), ORB (fest, QQQ-Regel, Stocks in Play), RSI(2) intraday, Gaps, Schlussstunde, Querschnitt
seit Eröffnung, Krypto-Rauschzone 24/7, ML (Gradient Boosting 30 Min.), Bert 1.0/2.0 und Varianten,
Pairs Trading, RSI(2)-Umkehr Tagesbasis, Monatswechsel/Feiertag, Trendfolge/Rotation (Tagesbasis), Über Nacht/Wochenende, Volatilitäts-Regime (Steuerung, VIXY-Ampel), Krypto-Trendfolge Tagesbasis, Hebel-ETFs mit 200-Tage-Linie, Risikoparität SPY/TLT/GLD/DBC, Doppel-Momentum (Antonacci), Wochen-Umkehr im Querschnitt (große Aktien), VIXY leer (Volatilitäts-Prämie), Drift nach Sprung über Nacht (PEAD-Ersatz, auch auf allen US-Aktien), Nähe zum 52-Wochen-Hoch (alle US-Aktien), Querschnitts-Momentum 12−1 (alle US-Aktien), Niedrige Schwankung / Low-Vol (alle US-Aktien), Kurzfristige Umkehr 1 Monat (alle US-Aktien), Umsatz-Schock (alle US-Aktien), Saisonalität im Querschnitt (alle US-Aktien, nur 1–7 Vorjahre), „Sell in May“ / Halloween-Effekt (ETFs), Verfallswoche / Opex-Woche (ETFs), IBS-Umkehr (Index-ETFs), Monatsende bei Anleihen (TLT/IEF/LQD/TIP), Umschichtungs-Druck Aktien/Anleihen am Monatsende, Drift vor Fed-Entscheidungen (Pre-FOMC), Vorlauf große → kleine Aktien (SPY → IWM), Kredit-Signal HYG vs. IEF.

## Ideen-Liste (abarbeiten, Ergebnis hier abhaken, neue Ideen ergänzen)
- [x] (08.12. ✗, Sharpe Entw +0,08 / Prüf −1,32) Pairs Trading (Abstand in Standardabweichungen, Rückkehr zur Mitte): KO/PEP, V/MA, XOM/CVX, HD/LOW, UPS/FDX,
      MCD/YUM, JPM/BAC, GS/MS, WMT/TGT; Tages- und 5-Min-Basis; Paare NUR vorher festgelegt, kein Durchsuchen
- [x] (08.12. ✗, Sharpe Entw +0,25 / Prüf +0,71 – zu schwach, nicht nachjustieren) Kurzfristige Umkehr auf Tagesbasis (RSI 2 / 3 Tage runter) auf SPY, QQQ, Sektor-ETFs, mit Trendfilter 200 Tage
- [x] (09.12. ✗, Sharpe Entw +0,45 / Prüf +0,06 – lebt von 2020) Monatswechsel-Effekt (letzte/erste Handelstage), Tage vor Feiertagen
      (Wochentag-Effekte → bei Idee „Über Nacht / Montag/Freitag“ mit testen)
- [x] (10.12. ✗, Trend 21 ETFs Sharpe 0,32/0,39, Sektoren 0,51/0,80, Länder −0,20/0,31 – SPY besser) Trendfolge auf Tagesbasis über viele ETFs (Zeitreihen-Momentum 1–12 Monate), Rotation Sektoren/Länder
- [x] (11.12. ✗, Über Nacht Sharpe 0,34/1,01, Kosten x2 −0,05; ohne Wochenende 0,56/1,10 = wie SPY) Über Nacht halten vs. tagsüber (Kombination mit Signalen), Montags-/Freitags-Effekt
- [x] (12.12. ✗, Schwankungs-Steuerung 0,64/1,70 = wie SPY; VIXY-Ampel 0,48/1,29; Umkehr-Filter 0,01/0,98) Volatilitäts-Regime (VIXY/Schwankung) als Filter für bekannte Effekte
- [x] (13.12. ✗, wöchentl. 50-Tage-Linie Sharpe −0,06/1,06; Nachbar 28-Tage 1,00/1,59 aber < 100 Trades, < SPY) Krypto auf Tagesbasis (Trendfolge mit wenigen Trades – die Gebühr zählt dann weniger)
- [x] (14.12. ✗, Sharpe 0,79/1,28/0,39 – nur 48 Trades, schlechter als SPY) Gehebelte ETFs mit Trendfilter (TQQQ/UPRO nur über 200-Tage-Linie) – Risiko ehrlich zeigen
- [ ] Kombinationen von Kandidaten (Portfolio aus unkorrelierten schwachen Effekten)
      (15.12. zurückgestellt: noch kein Kandidat, nur Risikobremsen – erst angehen, wenn ≥ 2 Bausteine mit eigenem Vorsprung da sind)
      (30.12.: jetzt 2 Anwärter – Idee 25 Anleihen-Monatsende + Idee 26 Umschichtungs-Druck. Regel VORHER festlegen, z. B. je halbes
       Geld, keine Gewichts-Suche. Achtung: beide 2025–26 ≈ null, Daten bis 2026 schon benutzt → zählt nur mit Vorwärtstest.)
      (31.12.: NICHT gerechnet – je halbes Geld 25 + 26 ist seit 30.12. bekannt (1,02 / 1,08 / −0,08), also kein echter Test und
       schon so unter SPY. Offen lassen, bis ein 3. Baustein dazukommt.)
- [x] (15.12. ✗, Sharpe 0,32/1,33/0,63 – jede Variante schlechter als SPY, nur 22 Wechsel) Doppel-Momentum nach Antonacci (SPY vs. EFA vs. IEF, monatlich, 12 Monate) – Unterschied zu Idee 4:
      Wechsel in Anleihen statt Bargeld, nur 1 Wert gleichzeitig
- [x] (16.12. ✗, Sharpe 0,68/1,79/0,69 < alle gleich gewichtet 0,88/1,90/0,86; lang/leer 0,15/0,26 = kein Effekt) (neu 14.12.) Wochen-Umkehr im Querschnitt der ~90 großen Aktien (Verlierer der Woche kaufen, 1 Woche halten) –
      Achtung: Aktienliste ist von 2026 → Überlebens-Verzerrung, Ergebnis wird zu gut; ehrlich erwähnen
- [x] (17.12. ✗, Sharpe 0,24/0,13/0,08 – immer leer 0,37/0,62/0,17, Tagesverlust bis −33 %, < SPY) (neu 14.12.) Volatilitäts-Prämie: VIXY leer verkaufen nur, wenn VIXY unter seiner 50-Tage-Linie (Contango);
      Leihgebühr vorsichtig mit 5 %/Jahr ansetzen, Absturz-Risiko (Feb. 2018, März 2020) ehrlich zeigen
- [x] (18.12. ✗, Sharpe 0,48/1,95/1,06 < gleich gewichtet 0,88/1,90/0,86; Prüfung lebt von MSTR/SMCI/COIN) (neu 16.12.) Drift nach großem Sprung über Nacht (Ersatz für Gewinn-Überraschung/PEAD): große Aktie öffnet
      > +5 % über Vortagesschluss bei mind. doppeltem Volumen → ab nächster Eröffnung 20 Tage halten. Vergleich
      wieder mit „alle 76 gleich gewichtet“ (Überlebens-Verzerrung!), nicht nur SPY
- [x] (20.12. ✗, auf Scanner-Daten: Sharpe 0,28 / 0,84 / 0,90 < SPY 0,64 / 1,71 / 0,67; oberstes Zehntel ohne Vorsprung, t +0,05) (neu 16.12.) Nähe zum 52-Wochen-Hoch (George/Hwang 2004) im Querschnitt der 76 Aktien, monatlich die 10
      nächsten am Hoch kaufen – gleiche Warnung zur Überlebens-Verzerrung. (19.12.: Idee 14 zeigt, wie stark die 76er-Liste
      täuscht → besser gleich auf den Scanner-Daten rechnen, solange das Artefakt lebt (bis 25.12.), sonst neu laden.)

- [x] (19.12. ✗, Sharpe +0,29 / −0,49 / −1,41, Überrendite je Sprung Ø −1,1 / −0,8 / −3,2 % → Effekt negativ; Idee 12 war
      Überlebens-Verzerrung) (neu 18.12.) Sprung-Drift-Hauptregel von Idee 12 **unverändert** auf den Scanner-Daten (alle US-Aktien, keine
      Rückschau-Liste → keine Überlebens-Verzerrung), nur liquide Werte (z. B. Kurs > 10 $, Dollar-Umsatz > 20 Mio.),
      Kosten „kleinere“ (1 Cent + 2 bp). Kein Nachjustieren. Scanner-Artefakt läuft ca. 25.12. ab → bald machen
      oder neu laden; vorher prüfen, ob die Scanner-Daten Tageskerzen mit Eröffnung + Umsatz enthalten.

- [x] (21.12. ✗, Sharpe 0,59 / 0,41 / 0,14 < SPY, Einbruch −65 %; Zehntel-Vorsprung +1 %/Monat aber t < 1,4) (neu 20.12.) Klassisches Querschnitts-Momentum 12−1 (Jegadeesh/Titman 1993) auf den Scanner-Daten: monatlich alle
      liquiden Werte (Filter wie Idee 14) nach Rendite der letzten 12 Monate OHNE den letzten Monat sortieren, die 10 besten
      kaufen, 1 Monat halten; Vergleich SPY + alle liquiden gleich gewichtet; Teil B Zehntel-Gruppen. Code-Gerüst:
      forschung/hoch52_scanner.py. Scanner-Artefakt läuft ca. 25.12. ab → vorher machen oder neu laden.

- [x] (22.12. ✗, Sharpe 0,52 / 0,48 / 0,71 < SPY 0,64 / 1,71 / 0,67; ruhig−wild t < 0,4) (neu 21.12.) Niedrige Schwankung (Low-Volatility-Anomalie, Ang u. a. 2006 / Frazzini-Pedersen) auf den Scanner-Daten:
      monatlich alle liquiden Werte (Filter wie Idee 14) nach Schwankung der Tagesrenditen der letzten 252 Tage sortieren,
      die 10 % ruhigsten gleich gewichtet kaufen, 1 Monat halten; Vergleich SPY + alle liquiden gleich gewichtet; Teil B
      Zehntel-Gruppen. Hier zählt Sharpe (ruhig, nicht unbedingt mehr Rendite). ETF-ähnliche getrennt zeigen (ruhige ETFs
      würden sonst dominieren). Code-Gerüst: forschung/momentum_scanner.py. Scanner-Artefakt läuft ca. 25.12. ab.

- [x] (23.12. ✗, Sharpe 0,23 / 0,20 / −0,00 < SPY; Verlierer−Gewinner t ≈ 0, Verlierer eher schlechter) (neu 22.12.) Kurzfristige Umkehr 1 Monat (Jegadeesh 1990 / Lehmann 1990) auf den Scanner-Daten: am Monatsende alle
      liquiden Werte (Filter wie Idee 14, ETF-ähnliche raus wie Idee 16) nach Rendite des letzten Monats (21 Tage)
      sortieren, das Zehntel mit dem größten Verlust gleich gewichtet kaufen, 1 Monat halten; Vergleich SPY + alle liquiden
      gleich gewichtet; Teil B Zehntel-Gruppen. Unterschied zu Idee 10: alle US-Aktien (keine Rückschau-Liste), Monat
      statt Woche. Code-Gerüst: forschung/ruhig_scanner.py. Scanner-Artefakt läuft ca. 25.12. ab → spätestens 24.12.
      (Danach ohne neues Laden nur noch Ideen auf tage.npz – Rückschau-Liste, Ergebnisse skeptisch sehen.)

- [x] (24.12. ✗, Sharpe 0,50 / 0,25 / −0,09 < SPY; Schock-Zehntel seit 2023 schlechter als der Schnitt) (neu 23.12.) Umsatz-Schock / „High-Volume Return Premium“ (Gervais/Kaniel/Mingelgrin 2001) auf den Scanner-Daten:
      am Monatsende alle liquiden Aktien (Filter wie Idee 14, ETF-ähnliche raus wie Idee 16, mind. 252 Tage Vorgeschichte)
      nach Umsatz-Schock sortieren = Ø Dollar-Umsatz der letzten 21 Tage / Ø der 231 Tage davor; das Zehntel mit dem
      größten Schock gleich gewichtet kaufen, 1 Monat halten. Teil B Zehntel-Gruppen. Nachbarn: 50 Werte; Umsatz 5 statt
      21 Tage; nur Werte mit Monatsrendite > 0 (Schock ohne Absturz). Code-Gerüst: forschung/umkehr_scanner.py.
      Scanner-Artefakt läuft ca. 25.12. ab → 24.12. ist der letzte Tag (Daten neu laden kostet ~75 Min. Workflow).

- [x] (24.12. ✗, Sharpe 0,31 / 0,68 / −0,03 < SPY; Teil B Vorzeichen springt; nur 1–7 Vorjahre → schwacher Test) (neu 24.12.,
      2. Idee am Tag, weil das Artefakt abläuft) Saisonalität im Querschnitt (Heston/Sadka 2008): Zehntel der Aktien mit der
      besten Ø Rendite im kommenden Kalendermonat in früheren Jahren kaufen, 1 Monat halten. Code: forschung/saison_scanner.py

- [x] (25.12. ✗, Sharpe 0,32 / 0,72 / 0,10 < ganzjährig halten 0,55 / 1,33 / 0,85; Winter−Sommer springt: +15 % 2023/24, −10 % 2025/26) (neu 24.12.) „Sell in May“ / Halloween-Effekt (Bouman/Jacobsen 2002) auf tage.npz: jedes Jahr Schluss am letzten
      Handelstag im Oktober kaufen, Schluss am letzten Handelstag im April verkaufen (Ausführung jeweils nächste Eröffnung);
      Sommer in IEF (Anleihen) bzw. Variante Bargeld. Werte VORHER festgelegt: SPY, QQQ, IWM, DIA und die Sektor-ETFs aus
      tage.npz (XL*), jeder einzeln + gleich gewichtet. Vergleich: derselbe Wert ganzjährig gehalten (Sharpe!). Teil B:
      Ø Rendite Nov–Apr minus Mai–Okt je Wert und Jahr, t-Wert. Nachbarn: Wechsel Ende September/Ende Mai; Sommer Bargeld.
      Achtung: wenige Wechsel pro Wert (2/Jahr) → Trades nur über viele Werte ≥ 100; Rückschau-Liste (tage.npz) ehrlich
      erwähnen. Gut für den Kanal („Börsenweisheit im Faktencheck“).
      (Scanner- und 5-Min-Artefakt sind ab 25.12. weg → Querschnitts-Ideen erst nach „Forschung: Daten laden“.)

- [x] (31.12. ✗, Sharpe 0,30 / −0,13 / −0,65 < SPY; Fed-Tag minus übrige t +0,6 / −0,4 / −1,0 → kein Effekt mehr) (neu 25.12.) Drift vor Fed-Entscheidungen („Pre-FOMC Drift“, Lucca/Moench 2015) auf tage.npz: SPY, QQQ, IWM, DIA
      (fest) nur am Tag der Fed-Zinsentscheidung halten: Kauf zum Schluss des Vortags, Verkauf zum Schluss des Entscheidungstags
      (Entscheidung 14:00 New York, also im Tag). Termine 2016–2026 (8 je Jahr, ~88) VORHER aus der offiziellen Liste der Fed
      (federalreserve.gov, „FOMC meeting calendars“, per Websuche/Abruf) übernehmen – nicht aus dem Gedächtnis. Kosten 1 bp je
      Seite, x2. Vergleich: an gleich vielen zufälligen Tagen halten (Ø Tagesrendite) und SPY halten (Sharpe – Achtung: nur
      ~3 % der Tage investiert, darum zusätzlich Ø Rendite je Fed-Tag vs. normale Tage mit t-Wert). Nachbarn: auch Vortag
      halten (2 Tage); nur Eröffnung→Schluss; nur Tage mit Pressekonferenz. Literatur sagt: nach 2015 schwächer → ehrlich testen.
      Trades 4 × ~88 ≈ 350. Gut für den Kanal („Fed-Tag“).
      (26.12. zurückgestellt: Abruf von federalreserve.gov in unbeaufsichtigten Läufen blockiert. Erst rechnen, wenn die
      Termine als forschung/daten/fomc.csv im Repo liegen – Spalten datum, geplant/außerplanmäßig, pressekonferenz.)
      (31.12.: fomc.csv angelegt, Abruf klappte. Code: forschung/fed_tage.py)

- [x] (26.12. ✗, Sharpe −0,15 / +0,21 / −0,76 < SPY; Verfallswoche eher schwächer, t −1,8 / −0,5 / −0,7) (neu 26.12.)
      Verfallswoche („Opex-Woche“, Stivers/Sun 2013): SPY, QQQ, IWM, DIA nur in der Woche des 3. Freitags halten
      (Eröffnung Mo → Schluss Verfallstag). Code: forschung/verfall.py

- [x] (27.12. ✗, Sharpe 0,46 / −0,53 / 0,47 < SPY; Diagnose Schluss-Kauf 0,74 / 0,60 / 0,97 → Effekt steckt in der Nacht) (neu 27.12.)
      IBS-Umkehr (Pagonidis 2013): IBS < 0,2 am Schluss → Eröffnung bis Schluss am Folgetag, SPY/QQQ/IWM/DIA. Code: forschung/ibs.py

- [x] (28.12. ✗, Sharpe 0,58 / 0,89 / 1,04 < SPY 0,58 / 1,73 / 0,70; nicht besser als gleich gewichtet) (neu 28.12.)
      Risikoparität (inverse Schwankung 63 Tage) über SPY/TLT/GLD/DBC, monatlich. Code: forschung/risikoparitaet.py

- [x] (29.12. ✗, Sharpe 1,03 / 0,74 / 0,13 < SPY 0,59 / 1,73 / 0,75; Effekt echt, t +2,8…+4,1 Entw, aber zu klein) (neu 29.12.)
      Monatsende-Effekt bei US-Staatsanleihen (Hartley/Schwarz 2019): TLT/IEF nur die letzten 3 Handelstage im Monat halten.
      Code: forschung/anleihen_monatsende.py. → **Baustein-Anwärter 1** für „Kombinationen“.

- [x] (30.12. ✗, Sharpe 0,64 / 0,94 / −0,18 < SPY; Effekt t −2,5 / −4,5 in Entw + Prüf, 2025–26 weg) (neu 30.12.)
      Umschichtungs-Druck am Monatsende (Harvey/Mazzoleni/Melone 2025): letzte 5 Tage gegen den Monats-Gewinner SPY vs. TLT.
      Code: forschung/umschichtung.py. → **Baustein-Anwärter 2** für „Kombinationen“.

- [x] (01.01. ✗, Sharpe −0,29 / +0,28 / −1,53 < SPY; Steigung t −0,4 / −0,0 / +0,4 → kein Nachziehen) (neu 31.12.) Vorlauf große → kleine Aktien („Lead-Lag“, Lo/MacKinlay 1990) auf tage.npz: Kleine Werte reagieren verzögert
      auf Nachrichten. Regel: Ist SPY am Tag t (Schluss→Schluss) um mehr als +1 % gestiegen und IWM um weniger als SPY, IWM ab
      Eröffnung t+1 bis Schluss t+1 kaufen; spiegelbildlich bei −1 % leer. Werte fest: SPY → IWM. Kosten 1 bp je Seite, x2,
      Leihgebühr. Teil B: Steigung der IWM-Eröffnung→Schluss-Rendite (t+1) auf (SPY − IWM) am Tag t, t-Wert je Zeitraum.
      Nachbarn: Schwelle 0,5 % / 1,5 %; nur lang; QQQ → IWM; DIA → IWM. Vorsicht: Effekt steckt evtl. nur in der Nacht
      (Eröffnungs-Sprung) → dann nicht handelbar. Ehrlich: bekannte Studie von 1990, dürfte heute schwach sein.
      Code: forschung/leadlag.py

- [x] (02.01. ✗, Sharpe 0,29 / 0,42 / 1,00 < SPY 0,59 / 1,73 / 0,70; Teil B t −0,5 / −1,7 / +0,8; 67 % gleich mit SPY-Trend) (neu 01.01.) Kredit-Signal („Anleihen führen Aktien“, vgl. Kwan 1996 / Gilchrist-Zakrajšek 2012) auf tage.npz: Ist am
      Wochenschluss (letzter Handelstag der Woche) die 20-Tage-Rendite von HYG (Hochzins-Anleihen) größer als die von IEF
      (Staatsanleihen), in der Folgewoche SPY halten, sonst IEF. Wechsel zur nächsten Eröffnung. Werte fest: HYG, IEF, SPY.
      Kosten 1 bp je Seite, x2. Vergleich: SPY halten (Sharpe!) und 60/40 SPY/IEF. Teil B: Ø SPY-Wochenrendite nach
      Signal „an“ minus „aus“, t-Wert je Zeitraum. Nachbarn: 10 / 40 Tage; Bargeld statt IEF; LQD statt HYG. Unterschied zu
      Idee 4 (Trendfolge): Signal kommt aus dem Kreditmarkt, nicht aus dem eigenen Kurs. Ehrlich: wenige Wechsel möglich →
      Trades prüfen (≥ 100 über alles); Gefahr, dass es nur eine verkappte Trendfolge ist (Korrelation mit SPY-Trend zeigen).
      Code: forschung/kredit.py

- [ ] (neu 02.01.) Angst-Umkehr nach VIXY-Sprung (Kauf bei Panik, vgl. Whaley 2000 „Angst-Barometer“): Ist am Schluss die
      5-Tage-Rendite von VIXY > +25 %, SPY, QQQ, IWM, DIA (fest, je 1/4) ab nächster Eröffnung 10 Handelstage halten
      (neues Signal während der Haltezeit verlängert nicht). Kosten 1 bp je Seite, x2. Vergleich: SPY halten (Sharpe) und
      Ø 10-Tage-Rendite ab zufälligen Tagen. Teil B: Ø 10-Tage-Rendite nach Signal minus Ø aller Tage, t-Wert je Zeitraum
      (Achtung: überlappende Fenster → nur nicht überlappende Signale zählen). Nachbarn: Schwelle 15 % / 40 %; 5 / 20 Tage
      halten; nur SPY. Unterschied zu Idee 6 (Volatilitäts-Regime, Filter/Steuerung) und Idee 11 (VIXY leer): hier
      Ereignis-Kauf gegen die Panik. Ehrlich: wenige Ereignisse (vielleicht 30–60) → Trades über 4 Werte zählen, t-Wert
      wichtiger als Sharpe; 2020 und 2022 können alles dominieren → Jahre einzeln zeigen.

## Ablauf pro Tag (max. 60 Min. – Uhrzeit am Anfang mit `date` merken, bei 50 Min. abschließen)
1. Repo holen, `forschung/SUCHE.md` und das Ende von `forschung/LOG.md` lesen.
2. Nächste offene Idee nehmen (oder eine bessere neue), Regel VORHER ins Protokoll schreiben, rechnen.
3. Ergebnis ins Protokoll (Abschnitt „Tägliche Suche“ in forschung/LOG.md), Versuchs-Zähler hochsetzen,
   Idee abhaken. Code nach `forschung/` committen und pushen (vorher git pull --rebase).
4. **Statuszeile** als letzte Zeile im Abschnitt „Tägliche Suche“, genau so:
   `STATUS JJJJ-MM-TT: nichts Gutes gefunden (heute: <Idee>)` oder `STATUS JJJJ-MM-TT: KANDIDAT <Name> – <1 Satz>`
5. Nur bei KANDIDAT (oder wenn ein Kandidat den 6-Wochen-Vorwärtstest besteht/verliert): Mika mit SendUserMessage
   kurz und ehrlich melden (was, wie oft, wie viel, welche Risiken, dass erst der Vorwärtstest zählt) und eine
   PushNotification schicken. Sonst Mika NICHT anschreiben.
6. Bot-Code (bert.py, max.py, kurt.py, Workflows der Bots) nie ändern. Neue Bots/Umstellungen nur mit Mikas OK.

## Versuchs-Zähler
Bis 25.11.2026: ca. 152 Varianten (siehe LOG.md). Stand 02.01.2027: **417**. Weiter zählen im Abschnitt „Tägliche Suche“.
