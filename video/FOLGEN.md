# Folgen-Log

| Folge | Datum (Daten von) | Inhalt | Stand am Ende | Cliffhanger |
|---|---|---|---|---|
| 1 | 17.11. | Intro: „Ich kann nicht programmieren" → 2 Bots, je 10.000. Kurt lässt Bayern–Köln aus (Quote 27, zu riskant). Bert startet 48 Min. vor Schluss, kauft nichts. | Bert 10.000 $ · Kurt 10.000 € | Folge 2: Berts erster Trading-Tag |
| 2 | 18.11. | Erklärung: Blau (Ø ~2 Std.) kreuzt Gelb (Ø ~5 Std.) = Kauf, 3 Notbremsen (−1,5 %, +3 %, Börsenschluss). Bert kauft 6 Tesla à 384,71 $. Fehler: Schluss verschlafen (GitHub weckte nur stündlich). **Update #1**: Verkaufsorder zum Börsenschluss. Kurt: 0 Tipps. | Bert 9.987,52 $ (−0,12 %) · Kurt 10.000 € | Verkauft Bert Tesla mit Gewinn? |
| 3 | 19.11. | 15:24 Konto +41,81 $, aber Bert schläft. 16:35 Verkauf 6 Tesla à 379,52 $ (gekauft 384,71 $) → −31,14 $ (−1,35 %). Danach kein Kaufsignal. Problem: wacht nur ~1×/Std. **Update #2**: Projekt öffentlich → alles live nachprüfbar, Bert prüft ab 20.11. alle 5 Min. Kurt: 6 Samstagsspiele geprüft, 0 Tipps (5× Value unter 3 %, Paderborn Quote 10,50 zu riskant). Neue Stimme C. | Bert 9.968,85 $ (−0,31 %) · Kurt 10.000 € | Bert zum ersten Mal den ganzen Tag wach – holt er die 31 $ zurück? |
| 4 | 20.11. | Neuer Look, neue Stimme N1, echte Charts. Crash-Tag: Nvidia −12 %, US-Markt (SPY) −3,2 %. Bert: blaue Linie den ganzen Tag unter gelb → 0 Trades, Konto −0,06 $ (schon vor Börsenstart). Ehrliche Fehler: erste Stunde verpasst (GitHub weckte erst 16:29), letzte halbe Stunde (21:32–22:00) nicht gespeichert (Speicher-Konflikt zweier Läufe). Kurt: 36 Spiele, 1 Tipp Man United bei Liverpool (Quote 4,70, faire Chance 23 %, +6,2 % Value, 100 €). Value per Münzwurf erklärt, **Update #3** gezeigt. | Bert 9.968,79 $ (−0,31 %) · Kurt 10.000 € (±0 %, 100 € offen) | Trifft Kurts erster Tipp (So 17:30)? |
| 5 | 21.11. (Wochenrückblick, Daten 16.–21.11.) | Erster Wochenrückblick (Sa). Hook −31 $. Berts einziger Trade: Mi 18:28 Kauf 6 Tesla à 384,71 $ → Börsenschluss verschlafen → Do 16:35 Verkauf à 379,52 $ = −31,14 $ (−1,35 %). Nachrechnung „Was, wenn Bert nie schläft?“ (`nachrechnung.py`, Mi–Fr, KEINE echten Trades, Kreuzungen über Nacht nicht gezählt): 4 Käufe (QQQ, TSLA, MSFT, SPY, alle Mi), alle im Minus, −37,51 $. Grund: SPY Mo–Fr −7,87 %, Bert verdient nur bei steigenden Kursen (Wochen-Chart SPY). Wochenanalyse: keine Regeländerung (Mikas Entscheidung), ab Mo Update #4. Kurt: 48 Spiele in 5 Ligen, 15× Value – jedes Mal beim Außenseiter (14× Quote über 6 = zu riskant), 1 Tipp Man United bei Liverpool (4,70). Neue Szenen `woche` + `nachrechnung`. 71,9 Sek. | Bert 9.968,79 $ (−0,31 %) · Kurt 10.000 € (±0 %, 100 € offen) | So 17:30 trifft Kurt? Mo: Bert endlich den ganzen Tag wach? Wer gewinnt Woche 2? |
| 6 | 23.11. | Hook +20,53 $ (Berts erster Gewinn) vs. Kurts erster Tipp −100 €. Bert 15:31 Kaufsignal Apple (frische Kreuzung, RSI 57), gekauft 6 à 348,13 $ + 1 à 346,30 $ (Order in 2 Teilen). Andere 7 Aktien: Blau lag schon vorbörslich über Gelb → keine frische Kreuzung. Blau den ganzen Tag über Gelb → gehalten, 21:34 Verkauf 7 à 350,80 $ (Börsenschluss-Regel) = +20,53 $ (+0,84 %). Ehrlicher Fehler: Schlusskurs-Sicherung (Update #1) von Alpaca abgelehnt („potential wash trade“, weil der Kauf noch nicht ganz ausgeführt war) – kein Schaden, Bert war wach. 16:40 kurz über 10.000 $ (10.001,42). **Update #4 geprüft**: 15:31 wach („wartet auf den Start“ im Log) ✓, nichts verloren ✓, aber 1 Lücke 17:45–18:03 (18 Min., GitHub-Start zu spät; nichts verpasst). Kurt: Liverpool – Man United 4:0 → Tipp verloren −100 €; Value nur im Schnitt (faire Chance war 23 %). Satz „andere 7 Aktien: Kreuzung schon vorbörslich“ wegen Länge gestrichen. 72,2 Sek. | Bert 9.989,32 $ (−0,11 %) · Kurt 9.900 € (−1,00 %) → Bert führt | Bert fehlen 10,68 $ bis zur Null – schafft er das morgen? |
| 7 | 24.11. | Hook −118,88 $ = Berts schlechtester Tag: 9 Trades (Kauf→Verkauf), 8 im Minus, nur Apple +0,95 $. Linien kurz für neue Zuschauer erklärt (Blau Ø ~2 Std., Gelb Ø ~5 Std.; Kreuzung hoch = Kauf, runter = Verkauf). Meta-Chart: Linien kreuzen ständig → 3× Kauf, 3× Verkauf (einmal nur 5 Min. dazwischen: 15:51 Kauf, 15:56 Verkauf), zusammen −43,66 $. Tesla: größter Verlust, Kauf 15:36 à 389,40 $, Notbremse −1,5 %, aber Bert prüft nur alle 5 Min. → Verkauf 16:11 bei −1,70 % = −39,74 $. Neue Szene `bilanz` (alle 9 Trades). Grund: Markt seitwärts (SPY +0,5 %) → viele Fehlsignale. Technik: keine Lücke, kein fehlgeschlagener Lauf, alle 7 Sicherungen gesetzt (2 Käufe waren vor der Sicherung schon wieder verkauft). Kurt: bis Freitag kein Spiel in seinen 5 Ligen → kein Tipp. 74,7 Sek. | Bert 9.870,37 $ (−1,30 %) · Kurt 9.900 € (−1,00 %) → Kurt führt | Nur Pech an einem ruhigen Tag – oder sind Berts Regeln das Problem? |
| 8 | 25.11. | Hook +35,98 $ – letzter Tag Bert 1.0, 4 Trades, alle im Plus. Markt startet tief im Minus (SPY Eröffnung 703 $), klettert ab ca. 18 Uhr (Schluss 716,74 $, Tag −0,3 % ggü. Vortag). Alle 8 Aktien: Blau zum Start unter Gelb, Kreuzungen nach oben erst 18:15–19:45. Meta-Chart: Kauf 18:20 4 à 597,35 $, Verkauf 21:30 à 602,81 $ = +21,84 $. Bilanz: Apple +4,44, S&P 500 +6,58 (Verkauf in 2 Teilen), Microsoft +3,12. 4 weitere Kaufsignale (QQQ, Tesla, Nvidia, Amazon) ausgelassen – max. 4 Aktien gleichzeitig. Konto ehrlich: 20:31 Uhr Tageshoch +88 $, bis Schluss nur +36 $ übrig. **Update #5 geprüft**: nach allen 4 Käufen SICHERUNG im Logbuch, kein FEHLER ✓. Cliffhanger aus Folge 7 beantwortet („die Regeln – an ruhigen Tagen handelt Bert hin und her“) → **Update #7** Teaser „Ab Freitag: Bert 2.0“ (5 Punkte, max. 1 Trade pro Aktie, Short einfach erklärt). Keine Backtest-Zahlen, kein Probelauf. Kurt: **Update #6** (CL/EL/ECL), 62 Spiele in 8 Wettbewerben, 1 Tipp Rayo Vallecano bei Betis (Quote 6,00, faire Chance 18 %, +9,1 %), Value am Beispiel erklärt (im Schnitt 109 € pro 100 €, nur im Schnitt), „wieder ein Außenseiter“. Erste Vertonung 102 Sek. → Text gekürzt, neu vertont. 76,2 Sek. (1 Sek. über Ziel). | Bert 9.905,90 $ (−0,94 %) · Kurt 9.900 € (−1,00 %, 100 € offen) → Bert knapp vorne | Morgen US-Börse zu, Freitag startet Bert 2.0 – schafft er den S&P 500? |
| 9 | 26.11. (US-Börse zu, Thanksgiving) | Erklärfolge, keine Bert-Trades. Hook „~150 Strategien getestet, Ergebnis unbequem“. Bert 2.0 am echten Apple-Chart vom 25.11. (30-Min-Kasten, lila Tagesdurchschnitt, Pfeile aus dem **Probelauf**): 16:20 Ausbruch nach unten → hätte geshortet (Short einfach erklärt), `checkliste` 5/5, Apple stieg wieder → Stop-Loss −9,69 $, „nur Probelauf, kein echter Trade“. Strategie-Suche (`forschung/LOG.md`/`ERGEBNIS.md`): Regeln vorher fest, 2024–2026 weggesperrt, fast alles durchgefallen (Kosten), auch die Ausbruch-Idee hinter Bert 2.0. Endtest: nur Rauschzone SPY+QQQ knapp im Plus (+1.616 $ in fast 3 Jahren), SPY halten +51 %, gleiche Regel auf Berts 8 Aktien −2.085 $. Teaser „Bert bekommt Konkurrenz“ (kein Termin). Kurt: 36 EL/ECL-Spiele am 26.11. (geprüft 25.11.), 15× Value – alle beim Außenseiter (Quoten 6,50–24,00) → kein Tipp; bester nicht riskanter Value Celta Vigo +1,7 % (unter 2 %). Rayo läuft Sa. Technik heute: alle 7 Börsen-Bert-Läufe + Kurt-Lauf grün. Erste Vertonung ~94 Sek. → 4 Sätze gestrichen (stehen im Bild), Clips aus clips.json entfernt statt neu vertont. 75,9 Sek. | Bert 9.905,69 $ (−0,94 %) · Kurt 9.900 € (−1,00 %, 100 € offen) → Bert knapp vorne | Freitag Bert 2.0 live – kann er echt, was er im Test nicht konnte? |
| 10 | 27.11. (kurzer Handelstag bis 19:00) | Erster echter Tag **Bert 2.0**. Hook −14,40 $. Markt stark (SPY 716,74 → 728,86 $, +1,7 % ggü. Mi). Meta-Chart: 17:40 Ausbruch über das 30-Min-Hoch (629,90), `checkliste` 5/5 (Volumen 2,0×, RSI 58) – die einzige 5/5 des Tages (15× 4/5, 73× 3/5). Vorher (16:20–17:35) war Meta zu weit über dem Kasten (> 0,5 ATR) bzw. RSI > 70 → „rennt nicht hinterher“. Kauf 4 Meta (Signal 630,15, ausgeführt 631,26 $), SCHUTZ Stop 627,75 / Ziel 634,96 (Risiko 10 $), 18:05 Stop-Loss à 627,66 = −14,40 $ (−0,57 %) – ehrlich: geplant 10 $, wegen teurerem Kauf 14,40 $. Ziel nie erreicht (Hoch danach 632,62), Meta schloss 630,00. Danach kein Trade. Technik: alle 7 Börsen-Bert-Läufe + Kurt grün, keine Lücke im Kontostand (15:31–18:56 alle 5 Min.). Kurt: 20 Sonntagsspiele, 5 Tipps à 100 € (Everton 4,75 / Newcastle 5,75 / Hull 4,25 / Man City 3,90 / Auxerre 4,00, Value +2,2 bis +4,4 %) – alle Außenseiter. Kein Probelauf im Video (lief noch nicht). 61,2 Sek. | Bert 9.891,29 $ (−1,09 %) · Kurt 9.900 € (−1,00 %, 600 € offen in 6 Tipps) → Kurt knapp vorne | Morgen Wochenrückblick – wer gewinnt Woche 2? |
| 11 | 28.11. (Wochenrückblick Woche 2, Daten 23.–28.11.; gebaut So 29.11. nachts nach Mikas OK) | Hook −76,77 $ = Berts Woche 2: 15 Trades, 6 im Plus. Tage: Mo +20,53 (1) / Di −118,88 (9 Trades) / Mi +35,98 (4) / Do Börse zu / Fr −14,40 (1, Bert 2.0). `woche` SPY Mo–Fr: Freitag zu Freitag +5,5 % (690,68 → 728,86 $), aber fast alles im Sprung übers Wochenende (Mo-Eröffnung 724,29 $) – Mo–Fr nur +0,63 %, Bert handelt nur tagsüber. **Update #8** gezeigt („Bert war diesmal wach“, 2 Lücken Mo/Mi je ca. 20 Min. → 85 statt 70 Min. pro Lauf). Kurt: 91 Spiele in 8 Wettbewerben (22.–28.11.), 31× Value – 31 von 31 beim Außenseiter, 6 Tipps à 100 € offen („Auflösung Montag“). `value`-Szene (Münzwurf) für Neue. **Update #9** gezeigt (46 von 46 seit Start → „wohl ein Fehler in Kurts Rechnung“, Aufschlag bei Außenseitern rausrechnen; Risiko „evtl. viel seltener Tipps“ nur im Bild). `tipps`: 5 Sonntagstipps, „noch nach der alten Rechnung“. Nachrechnung NICHT im Video (zu lang; Datei gepusht, Ergebnis siehe unten). Baukasten: an kurzen Börsentagen zählt die nachbörsliche Kerze (27.11. 19:15) nicht mehr als „Schluss“. Alle 12 Sätze Prüfwert ≥ 0,86. 72,1 Sek. | Bert 9.891,29 $ (−1,09 %) · Kurt 9.900 € (−1,00 %, 600 € offen in 6 Tipps) → Kurt knapp vorne | Trifft Kurt am Sonntag? Schafft Bert 2.0 den ersten Gewinn? Wer gewinnt Woche 3? |
| 12 | 30.11. | Hook +900 € (Kurt gesamt). Bert: **0 Trades**. SPY-Chart: seitwärts, ganze Tagesspanne < 1 % (728,95–735,73 $, Schluss 732,13 $). **Update #8 geprüft**: kein Lauf ausgefallen, keine Lücke (Kontostand 15:31–21:55 alle 5 Min.) ✓. `checkliste` SPY 19:15 (4/5, Volumen 1,2× statt 1,5×): 23× 4/5, nie 5/5 (fehlend: 12× Volumen, 8× Ausbruch/zu weit gelaufen, 3× Markt-Ampel bei Microsoft-Shorts). Kurt: Auflösung der 6 offenen Tipps – Rayo (+500), Newcastle (+475), Hull (+325) gewonnen; Everton, Man City, Auxerre verloren (je −100) → +1.000 € am Wochenende. Ehrlich eingeordnet: faire Chancen 18–26 %, normal 1–2 Treffer (Summe der fairen Chancen 1,34), 3 = Glück, alle 6 noch alte Rechnung. Erster Lauf neue Rechnung (Update #9): 10 Spiele (PL + La Liga, Mi 2.12.), 2 Tipps Leeds (bei Man City, 5,40, +2,2 %) und Brentford (gg. Arsenal, 4,40, +3,8 %) – wieder Außenseiter; 2× „alte Rechnung: Tipp“ (Hull–Nottingham, Liverpool–Sunderland Unentschieden). Baukasten: `tipps` kann jetzt 6 Zeilen (`"max": 6`), Hook ohne Hintergrund-Chart mit `"symbol": null`. Satz „Unterm Strich +1.000 €“ aus clips.json entfernt (steht im Bild), alle Prüfwerte ≥ 0,92. 74,2 Sek. | Bert 9.891,22 $ (−1,09 %) · Kurt 10.900 € (+9,00 %, 200 € offen in 2 Tipps) → Kurt klar vorne | Hat Kurt nur Glück gehabt? Wann findet Bert seinen nächsten Trade? |
| 13 | 01.12. | Hook +8,60 $ = **erster Gewinn Bert 2.0**. Meta-Chart (mit Linien Ziel 653,19 / Stop 646,06): 17:20 Ausbruch über das 30-Min-Hoch 647,29, `checkliste` 5/5 (Volumen 2,0×, RSI 62); 17:00 war Meta mit RSI 70 noch „zu heiß“. Kauf 4 Meta à 648,24 $ (Signal 648,43 – diesmal 0,19 $ günstiger), Ziel um 0,67 $ verpasst (Hoch 652,52), Stop nie erreicht, 21:45 Verkauf à 650,39 = +8,60 $ (+0,33 %). Markt SPY +0,96 % (732,13 → 739,16 $). Heute 198 Checklisten: 2× 5/5 (beide Meta), 45× 4/5 (24× Ausbruch fehlt, 21× Volumen). **Problem ehrlich gezeigt** (`text`): GitHub hat Bert nur 3× (plus 1× nach Schluss) gestartet statt alle 30 Min. → Start erst 16:13, Lücken 17:35–18:22 (47 Min.) und 19:45–20:23 (38 Min.), „Update #8 reicht nicht“. Kurt: 1 Spiel geprüft (Tottenham–Fulham, Do), kein Tipp; `tipps` zeigt Leeds + Brentford (Mi, erste Tipps neue Rechnung). Baukasten: „1 Spiel geprüft“ statt „1 Spiele“. Verkauf-Ausführung kam erst mit dem Lauf 22:34 → Hook/Konto von +8,56 (Konto 21:45) auf +8,60 korrigiert und 2 Sätze neu vertont. Prüfwerte ≥ 0,88. Kleiner Schönheitsfehler: Verkauf-Schild verdeckt die Beschriftung „Ziel“ (Linie sichtbar). 71,3 Sek. | Bert 9.899,82 $ (−1,00 %) · Kurt 10.900 € (+9,00 %, 200 € offen in 2 Tipps) → Kurt klar vorne | Trifft Kurt mit der neuen Rechnung? Wie bleibt Bert wach? |
| 14 | 02.12. | Hook „0 Lücken“ – Bert zum ersten Mal den ganzen Börsentag wach, aber **0 Trades**. **Update #10** (Staffellauf) gezeigt und geprüft: Kontostand 15:27–21:55 lückenlos alle 5 Min. (83 Einträge), 9 Börsen-Bert-Läufe, 0 fehlgeschlagen (3 „cancelled“ = normal), jeder Lauf „nächster Lauf angemeldet“, 22:00 „die Staffel endet hier“ ✓. SPY-Chart: seitwärts (736,77–741,24 $, Schluss 738,85 $ vs. Vortag 739,16 $; Chart-Kopf zeigt +0,12 % ggü. Eröffnung), bis ca. 18 Uhr meist unter, danach über dem Tagesdurchschnitt → Markt-Ampel „nur Käufe“ (Markierung 20:00). `checkliste` Meta 20:10 Short 4/5: Ausbruch unter 30-Min-Tief (642,11 < 642,43), Volumen 2,4×, Trend, RSI 37 – nur die Ampel fehlte; Meta danach bis 639,84, Schluss 646,37 $. Heute 183 Checklisten: 0× 5/5, 8× 4/5 (6× Volumen, 1× Ausbruch, 1× Ampel). Kurt: 4 Freitagsspiele (Bayern–Paderborn, Bologna–Rom, Toulouse–PSG, Alavés–Espanyol), bester Wert jeweils beim Favoriten, alle < 2 % (max. Bayern +1,5 %) → kein Tipp. Leeds + Brentford laufen heute Abend (Ergebnis erst in Kurts Lauf 3.12.). Keine `konto`-Szene (flach). | Bert 9.899,75 $ (−1,00 %) · Kurt 10.900 € (+9,00 %, 200 € offen in 2 Tipps) → Kurt klar vorne | Leeds + Brentford: trifft die neue Rechnung? Bert: wann kommt 5 von 5? |
| 15 | 03.12. | Hook −200 € = Kurts erste 2 Tipps mit der neuen Rechnung (Update #9) beide verloren: Man City – Leeds 2:0, Brentford – Arsenal 1:1 (`tipps`). Ehrlich eingeordnet: faire Chancen 19 % / 24 % → beide verlieren in ca. 6 von 10 Fällen (0,81 × 0,76 = 0,62). Kurt Samstagsspiele (`kurt`, 25 Spiele, 5 Ligen): 2 Tipps – Crystal Palace bei Aston Villa (5,30, +2,0 %, Außenseiter) und **erster Favoriten-Tipp überhaupt: Como in Monza (1,48, faire Chance 69 %, faire Quote 1,44, +2,5 %, „alte Rechnung: kein Tipp“)**. 3× „alte Rechnung: Tipp Unentschieden“ (Bournemouth–Hull, Man United–Coventry, Nottingham–Brighton). Bert: **0 Trades**, Staffel lückenlos 15:31–21:55 (82 Einträge). TSLA-Chart (Markierung 17:45 „zu weit“): 17:45-Kerze springt bis 430,41 mit Volumen 3,2× (Check 17:55), aber > 0,5 ATR über dem 30-Min-Hoch 425,88 → „rennt nicht hinterher“; Schluss 424,71 $ (wieder im Kasten). `checkliste` TSLA 17:05 (4/5, Ausbruch 426,56 > 425,88, Volumen 0,9×). Heute 165 Checklisten: 0× 5/5, 13× 4/5 (8× Tesla, 3× QQQ, 1× Amazon Trend; 9× Volumen, 3× Ausbruch/zu weit, 1× Trend). Markt: SPY 738,85 → 739,03 $ (±0 %), ganzen Tag „nur Käufe“. Keine `konto`-Szene (flach). Erste Vertonung ~93 Sek. → 6 Sätze gekürzt/gestrichen, neu vertont. Prüfwerte ≥ 0,86. 72,6 Sek. | Bert 9.899,75 $ (−1,00 %) · Kurt 10.700 € (+7,00 %, 200 € offen in 2 Tipps) → Kurt vorne | Freitag letzter Börsentag der Woche – schafft Bert noch einen Trade? Trifft Kurts erster Favorit (Sa)? |
| 16 | 04.12. | Hook +23,96 $ = **Berts erster Short und bester Trade überhaupt** (vorher Meta +21,84 am 25.11.). Markt fällt (SPY 739,03 → 728,16 $, −1,5 %; QQQ −2,6 %; MSFT −3,6 % ggü. Vortag), S&P 500 fast den ganzen Tag unter dem Tagesdurchschnitt (nur ca. 17:45–18:10 drüber) → Markt-Ampel „nur Shorts“. Short einfach erklärt. MSFT-Chart (Linien Ziel 449,01 links beschriftet / Stop 454,80): 16:55 Ausbruch unter das 30-Min-Tief 453,21, `checkliste` 5/5 (Volumen 1,7×, RSI 35), Short 6 à 452,99 $ (Signal 452,87), 19:07 **erstes Gewinnziel überhaupt** à 449,00 = +23,96 $ (+0,88 %). `bilanz`: dazu QQQ Short 19:35 4 à 656,00 (5/5, Volumen 2,0×) → 20:14 Stop-Loss 657,28 = −5,14 $. Tag +18,82 $ = bester Tag Bert 2.0. Heute 273 Checklisten: 3× 5/5 (2 Trades + QQQ 19:45 „heute schon gehandelt“), 72× 4/5 (62× Volumen fehlt). Kurt: 16 Sonntagsspiele, kein Tipp, knappster Real Madrid (bei Bilbao) +1,8 %; 2× „alte Rechnung: Tipp“ (Elversberg +2,1 %, Nice +2,9 %) – nicht im Video. Technik: lückenlos 15:31–21:55 (82 Einträge), kein fehlgeschlagener Lauf. Baukasten: SHORT-Schild in `bilanz` weiter rechts (überdeckte „Nasdaq 100“), `linien` mit `"links": true`. Erste Fassung 196 Wörter → auf 166 gekürzt vor der Vertonung. Alle 11 Sätze Prüfwert ≥ 0,87. 76,7 Sek. (1,7 Sek. über Ziel). | Bert 9.918,57 $ (−0,81 %) · Kurt 10.700 € (+7,00 %, 200 € offen in 2 Tipps) → Kurt vorne | Trifft Kurts erster Favorit Como (Sa)? Wie fällt Berts erste ganze Woche Bert 2.0 aus? |
| 17 | 05.12. (Wochenrückblick Woche 3, Daten Bert 30.11.–4.12., Kurt bis Lauf So 6.12.; gebaut So 6.12. nach Mikas „nichts ändern“) | Hook +27,42 $ = **Berts erste Woche im Plus** (Woche 1 −31 $, Woche 2 −76,77 $) vs. „Kurt: 4 Tipps, 4 verloren“. `text` Berts Woche: Mo/Mi/Do kein Trade, Di +8,60 $ (Meta), Fr +18,82 $ (2 Shorts); 161× 4 von 5, davon 108× fehlte nur das Volumen. `woche` SPY 30.11.–4.12. (Chart-Kopf −0,49 % Mo-Eröffnung 731,75 → Fr-Schluss 728,16 $; Fr zu Fr 728,86 → 728,16 = −0,1 %): 4 Tage fast seitwärts, Fr runter → erster Short-Gewinn. `text` Gegenprobe: Probelauf an 5 von 5 Tagen dieselben Trades (Einstiege gleich, Ausstiege 2–4 Min. / ein paar Cent anders), seit Mi keine Lücke (Staffellauf), 0 fehlgeschlagene Läufe. `tipps` Kurts Woche: Leeds 2:0 verloren, Brentford 1:1, Crystal Palace 3:3, Como (erster Favorit, 1,48) in Monza 0:2 → −400 €, alle 4 mit neuer Rechnung (Update #9). `value` für Neue + ehrlich: alle 4 verlieren passiert laut Kurts eigener Rechnung in ca. 15 % der Fälle (0,81 × 0,76 × 0,81 × 0,31 = 0,154). Nachrechnung (Bert-1.0-Regeln: 10 Trades, 5 im Plus, +2,55 $) **nicht im Video** (ergibt für Bert 2.0 wenig Sinn, Länge), Datei gepusht. Keine Update-Szene (kein Update). Alle 10 Sätze Prüfwert ≥ 0,87. 71,6 Sek. | Bert 9.918,57 $ (−0,81 %) · Kurt 10.500 € (+5,00 %, 0 offen) → Kurt vorne | Hat Kurt nur Pech gehabt (oder Rechenfehler)? Schafft Bert noch eine Woche im Plus? |
| 18 | 07.12. | Hook −10 % = Tesla (Fr-Schluss 410,61 → Mo-Schluss 368,07 $, −10,4 %; Eröffnung schon 370,97). Bert: **0 Trades**. TSLA-Chart (Linie „Freitag 410,61“): Absturz vor Börsenstart, danach den ganzen Tag im 30-Min-Kasten (357,72–371,16, beide Extreme in der ersten Kerze) → kein Ausbruch. (NVDA ebenfalls −5,7 %, nicht im Video.) Markt SPY 728,16 → 721,09 $ (−1,0 %), ab ca. 16:45 unter dem Tagesdurchschnitt → nur Shorts. `checkliste` SPY 17:00 knapp (4/5, Volumen 1,2×). 228 Checklisten: 0× 5/5, 21× 4/5 (19× Volumen, 2× Ausbruch). **Update #12** gezeigt (Bert 1,2× statt 1,5× Volumen, „im langen Test mehr Trades, etwas mehr Minus“ ohne Zahlen; Kurt +3 Ligen + Über/Unter 2,5 Tore). SPY-Chart mit **Probelauf**-Pfeilen (schon mit Update-#12-Regel): Short 17:00 4 à 721,36 → 21:45 720,38 = +3,89 $, klar als Probelauf. Kurt: 9 CL-Spiele (Mi 9.12.), kein Tipp, knappster Real Madrid bei Arsenal +1,4 % (2× „alte Rechnung: Tipp Unentschieden“, nicht im Video). Teaser Momentum-Max „ab morgen“. Technik: lückenlos, 0 fehlgeschlagene Läufe. Text 3× gekürzt; 2 Sätze nach Vertonung aus clips.json entfernt (Markt-Ampel, Kurts Ligen – stehen im Bild). Prüfwerte ≥ 0,93. 73,6 Sek. | Bert 9.918,44 $ (−0,82 %) · Kurt 10.500 € (+5,00 %, 0 offen) → Kurt vorne | Ab morgen Momentum-Max: Vorsicht gegen Vollgas – wer liegt vorne? |
| 19 | 08.12. | **Erster Tag Momentum-Max** (Update #11, lief). Hook „7 : 1“ (Max 7 Einstiege, Bert 1) + „Max: 2 Fehler“. Max-MSFT-Chart (`"bot": "max"`, Rauschzone + Tagesdurchschnitt) einfach erklärt. Max: MSFT 5× (16:00, 16:30, 17:00, 17:30, 18:00), AMZN 2× (18:00, 19:30); `bilanz` 6 abgeschlossene Trades, 1× Plus, −18,41 $. **2 Fehler ehrlich gezeigt** (`text`): (1) 16:30 und 17:30 Verkauf + sofortiger Neukauf MSFT (Regel: unter Tagesdurchschnitt raus, über Rauschzone wieder rein), 5 Min. später „Position vom Vortag übrig“ verkauft – Ursache: `bert.book_fill` löscht `opened[MSFT]`, wenn der Verkauf erst beim nächsten Check gebucht wird → der neue Kauf gilt als Vortag. Grob ~4 $ Schaden (17:30-Kauf 467,89 wäre bis Schluss gelaufen). (2) Schlusskurs-Order (MOC) erst 21:50:40 (= 15:50:40 New York, Check-Takt :x0:40 und MOC_MIN 14 → erst bei 9 Min. Rest) – vermutlich nach Alpacas Annahmeschluss 15:50 → **nicht ausgeführt**, 3 MSFT à 470,24 liegen über Nacht; Not-Aus greift nicht, weil `moc` schon gesetzt. Max-Konto 22:28 9.988,07 $ (nachbörslicher Kurs). Bert: 1 Trade MSFT 20:35 (5/5, Volumen 1,4× → **erst durch Update #12 möglich**), Kauf 6 à 475,43, SCHUTZ Stop 474,29 / Ziel 477,14, 20:48 Gewinnziel 477,17 = +10,44 $ (+0,37 %). Kurt **nicht im Video** (nur `stand`; Länge): 36 EL/ECL-Spiele (Do 10.12.), kein Tipp, knappster Benfica +1,96 % (`kurt`-Tabelle zeigt gerundet +2,0 %), 4× „alte Rechnung: Tipp“. Technik: 0 fehlgeschlagene Läufe, Bert + Max lückenlos 15:31–21:55. Erste Vertonung ~87 Sek. → Kurt-Szene und Satz „Volumen 1,4×, mit alter Regel kein Trade“ gestrichen, Bilanz-Satz ohne Zahl (Whisper hörte „minus 10,41“ statt 18,41) neu vertont. Prüfwerte ≥ 0,93. 72,9 Sek. | Bert 9.928,88 $ (−0,71 %) · Max 9.988,07 $ (−0,12 %, 3 MSFT offen) · Kurt 10.500 € (+5,00 %, 0 offen) → Kurt vorne | Morgen früh muss Max die 3 Microsoft loswerden – mit Gewinn oder Verlust? |
| 20 | 09.12. | Hook „12 : 0“ (Max 12 Einstiege, Bert 0) + „wieder Aktien über Nacht“. `update` #13 geprüft: 15:32 MSFT-Rest vom 8.12. verkauft à 469,13 (gekauft 470,24) = −3,33 $ ✓, kein „Vortag“-Fehlverkauf mehr ✓, SCHLUSS-Orders pünktlich 21:40 ✓. Max-NVDA-Chart: 3× Ausbruch über die Rauschzone (16:00, 17:00, 18:30), 3× „zurück in der Rauschzone“ = 3 kleine Verluste (−1,62/−2,71/−1,39), „Fehlausbruch“. `bilanz` Max: 9 abgeschlossen (inkl. MSFT-Rest), 1× Plus (TSLA Short 21:30–21:59 +0,53), −23,27 $. **Neuer Fehler ehrlich gezeigt** (`text`): 5 Schluss-Orders 21:40, nur TSLA geschlossen (21:59), AAPL 6 / AMZN 4 / META 1 / MSFT 3 Short über Nacht (Alpaca 22:43 noch 4 Positionen), „Grund noch unklar“. Max-Konto: 21:30 9.980,39 → 22:00 9.924,93 (−55 $ in 30 Min., Markt drehte hoch: SPY 716 → 724,61) – Konto-Szene wegen Länge gestrichen. Markt: SPY ±0 % (724,57 → 724,61, Tief 714,57), MSFT −4,0 %, TSLA −4,3 %, NVDA +2,4 %. Bert: **0 Trades**, `checkliste` QQQ 20:20 Short 4/5 (nur RSI 25 = zu weit gefallen; QQQ danach bis 653,61). 247 Checklisten: 0× 5/5, 41× 4/5 (23× Ausbruch/zu weit, 17× Volumen, 1× RSI). Kurt: 7 Freitagsspiele (BL, 2. BL, La Liga, Serie A, Ligue 1, Primeira Liga, inkl. Tore-Markt), kein Tipp – nur im `stand`. Technik: 0 fehlgeschlagene Läufe, Bert + Max lückenlos. Erste Vertonung ~87 Sek. → 3 Sätze + Konto-Szene aus clips.json entfernt. Prüfwerte ≥ 0,89. 68,2 Sek. | Bert 9.928,81 $ (−0,71 %) · Max 9.939,53 $ (−0,60 %, nachbörslich, 4 Shorts offen) · Kurt 10.500 € (+5,00 %, 0 offen) → Kurt vorne | Morgen früh muss Max 4 Shorts loswerden – und warum klappte die Schluss-Order nicht? |
| 21 | 10.12. | Hook +23,33 $ = Bert QQQ-Short in 17 Min. (zweitbester Trade nach MSFT +23,96 am 4.12.); Markt SPY 724,61 → 703,47 $ (−2,9 % ggü. Vortag; Chart-Kopf −2,03 % ggü. Eröffnung), QQQ Schluss 632,21. Bert-QQQ-Chart (Linien Stop 648,81 / Ziel 640,57 links): 16:45 Ausbruch unter das 30-Min-Tief 646,60, `checkliste` 5/5 (Volumen 1,5×, RSI 44), Short 4 à 646,39 (Signal 646,06), 17:02 Gewinnziel 640,55 = +23,33 $ (+0,90 %). 402 Checklisten: 2× 5/5 (Trade + QQQ 16:50 „heute schon gehandelt“), 108× 4/5 (99× Ausbruch fehlt, davon 89× „zu weit gelaufen“; 7× Volumen, 2× Trend) → „Bert rennt nicht hinterher“. Max-SPY-Chart (`"bot": "max"`): 16:30 unten aus der Rauschzone (714,58 < 715,64), Short. `text` Max: morgens META + TSLA gekauft (16:00) → 16:30 zurück in der Zone = −18,27 $; 15:31–15:33 4 Shorts vom Vortag eingedeckt (AAPL in 3 Teilen, MSFT in 2) = −12,61 $ (Cliffhanger Folge 20 beantwortet); 21:40 6 SCHLUSS-Orders (AAPL, AMZN, MSFT, NVDA, QQQ, SPY – alle Shorts), **keine ausgeführt** → 6 Shorts über Nacht (im Plus, „nur auf dem Papier“). Max weitere Einstiege: NVDA 2 + SPY 2 Short 16:30, QQQ Short 17:00 → 17:30 −0,77, AMZN 17:30, QQQ + AAPL 18:00, MSFT 19:00. Kurt nur im `stand`: 31 Samstagsspiele (8 Wettbewerbe, inkl. Tore), kein Tipp, knappster PSG +1,9 %. Stand-Satz ohne Max-Prozentzahl (Max-Konto kann sich nachbörslich noch ändern). Alle 8 Sätze Prüfwert ≥ 0,97. 71,3 Sek. | Bert 9.952,14 $ (−0,48 %) · Max 9.993,74 $ (−0,06 %, 22:00, 6 Shorts offen) · Kurt 10.500 € (+5,00 %, 0 offen) → Kurt vorne | Max' 6 Shorts liegen im Plus – hält das bis morgen früh? |
| 22 | 11.12. | Hook „8 : 0“ (Max 8 Einstiege, Bert 0) + „Max' bester: Meta +10,20 $“ + „nichts über Nacht“. `text` Cliffhanger Folge 21 beantwortet: 6 Vortags-Shorts 15:31–15:34 eingedeckt (9 Teil-Orders), gegenüber Einstieg +51,63 $, aber genau in den ersten Minuten stiegen die Kurse (SPY eingedeckt 706,10/705,47 vs. Vortag-Schluss 703,47) → Max-Konto 10.12. 22:00 9.993,74 → 11.12. 15:35 9.977,70 = −16,04 $. Max-META-Chart (`"bot": "max"`): 16:30 Ausbruch über die Rauschzone (675,13 > 673,38), Kauf 1 à 676,85, SCHLUSS-Order 21:40 **ausgeführt** 21:59 à 687,05 = +10,20 $ (+1,51 %); Max 22:00 0 Positionen ✓. Weitere 7 Trades: 6 im Minus, QQQ +0,57 → neue Trades heute zusammen +1,86 $ (ohne Vortags-Shorts). Max-Konto heute −14,18 $ (ggü. 22:00 gestern). `checkliste` Bert META 16:35 (`knapp`, 4/5: Ausbruch 677,92 > 677,27, Volumen 1,4×, nur RSI 76 zu heiß) – Duell „Vorsicht gegen Vollgas“ an derselben Aktie. Bert: **0 Trades**, 257 Checklisten, 0× 5/5, 59× 4/5 (46× Ausbruch fehlt, meist „zu weit gelaufen“; 5× Volumen, 4× Trend, 3× Ampel, 1× RSI). Markt: SPY 703,47 → 705,35 $ (+0,3 %), Tief 701,87 / Hoch 711,37; META +3,0 % ggü. Eröffnung. `text` Kurt: **erster Notfall-Tipp** – 46 Sonntagsspiele geprüft (8 Ligen), ganzes Wochenende kein Value ab 2 % → Paris SG – Paris FC (Ligue 1, Sa 17:15), Tipp Paris SG, Quote 1,48, faire Chance 69 %, Value +1,9 %, 50 €. Baukasten: Trade-Schild in der letzten Kerze jetzt voll sichtbar (war halb durchsichtig), Verkauf-Schild am oberen Rand links neben den Pfeil (überdeckte „Quelle“). Alle 9 Sätze Prüfwert ≥ 0,91 (erste Vertonung passte). 71,1 Sek. | Bert 9.952,07 $ (−0,48 %) · Max 9.979,56 $ (−0,20 %, 0 offen) · Kurt 10.500 € (+5,00 %, 50 € offen: Notfall-Tipp) → Kurt vorne | Trifft Kurts Notfall-Tipp (Sa 17:15)? Wer gewinnt die Woche? (Rückblick Sa) |

## Updates (Übersicht)
- **Update #1** (18.11.): Bert stellt nach jedem Kauf eine Verkaufsorder zum Börsenschluss.
- **Update #2** (19.11.): Repository öffentlich, Bert prüft alle 5 Minuten.
- **Update #3** (20.11., Kurt): 5 Ligen statt nur Bundesliga, Value-Grenze 2 % statt 3 %, Notfall-Tipp (50 €),
  wenn er bis Freitag fürs Wochenende nichts findet. Mit Mika abgesprochen – in der Wochenanalyse am 21.11.
  nicht erneut vorschlagen, erst nach einer Woche Daten bewerten.
- **Neues Video-Format** (ab Folge 4, mit Mika abgesprochen): echte Charts, Untertitel, Terminal-Look,
  Transparenz-Zeile, neue Stimme N1 (Chatterbox mit echter deutscher Stimme von Thorsten Müller als Vorlage, CC0 – von Mika am 20.11. ausgewählt; X1 klang zu englisch). Kein Alpaca-Screenshot.
- **Update #4** (20.11. abends, Bert, mit Mikas OK): Grund = die zwei Fehler aus Folge 4.
  (1) Startet ein Lauf vor Börsenbeginn, wartet Bert auf den Start statt Pause zu machen.
  (2) Jeder Lauf bleibt bis zu 70 statt 58 Minuten wach → die nur ungefähr stündlichen GitHub-Starts reihen sich lückenlos aneinander.
  (3) Sicheres Speichern: immer vom neuesten Stand starten, 5 Versuche, Logbücher werden zusammengeführt statt abzubrechen.
  Getestet: nachgestellter Konflikt vom 20.11. löst sich jetzt, Testlauf auf GitHub grün. Erster echter Einsatz: Mo 23.11.

- **Update #5** (24.11. abends, Bert, mit Mikas OK): Grund = abgelehnte Schlusskurs-Sicherung in Folge 6 (23.11.).
  (1) Ist Berts Kauf noch nicht ganz ausgeführt, wartet er mit der Sicherung bis zum nächsten Check (sonst lehnt Alpaca sie als „Wash Trade“ ab).
  (2) Klappt die Sicherung trotzdem nicht, versucht er es bei jedem Check erneut (vorher: den ganzen Tag keine Sicherung mehr). „FEHLER“ steht dann nur einmal pro Tag im Logbuch.
  Getestet: 23.11. mit nachgestelltem Alpaca durchgespielt (Kauf in zwei Teilen → Sicherung erst beim nächsten Check; 2× abgelehnt → 3. Versuch klappt). Erster echter Einsatz: Mi 25.11.
- **Update #6** (25.11. abends, Kurt, Mikas Wunsch „Content unter der Woche"): Champions League, Europa League und
  Conference League dazu (8 Wettbewerbe). Erster Lauf 25.11. ~20 Uhr: 43 Europapokal-Spiele geprüft (7× CL heute 21:00,
  18× EL + 18× ECL am Do 26.11.), **kein Tipp** (bester Value +1,7 %). Neuer Tipp am Wochenende: Rayo Vallecano bei
  Real Betis (La Liga), Quote 6,00, Value +9,1 % – wieder ein Außenseiter. API-Abfragen: 458 von 500 übrig.
- **Backtest 25.11.** (`backtest.py`, Ergebnisse in `data/backtest/<Zeitraum>/`): 12 Monate echte 5-Min-Kerzen,
  Einstellungen vorher festgelegt. **Alle Varianten im Minus** (Bert 1.0 −378,78 $; Bert 2.0 Kauf+Short 8 Aktien −83,51 $;
  S&P 500 halten ca. +8 %). **Auf Mikas Wunsch zeigen wir den Backtest NICHT im Video.** Niemals erfundene oder
  „geschönte" Zahlen zeigen (auch nicht „realistische") – nur echte Daten oder gar nichts. Mika hatte danach gefragt,
  Claude hat abgelehnt (Glaubwürdigkeit, öffentliches Repo, Zuschauer würden es mit echtem Geld nachmachen).
- **Update #7** (Entscheidung Mika 25.11., aktiv ab dem ersten US-Handelstag ab 26.11. – das ist **Fr 27.11.**,
  denn Do 26.11. ist Thanksgiving und die US-Börse hat zu; Fr 27.11. schließt sie schon um 19:00 Uhr): **Bert 2.0** – Checkliste statt Linien-Kreuzung,
  **Kauf UND Short** (auf fallende Kurse setzen), weiter 8 Aktien. Regeln in `strategie.py`:
  Markt-Ampel (S&P 500 über/unter Tagesdurchschnitt = VWAP), Ausbruch über das Hoch/unter das Tief der ersten
  30 Min. (15:30–16:00 Uhr), Volumen ≥ 1,5× normal für die Uhrzeit, Trend (Kurs über VWAP + Blau über Gelb),
  RSI < 70 (Short: > 30). Stop-Loss und Gewinnziel (2× Risiko) liegen als echte Orders bei Alpaca. Max. 50 $ Risiko
  pro Trade, 1 Trade pro Aktie und Tag, max. 3 Positionen, Tageslimit −150 $, neue Trades 16:05–20:30 Uhr,
  21:45 Uhr alles schließen. Logbuch: KAUF/SHORT, SCHUTZ (Stop/Ziel), VERKAUF/EINDECKEN (mit Grund Stop-Loss/Gewinnziel),
  TAGESLIMIT. Jede (fast) erfüllte Checkliste steht in `data/bert_checkliste.csv`.
  **Probelauf** (`trockenlauf.py`, gleicher Simulator wie der Backtest) mit echten Kursen vom 25.11., Stand 20:25 Uhr:
  Bert 2.0 hätte nur 1× gehandelt – Short Apple 16:20–17:25 Uhr, 8 Stück, 347,30 → 348,51 $, Stop-Loss, −9,69 $
  (1× Checkliste 5/5, 43× nur 4/5). Das ist NICHT passiert (Bert 2.0 handelt erst ab 27.11.) – im Video nur als
  „Probelauf: so hätte er entschieden“. Endgültig: `data/trockenlauf/2026-11-25.json` (erst verwenden, wenn
  `"vollstaendig": true`; sonst Workflow „Probelauf Bert 2.0“ per Hand starten, siehe Anleitung).
- **Wochenanalyse 28.11.** (Daten 23.–27.11., Mikas OK am 29.11. nachts: „Ja und ja“): Bert-Regeln **nicht**
  geändert (Bert 2.0 erst 1 Trade = Zufall), dafür Update #8 (Technik) und bei Kurt Update #9.
- **Update #8** (29.11., Bert, mit Mikas OK): Grund = 2 Lücken im Kontostand (Mo 23.11. 17:45–18:03, Mi 25.11.
  17:42–18:05) – GitHub hat einen Start verschluckt. Am Fr 27.11. kam Berts Meta-Kauf um 17:40, genau in diesem
  Zeitfenster. **Läufe bleiben 85 statt 70 Minuten wach** (`.github/workflows/bert.yml`, Zeitlimits 95/105 Min.).
  Keine Änderung an den Handelsregeln. Getestet mit nachgestellter Uhr (keine Orders): Lauf vom 25.11. hätte bis
  ca. 18:00 Uhr geprüft → Lücke ca. 5 statt 23 Min. Schließt nicht jede denkbare Lücke (nur bis ca. 15 Min.).
  Erster echter Einsatz: Mo 30.11.
- **Update #9** (29.11., Kurt, mit Mikas OK): Grund = Value kam **46 von 46 Mal beim Außenseiter** (nie unter
  Quote 3,90). Die Anbieter schlagen bei Außenseitern mehr Aufschlag drauf als bei Favoriten; Kurt hat ihn bisher
  bei allen Ausgängen gleich abgezogen (proportional) → Außenseiter zu gut eingeschätzt. **Jetzt „Power-Methode“**
  (`faire_chancen()` in `kurt.py`): Aufschlag ungleich abziehen, Außenseiter-Chancen schrumpfen stärker.
  Sonst alles gleich (2 % Value, max. Quote 6,00, zweitbeste Quote, 100 €, Notfall-Tipp). Im Logbuch steht
  „alte Rechnung: Tipp …“ bzw. „alte Rechnung: kein Tipp“, wenn die alte Rechnung anders entschieden hätte.
  Getestet mit nachgestellter Quoten-API (keine echten Abfragen): Beispiel Außenseiter 4,75 (2 von 20 Anbietern):
  alt +2,2 % Value → neu −0,5 %; Favorit 1,85: alt +0,4 % → neu +2,3 % (beides ausgedachte Testquoten, keine
  echten Spiele). **Ehrliches Risiko:** mit den
  gespeicherten Daten nicht nachrechenbar (Kurt speichert nur den besten Tipp, nicht alle Quoten) – kann sein,
  dass Kurt deutlich seltener tippt. Gilt ab Kurts Lauf So 29.11. für alle noch nicht geprüften Spiele (praktisch
  ab Di 1.12., Champions League – die Spiele bis Mo 30.11. hat er schon mit der alten Rechnung geprüft).
  Die 6 offenen Tipps laufen unverändert weiter.
- **Update #10** (1.12. abends, Bert, Mikas OK „Ja ändere den Vorschlag“): Grund = am Di 1.12. hat GitHub Bert in der ganzen
  Börsenzeit nur 3× gestartet (Start 16:13, Lücken 17:35–18:22 und 19:45–20:23) – Update #8 reicht nicht. **Staffellauf**
  (`staffel.py`, `.github/workflows/bert.yml`): (1) Jeder Lauf meldet ganz am Anfang selbst seinen Nachfolger an, solange die
  Börse offen ist oder in ≤ 3 Std. 45 Min. öffnet. Der wartet in der Warteschlange und startet direkt, wenn der Lauf fertig ist
  → keine Abhängigkeit mehr vom GitHub-Zeitplan. Nach Börsenschluss meldet niemand mehr an → Staffel endet von selbst.
  (2) Zeitplan beginnt 2 Std. früher (11:07 statt 13:07 UTC = 12:07 deutsche Zeit, 7 statt 4 Chancen vor Börsenbeginn);
  ein früher Lauf schläft bis 3 Min. vor Börsenbeginn. Zeitplan (alle 30 Min.) bleibt als Ersatz. (3) Klappt das Anmelden
  nicht, handelt Bert trotzdem (Schritt darf scheitern). Läufe weiter 85 Min. (Speichern wie bisher). Handelsregeln unverändert.
  Getestet: 14 Fälle mit nachgestellter Börsenuhr (offen / öffnet in 203 Min. / nach Schluss / Uhr nicht erreichbar / GitHub
  lehnt ab) ✓; auf GitHub 1.12. 23:31 Uhr Technik-Test (`staffel_test`): Lauf meldete Nachfolger an (`github-actions[bot]`),
  der wartete, startete danach und meldete nach Börsenschluss niemanden mehr an („Börse öffnet erst in 16,0 Std.“), beide grün,
  keine neuen Daten ✓. Ehrlich: den allerersten Start am Morgen kann nur der GitHub-Zeitplan auslösen – fällt der stundenlang
  aus, startet Bert weiter zu spät. Erster echter Einsatz: Mi 2.12.
- **Update #13** (8.12. abends, Momentum-Max, Mikas OK „Starte die Reparatur“): Grund = 2 Fehler am ersten Tag (Folge 19).
  (1) Verkauf + sofortiger Neukauf derselben Aktie: `bert.book_fill` löschte beim Buchen des Verkaufs den Merker `opened` → der
  Neukauf galt 5 Min. später als „Position vom Vortag“ und wurde verkauft (2× MSFT). Jetzt eigener Merker `eroeffnet` in `max.py`,
  den `book_fill` nicht anfasst; Reste vom Vortag werden weiter geschlossen, vorher werden offene Orders der Aktie gestrichen.
  (2) Schlusskurs-Order kam 15:50:40 New York (MOC_MIN 14 + Check-Takt :x0:40) – nach Alpacas Annahmeschluss 15:50 → nicht
  ausgeführt, 3 MSFT über Nacht. Jetzt MOC_MIN 20 (Order ca. 21:40 Uhr dt. Zeit, ausgeführt trotzdem zum Schlusskurs); nach dem
  Abschicken prüft Max den Status (abgelehnt → sofort raus); Not-Aus (5 Min. vor Schluss) schließt jede Position, für die keine
  offene Schlusskurs-Order mehr da ist. Handelsregeln unverändert (Verkauf + Neukauf im selben Moment bleibt – so steht es in der Studie).
  Getestet mit nachgestelltem Alpaca (keine Orders), 8.12. nachgespielt: alter Code zeigt beide Fehler (2× „Vortag“ 16:35/17:35,
  SCHLUSS 21:50, Position über Nacht), neuer Code 0× „Vortag“, SCHLUSS 21:40, nichts über Nacht; dazu „Order abgelehnt“ → sofort
  raus ✓, „Order verschwunden“ → Not-Aus 21:55 ✓, Folgetag 15:31 Rest + alte Order weg ✓. Erster echter Einsatz: Mi 9.12.
  (am 9.12. 15:31 wird zuerst der MSFT-Rest vom 8.12. als „Position vom Vortag“ verkauft – das ist gewollt).
- **Update #14** (13.12., Momentum-Max, Mikas OK zur Wochenanalyse 12.12.: „Ja, die Regeländerung finde ich gut mit Momentum
  Max“): Grund = Schlusskurs-Orders für Shorts wurden nicht ausgeführt (9.12. 4 von 5, 10.12. 6 von 6) → Shorts über Nacht,
  der Not-Aus aus Update #13 zählte die noch „offenen“ Orders als gültig. **Jetzt schließt der Not-Aus (ca. 21:55 Uhr, 5 Min. vor
  Schluss) JEDE noch offene Position**: erst die wartende Schlusskurs-Order streichen, warten bis Alpaca das bestätigt (bis 10 Sek.),
  dann Position schließen; klappt das nicht → „FEHLER“ im Logbuch. Im Not-Aus schickt Max keine neue Schlusskurs-Order mehr.
  Schlusskurs-Order um 21:40 bleibt (für Käufe klappt sie: 11.12. META). Handelsregeln unverändert. Für Zuschauer: „Max räumt
  5 Minuten vor Schluss selbst auf.“ Kosten: Ausstieg 5 Min. vor Schluss statt zum Schlusskurs (Spanne, ein paar Cent).
  Getestet mit nachgestelltem Alpaca (keine Orders, `max.py`): 10.12. nachgespielt – 21:40 6 SCHLUSS-Orders bleiben offen,
  21:50 nichts, 21:55 alle 6 eingedeckt, Orders gestrichen, kein FEHLER ✓; Streichen dauert 3 Sek. → trotzdem zu ✓; Alpaca
  streicht nie → FEHLER statt Absturz ✓; Position ohne Order → zu ✓; nichts offen → nichts ✓. Erster echter Einsatz: Mo 14.12.
  Ehrlich: Ursache, warum Alpaca die Short-Schlussorders nicht ausführt, weiter unbekannt – Update #14 ist das Sicherheitsnetz.
- **Wochenanalyse 12.12.** (Daten 7.–11.12., Mikas Antwort So 13.12.): Bert und Kurt **nichts geändert**, Max Update #14.
  Bert: 2 Trades, 2 im Plus, +33,77 $ (2. Plus-Woche); Probelauf an 4 von 4 vergleichbaren Tagen gleiche Trades, lückenlos,
  0 fehlgeschlagene Läufe (146 Läufe 5.–12.12.). Nachrechnung Bert-1.0-Regeln 7.–11.12.: 9 Trades, 3 im Plus, −88,52 $.
  Kurt: 123 Spiele + 30× Tore-Markt, 0 Value-Tipps (bester Benfica +1,96 %) → Notfall-Tipp PSG (gewonnen, +24 €). Grenze
  bewusst NICHT gesenkt (Absprache: neue Rechnung erst nach ~20 Tipps bewerten). Odds-API: 419 Credits übrig am 11.12.,
  ca. 13 pro Tag seit Update #12 → reicht.
- **Wochenanalyse 5.12.** (Daten 30.11.–4.12., Mikas Antwort So 6.12.: „Du brauchst nichts ändern. Ein bisschen mehr
  Content kommt ja mit dem neuen Trading Bot.“): bei beiden Bots **nichts geändert**. Bert 2.0: 3 Trades, 2 im Plus,
  +27,42 $; 108 von 161× „4 von 5“ fehlte das Volumen – Volumen-Hürde senken bewusst NICHT vorgeschlagen (Regeln im Test
  schon im Minus, 4 Trades = Zufall, mehr Trades nur für Content). Update #8 + #10 bewertet: seit 2.12. lückenlos, 0
  fehlgeschlagene Läufe. Kurt: Update #9 wirkt wie gedacht (bester Wert mit Value > 0 vorher 46 von 48× Quote über 3, jetzt
  6 von 31×; laut `kurt_analyse.csv`), aber 4 Tipps, 4 verloren (stand bei der Analyse noch nicht fest – Palace/Como erst
  im Lauf So 6.12.). Nicht ändern: 4 Tipps sagen nichts.
- **Wochenanalyse 21.11.** (mit Mika): bei beiden Bots **nichts geändert**. Bert: erst 1 echter Trade, Update #4 läuft erst ab 23.11. – erst eine Woche ohne Pannen abwarten. Kurt: Update #3 erst seit 20.11. – nach einer Woche Daten bewerten.

## Für die nächsten Folgen merken
- **Staffellauf (Update #10) läuft stabil** (2.–4.12. lückenlos, in der Wochenanalyse 5.12. bewertet). Weiter täglich kurz
  prüfen (Lücken in `bert_kontostand.csv`, fehlgeschlagene Läufe); nur erwähnen, wenn etwas schiefgeht.
- **Update #9 (Kurt) – Stand nach Woche 1 neue Rechnung:** 4 Tipps, **4 verloren** (−400 €): Leeds, Brentford, Crystal Palace,
  Como (erster Favorit). Laut Kurts eigener Rechnung passiert „alle 4 verloren“ in ca. 15 % der Fälle. 7× hätte die alte
  Rechnung getippt (meist Unentschieden/Außenseiter), dazu 6.12. Barcelona–Man City Unentschieden (+2,8 %, alt). Value-Verteilung
  passt jetzt (kaum noch Außenseiter). Nicht wegen 4 Tipps zurückdrehen oder die Grenze senken. Ehrlich weiter zählen;
  frühestens nach ca. 20 abgerechneten Tipps neue Rechnung bewerten (nur mit Mikas OK). Ergebnisse der „alte Rechnung: Tipp“-
  Spiele werden nicht gespeichert → Vergleich alt/neu geht nur per Hand.
- **Kurt diese Woche:** CL/EL/ECL, Freitagsspiele (Lauf 9.12.: 7), Samstagsspiele (Lauf 10.12.: 31), Sonntagsspiele (Lauf 11.12.: 46)
  geprüft, kein Value-Tipp → **erster Notfall-Tipp** (Lauf 11.12.): Paris SG – Paris FC, Sa 12.12. 17:15, Quote 1,48, Value +1,9 %, 50 €.
  Ergebnis in Kurts Lauf So 13.12. (Folge Mo/Wochenrückblick). Kasse 10.500 €, 50 € offen.
  Seit Lauf 8.12. Update #12 (11 Wettbewerbe + „Über/Unter 2,5 Tore“) – erste Tor-Tipps im Video einfach erklären.
- **Kurts +1.000 € am Wochenende 28./29.11. ehrlich einordnen:** 3 von 6 Außenseitern getroffen, nach Kurts eigener (alter,
  wohl zu optimistischer) Rechnung wären ~1,3 Treffer normal gewesen. 7 Tipps sagen nichts über Können. In Folge 12 so gesagt.
  Nicht als Beweis für die alte Rechnung verkaufen. Mi 2.12. spielen Leeds und Brentford (erste Tipps neue Rechnung).
- **Gegenprobe 7.12. – Achtung, andere Regeln:** Der Probelauf (22:28 UTC) lief schon mit Update #12 (Volumen 1,2×) und
  findet SPY Short 17:00 4 à 721,36 → 21:45 à 720,38 = +3,89 $ (2× 5/5). Echt (alte Regel 1,5×): 0 Trades, 21× 4/5 (19× Volumen).
  Kein Fehler, sondern Regeländerung – in Folge 18 so gezeigt („mit der neuen Regel hätte …, Probelauf“). Ab 8.12. wieder 1:1 vergleichbar.
- **Gegenprobe 30.11. (erledigt):** Probelauf 0 Trades (0× 5/5, 23× 4/5) = echt 0 Trades ✓.
- **Gegenprobe 1.12. (erledigt):** Probelauf ebenfalls nur Meta 17:20 → 21:45 (648,46 → 649,28 $, +3,28 $; echt +8,60 $,
  Unterschied = Ausführungspreise). In den Lücken wurde **kein** Trade verpasst. Nicht im Video (Platz).
- **Gegenprobe 2.12. (erledigt):** Probelauf 0 Trades (0× 5/5, 8× 4/5) = echt 0 Trades, 8× 4/5 ✓.
- **Gegenprobe 3.12. (erledigt):** Probelauf 0 Trades (0× 5/5, 13× 4/5) = echt ✓.
- **Gegenprobe 4.12. (erledigt, in Folge 17):** Probelauf MSFT Short 16:55 → Ziel 19:05 (+22,60 $), QQQ Short 19:35 → Stop 20:10
  (−5,77 $) = echt (MSFT 19:07 +23,96 $, QQQ 20:14 −5,14 $). Woche 30.11.–4.12.: Probelauf an allen 5 Tagen gleiche Trades.
- **Nachrechnung Woche 3 (nicht im Video):** Bert-1.0-Regeln 30.11.–4.12. = 10 Trades, 5 im Plus, +2,55 $
  (`data/nachrechnung/bert_2026-11-30_bis_2026-12-04.csv`); echt Bert 2.0: 3 Trades, +27,42 $. 1 Woche = Zufall.
- **Probelauf an kurzen Börsentagen:** `trockenlauf.py` (Simulator wie Backtest) kennt keine kurzen Tage. Am 27.11. hätte er
  um 18:00 noch SPY gekauft (+6,92 $) und bis 19:15 (nach Börsenschluss) gehalten – der echte Bert durfte ab 17:45 nichts
  Neues mehr (richtig so). `"vollstaendig"` bleibt dort `false`. Nächster kurzer Tag: Do 24.12. – Probelauf dann nicht als
  Gegenprobe nehmen oder vorher anpassen (nur mit Mikas OK).
- **Gegenprobe 27.11. (erledigt):** gleicher Einstieg Meta 17:40, beide Stop-Loss. Echt −14,40 $ (Kauf 631,26, Stop 18:05
  à 627,66), Probelauf −10,12 $ (630,54 → 628,01, 18:00). Unterschied = teurere Ausführung beim echten Kauf.
- **Nachrechnung Woche 2 (nicht im Video):** Bert-1.0-Regeln 23.–27.11. = 9 Trades, 3 im Plus, −17,73 $
  (`data/nachrechnung/bert_2026-11-23_bis_2026-11-27.csv`); echt Mo–Mi 14 Trades, −62,37 $. Mi passt fast 1:1 (gleiche
  4 Aktien) → Update #4 wirkt. Di echt schlechter (−118,88 vs. −76,94 $): 3 Hin-und-her-Trades (Meta 15:51–15:56,
  Microsoft 17:32–17:37, Meta 19:05–19:20, zusammen −20,65 $) – Bert 1.0 hat alle 5 Min. auf die noch nicht fertige
  15-Min-Kerze geschaut. Mo: Apple-Kauf (Kreuzung über Nacht) zählt die Nachrechnung nicht. Fr: Bert 1.0 hätte nichts gemacht.
- **„Markt diese Woche“ immer einordnen:** Woche 2 Freitag zu Freitag +5,5 %, aber fast alles war der Sprung übers
  Wochenende (Fr 690,68 → Mo-Eröffnung 724,29 $), Mo–Fr nur +0,63 %. Daytrader können solche Sprünge nicht mitnehmen.
  (In der Wochenanalyse an Mika stand zuerst nur „+5,5 %“ – im Video richtig eingeordnet, Mika informiert.)
- **Bert 2.0 Trade-Größe:** wegen max. 3.000 $ pro Aktie war das Risiko nur ~10 $ (statt bis 50 $) – Gewinnziel damit nur ~20 $. Die Kauf-Ausführung lag 1,11 $ über dem Signalkurs (Verlust +4,44 $ höher als geplant). Beobachten, ob das öfter passiert (Änderung nur mit Mikas OK). 1.12.: Ausführung 0,19 $ UNTER dem Signal (648,24 statt 648,43) – also nicht immer teurer. 4.12. (Shorts): MSFT 452,99 statt 452,87 (0,12 $ besser), QQQ 656,00 statt 655,98; Risiko 12 $ bzw. 5 $ (3.000-$-Grenze).
- **Momentum-Max – Update #13 am 9.12. geprüft (Folge 20):** Fehler 1 (Neukauf als „Vortag“ verkauft) behoben ✓, MSFT-Rest 15:32
  verkauft ✓, SCHLUSS 21:40 ✓ – **aber 4 von 5 Schluss-Orders (AAPL, AMZN, META, MSFT, alle Shorts) nicht ausgeführt**, nur TSLA um
  21:59 eingedeckt (warum 21:59 statt 22:00, unklar). Not-Aus 21:55 griff nicht, weil die Orders bei Alpaca noch „offen“ waren.
  Ursache unklar (Alpaca-Papier-Konto füllt Schlusskurs-Orders für Shorts nicht? Order-Status prüfen – geht nur mit den Max-Keys im
  Workflow). Erwartet 10.12. 15:31: 4× „Position vom Vortag übrig“ → Eindecken (alte Orders werden vorher gestrichen). In Folge 21
  zeigen. Lösung (z. B. Not-Aus schließt um 21:55 alles, egal ob Order offen) nur mit Mikas OK.
  **10.12.: 4 Vortags-Shorts 15:31–15:33 eingedeckt (−12,61 $) ✓ – aber wieder 0 von 6 Schluss-Orders ausgeführt** (alle Shorts,
  Lauf 22:00:58 noch „offene Positionen: 6“, Not-Aus griff wieder nicht). 2. Tag in Folge → Mika gefragt, ob repariert werden soll
  (Vorschlag: Not-Aus 21:55 schließt alles, egal ob Schluss-Order offen). **Stand 11.12.: noch keine Antwort/kein OK, Code unverändert.**
  **11.12.: 6 Vortags-Shorts 15:31–15:34 eingedeckt (+51,63 $ ggü. Einstieg, Konto −16,04 $ ggü. Vorabend) ✓; einzige SCHLUSS-Order
  (META, **Kauf**) 21:40 → ausgeführt 21:59 ✓, nichts über Nacht.** Bisher: Kauf-Schlussorders klappen; Short-Schlussorders 9.12. 1 von 5
  (TSLA), 10.12. 0 von 6 → Verdacht Shorts, aber nicht bewiesen. Bleibt offen, bis Mika entscheidet.
  Auffällig (Regel, kein Fehler): „unter Tagesdurchschnitt raus“ + „über Rauschzone rein“ im selben Moment = Verkauf und Neukauf
  gleichzeitig (kostet nur die Spanne). So steht es in der Studie/im Labor – nur mit Mikas OK ändern.
- Content-Idee „150 Strategien getestet“ ist in Folge 9 in Kurzform gelaufen; eine eigene längere Folge wäre noch möglich.
- Ab Folge 4: kein „FOLGEN →"-Button und kein „Folgen!" im Sprechertext mehr.
- Value (Münzwurf-Szene) lief zuletzt in Folge 17 (5.12.) – im übernächsten Wochenrückblick wieder; Linien/Checkliste für
  Neue im Wochenrückblick Sa 12.12. kurz erklären.
- Nächster Wochenrückblick Sa 12.12.: Wochenbilanz Bert 2.0 (Woche 3 war +27,42 $), Probelauf-Gegenprobe für jeden Tag.
  `nachrechnung.py` rechnet die alten Linien-Regeln – höchstens als Vergleich „alte gegen neue Regeln“, sonst Probelauf.

## Strategie-Forschung Bert 3.0 (25.11.)
Ergebnis in `forschung/ERGEBNIS.md`: ~150 Varianten, 2018–2023 entwickelt, 2024–2026 einmal getestet. Keine
Strategie schafft viele Trades UND Gewinn. Nur Rauschzonen-Momentum auf SPY+QQQ blieb im Endtest knapp im Plus
(~2 Trades/Tag); auf Berts 8 Werten (~8 Trades/Tag) im Endtest leicht im Minus.
**Entscheidung Mika (25.11. 23:52): zweiter Trading-Bot „Momentum-Max“** (Actionbot) mit Rauschzonen-Momentum auf
Berts 8 Werten, eigenes Alpaca-Demokonto (Mika legt es an, neue Keys als eigene GitHub-Secrets). **Bert 2.0 bleibt**
(Duell „Vorsicht gegen Vollgas“: gleiche 8 Aktien, gleiche 10.000 $, andere Regeln). Bauen: Do 26.11. mit Mika,
Start geplant Mo 30.11. Videos: täglich der Bot mit der meisten Action im Fokus, die anderen im Zwischenstand.
Ehrlich bleiben: laut Endtest eher leicht im Minus – Experiment, keine Gewinnversprechen. Content-Idee: eigene Folge „150 Strategien getestet – das kam raus“ (ehrlich, nur echte Zahlen aus
`forschung/LOG.md`).

## Update #11 – Momentum-Max (gebaut Mo 07.12., erster Handelstag Di 08.12.)
- Mika hat das zweite Demokonto angelegt (Keys als Secrets MAX_API_KEY/MAX_SECRET_KEY). Probelauf 04.12. mit
  Max' Keys ✓ (Konto erreichbar, Short erlaubt): 8 Einstiege, −4,31 $ ohne Kosten – kleine Beträge, viel Action.
- Rechnung live = Labor geprüft (Grenzen, VWAP, Hebel und Trades an einem Testtag identisch).
- Workflow `max.yml` (Staffellauf wie Bert, eigene Warteschlange), Logbücher `data/max_*`.
- Baukasten: `"bot": "max"` für chart/trades/bilanz/konto, Kopfzeile und `stand` mit drei Bots ab 08.12.
- Erste Folge mit Max: Folge 19 (8.12.) – lückenlos, keine FEHLER-Zeilen, aber 2 Programmfehler (siehe „merken“).

## Update #12 (Mikas OK 07.12., gilt ab Di 08.12.)
- **Bert:** Volumen-Schwelle 1,2× statt 1,5× (strategie.py). Backtest 8 Aktien: 2018–23 1,1 → 1,8 Trades/Tag,
  −2.097 → −3.780 $; 2024–26 −667 → −794 $. Ehrlich: mehr Action, etwas mehr Minus. Andere Ideen getestet und
  verworfen (bringen fast nichts): „nochmal nach Gewinn“, ohne Grenze von 3 Positionen.
- **Max:** bleibt bei 30 Min. (alle 5 Min.: 20 Trades/Tag, aber 2018–23 −8.956 $; 30 Min.: +5.311 $). Gut fürs Video.
- **Kurt:** + 2. Bundesliga, Eredivisie, Primeira Liga; + „Über/Unter 2,5 Tore“ in den 5 Top-Ligen. Pokale bewusst
  nicht (Verlängerung/Elfmeter vs. 90-Min.-Tipp; Halbzeit/Torschütze nicht abrechenbar, nur US-Anbieter).
  Credits beobachten (500/Monat; jetzt 2 pro Top-Liga-Abfrage) – in der Wochenanalyse 12.12. prüfen.
- **Erklärvideo „Die 3 Bots“** (Spezial, `video/folgen/spezial_bots.json`) mit diesen Regeln. Fertig 07.12. (96 Sek., an Mika geschickt; 2 Sätze gekürzt: Münzwurf + „alles echt“).

## Offene Punkte (Stand 11.12.)
- **11.12.**: kein fehlgeschlagener Lauf (Börsen-Bert 6× + Momentum-Max 6× grün, je 5 „cancelled“ = normal; Kurt, Chartdaten grün).
  Bert lückenlos 15:27–21:55 (83 Einträge), Konto über Nacht 10.→11.12. wieder −0,07 $ ohne Trade (9.952,14 → 9.952,07), im Video nicht
  erwähnt. Max lückenlos 15:27–22:00 (84). Chartdaten per Hand gestartet (21:16 UTC). Max' Wunsch-Reparatur (Schluss-Orders) weiter ohne OK.
  Gegenprobe 10.12. (Probelauf): QQQ Short 16:45 → Ziel 17:35, +21,45 $ (2× 5/5, 108× 4/5); echt 16:45 → Ziel 17:02, +23,33 $ –
  gleicher Trade, Probelauf-Ausstieg 33 Min. später (Simulator sieht nur fertige 5-Min-Kerzen/Kursabweichung 0,02 %), kein Fehler.
  Gegenprobe 11.12. offen (Probelauf läuft ca. 22:25).
- **10.12.**: kein fehlgeschlagener Lauf (Börsen-Bert, Momentum-Max, Kurt, Chartdaten, Stimme grün; „cancelled“ = normal). Bert lückenlos
  15:31–21:55 (82 Einträge), Konto über Nacht 9.→10.12. unverändert (9.928,81 $), Tag = Trade (+23,33 $). Max: 6 Shorts über Nacht
  (siehe „merken“). Max' geplanter Nachlauf (21:42 UTC) kam bis 22:00 UTC nicht. Chartdaten per Hand gestartet (21:16 UTC).
  Gegenprobe 9.12. (Probelauf): 0 Trades, 41× 4/5 = echt ✓.
- **9.12.**: kein fehlgeschlagener Lauf (Börsen-Bert, Momentum-Max, Kurt, Stimme grün; „cancelled“ = normal). Bert + Max lückenlos
  (Bert 15:27–21:55, 83 Einträge; Max 15:27–22:00, 85). Bert-Konto über Nacht 8.→9.12. wieder −0,07 $ ohne Trade (9.928,88 → 9.928,81).
  Max: 4 Shorts über Nacht (siehe „merken“). Max' geplanter Lauf 21:12 UTC kam nicht, 21:43 UTC kam (22:43 Konto 9.939,53 $, nachbörslich).
  Max-Konto „heute“ in der Szene rechnet ab der letzten Zeile vom 8.12. (23:32, 9.984,14) – nicht ab dem Stand in Folge 19 (9.988,07).
  Chartdaten 9.12. schon von Berts Lauf 22:14 vollständig gespeichert. Gegenprobe 9.12. erledigt (siehe 10.12.).
- **8.12.**: kein fehlgeschlagener Lauf (Börsen-Bert + Momentum-Max je 7× grün, Rest „cancelled“ = normal; Kurt, Chartdaten grün).
  Bert und Max lückenlos 15:31–21:55. Bert-Konto über Nacht 7.→8.12. unverändert (9.918,44 $), Tag = Trade (+10,44 $).
  Max: 2 Programmfehler (siehe „merken“), 3 MSFT über Nacht. Gegenprobe 8.12. (Probelauf 22:23 UTC, nach dem Bau): MSFT Kauf 20:35 → Ziel 20:45, +10,84 $ = echt (20:35 → 20:48, +10,44 $) ✓, 1× 5/5, 23× 4/5.
- **7.12.**: kein fehlgeschlagener Lauf (10× Börsen-Bert davon 5 „cancelled“ = normal, Kurt, Chartdaten, Momentum-Max-Test grün).
  Kontostand lückenlos 15:27–21:55 (83 Einträge). Konto übers Wochenende 4.→7.12. −0,13 $ ohne Trade (9.918,57 → 9.918,44) –
  Ursache weiter unklar, im Video nicht erwähnt. Stimme: Lauf für Folge 18 kollidierte beim Speichern mit dem Spezial-Lauf
  (beide vertonten spezial_bots, Merge-Konflikt bei WAVs) → Clips gingen verloren, Lauf trotzdem „success“. Nächster Lauf hat
  sie nachgeholt. Tipp: Spezial und Tagesfolge nicht gleichzeitig vertonen lassen.
- **Woche 30.11.–6.12.**: 0 fehlgeschlagene Läufe (35 Börsen-Bert grün + 12 „cancelled“ = normal, 6 Kurt, 5 Chartdaten,
  5 Probelauf, 9 Stimme). Konto über Nacht ohne Trade diese Woche −0,14 $ (27.→30.11. und 1.→2.12. je −0,07 $) – Ursache
  weiter unklar. Konto Fr→Fr +27,28 $, Trades +27,42 $.
- **4.12.**: kein fehlgeschlagener Lauf (12× Börsen-Bert davon 6 „cancelled“ = normal, Kurt, Chartdaten grün). Konto über
  Nacht 3.→4.12. unverändert (9.899,75 $), Konto-Plus = Summe der Trades (+18,82 $).
- **3.12.**: kein fehlgeschlagener Lauf (9× Börsen-Bert davon 3 „cancelled“ = normal, Kurt, Chartdaten, 2× Stimme grün). Konto über
  Nacht 2.→3.12. diesmal unverändert (9.899,75 $). Kurts Kasse −200 € durch Leeds/Brentford.
- **2.12.**: kein fehlgeschlagener Lauf (9× Börsen-Bert davon 3 „cancelled“ = normal, Kurt, Chartdaten grün). Konto über
  Nacht 1.→2.12. erneut −0,07 $ ohne Trade (9.899,82 → 9.899,75) – Ursache weiter unklar, im Video nicht erwähnt.
- **1.12. abends**: Update #10 (Staffellauf) mit Mikas OK gebaut und getestet (siehe Updates).
- **1.12.**: kein fehlgeschlagener Lauf (4× Börsen-Bert, Kurt, Chartdaten, 2× Stimme grün), aber nur 3 Bert-Starts in der
  Börsenzeit → Lücken (siehe oben). Konto über Nacht 30.11.→1.12. diesmal unverändert (9.891,22 $). Der Verkauf um 21:45
  wurde erst im Lauf 22:34 ins Logbuch geschrieben (Ausführung 650,39 $); das ist normal, wenn der Lauf direkt nach dem
  Verkauf endet.
- **30.11.**: kein fehlgeschlagener Lauf (6× Börsen-Bert, Kurt, Chartdaten, Stimme grün). Konto über Nacht 27.→30.11.
  erneut −0,07 $ ohne Trade (9.891,29 → 9.891,22) – Ursache weiter unklar. Im Video nicht erwähnt.
- **28.11.**: kein fehlgeschlagener Lauf (Kurt Sa: 3 Montagsspiele, kein Tipp). Woche 23.–28.11.: kein einziger
  fehlgeschlagener Bot-Lauf, nur 3× Forschung am 25.11. Konto über Nacht ohne Trade diese Woche zusammen −0,73 $
  (Konto −77,50 $ vs. Trades −76,77 $) – Ursache weiter unklar.
- **27.11.**: kein fehlgeschlagener Lauf. Konto über Nacht 26.→27.11. unverändert (9.905,69 $) – diesmal keine Abweichung. Kurt: Value jetzt 46 von 46 Mal beim Außenseiter (heute 5 Tipps + La Coruña 12,00 und Monza 14,50 zu riskant).
- **26.11.**: Konto über Nacht 25.→26.11. erneut −0,21 $ ohne Trade (9.905,90 → 9.905,69), Börse zu. 4. Mal – Ursache weiter unklar (Gebühren/Zinsen bei Alpaca?). Im Video nicht erwähnt.
- **25.11. 22:31 UTC**: 1 fehlgeschlagener Lauf „Forschung: Daten übertragen“, 2 Min. später erneut erfolgreich. Betrifft nur die Forschung. Am 26.11. kein fehlgeschlagener Lauf.
- **Momentum-Max**: Stand 26.11. abends noch nichts im Repo (Alpaca-Demokonto + Keys von Mika nötig).
- **Kurt**: Value bisher 39 von 39 Mal beim Außenseiter (laut `kurt_entscheidungen.csv` bis 26.11.: 37× Quote über 6 = zu riskant, 2 Tipps Man United 4,70 und Rayo 6,00). Am 26.11. allein 15 bei EL/ECL + 3 Wochenendspiele (Alavés 21,00, Genoa 10,00, Lorient 15,00) → in der Wochenanalyse 28.11. angesprochen (46 von 46) → **Update #9** (29.11.).
- **25.11.**: Lücke im Kontostand 17:42–18:05 (23 Min., wie am 23.11. zwischen zwei GitHub-Starts). Nichts verpasst: erste Kreuzung des Tages erst 18:15 (Meta, gekauft 18:20). Zweite Lücke dieser Art in 3 Tagen → beobachten; Bert 2.0 handelt ab 16:05, eine Lücke kann dann einen Ausbruch verpassen (Änderung nur mit Mikas OK). → **Update #8** (29.11.): Läufe 85 statt 70 Min.
- **25.11.**: Konto über Nacht 24.→25.11. −0,45 $ ohne Trade (9.870,37 → 9.869,92). Darum zeigt die Konto-Szene „heute +35,53 $“, Trades ergeben +35,98 $. Ursache unklar (3. Mal, evtl. Gebühren/Zinsen bei Alpaca).
- **25.11.**: 2 fehlgeschlagene Läufe „Forschung: Daten laden“ (19:50 UTC): Alpaca 403 „subscription does not permit querying recent SIP data“ (Gratis-Abo darf keine aktuellen SIP-Daten). Betrifft nur die Forschung, nicht die Bots. Alle 7 Börsen-Bert-Läufe und beide Kurt-Läufe grün.
- ~~**23.11. – Schlusskurs-Sicherung abgelehnt**~~ (Kauf war noch nicht ganz ausgeführt → Alpaca: „potential wash trade“, danach den ganzen Tag keine Sicherung) → mit **Update #5** behoben, am 25.11. geprüft: alle 4 Sicherungen gesetzt, kein FEHLER. Am 24.11. (noch alter Code) keine Ablehnung: 9 Käufe, 7 Sicherungen gesetzt, die 2 anderen Käufe waren beim nächsten Check schon wieder verkauft.
- **24.11.**: Konto-Szene zeigt „heute −118,95 $“, Hook/Bilanz −118,88 $ (Summe der Trades). Differenz 0,07 $ = Konto über Nacht 23.→24.11. ohne Trade (wie am 19.→20.11., Ursache unklar). Im Video nicht erklärt.
- **24.11.**: Tesla-Stop-Loss bei −1,70 % statt −1,5 % (Bert prüft nur alle 5 Min.). Kein Fehler im Code, aber die Notbremse ist dadurch nicht exakt. → Mit Bert 2.0 (Update #7) gelöst: Stop-Loss und Gewinnziel liegen ab 27.11. als echte Orders bei Alpaca.
- Update #4 am 23.11. geprüft: Start pünktlich 15:31, nichts verloren (doppelte Zeilen 19:08/21:19 durch überlappende Läufe, harmlos). Aber 1 Lücke 17:45–18:03 (Lauf endete 17:45, nächster GitHub-Start erst 18:03). Beobachten – wenn das öfter passiert, evtl. Läufe noch länger wach lassen (nur mit Mikas OK).
- ~~Bert verpasst die erste Börsenstunde~~ und ~~Speicher-Konflikt (Log 21:32–22:00 am 20.11. verloren)~~ → mit Update #4 behoben (am 23.11. geprüft, siehe oben).
  Die verlorenen Zeilen vom 20.11. wurden nicht nachgetragen (nichts passiert: 9.968,79 $, 0 Positionen – steht im Actions-Log), damit Video und Daten zusammenpassen.
- Chartdaten speichert Bert um 22:02 zu früh (erst ab 22:05 erlaubt) → „Chartdaten" täglich per Hand starten (macht die tägliche Routine, kein Problem).
- Kurt prüft jedes Spiel nur einmal: Bundesliga-Spiele vom Wochenende waren schon am 19.11. (alte 3-%-Regel) geprüft, daher steht am 20.11. „4 Ligen". Alle lagen unter 2 %, also kein Tipp verpasst.
- Konto über Nacht 19.→20.11. −0,06 $ ohne Trade (Ursache unklar, evtl. Gebühr/Rundung bei Alpaca).
- Nachrechnung 21.11.: Meine erste schnelle Version (17 Trades, −240 $, an Mika geschickt) war zu grob – sie hat Kreuzungen über Nacht gezählt. Saubere Version (im Video): Mi–Fr 4 Käufe, alle im Minus, −37,51 $; Mo–Fr wären es 8 Käufe, alle im Minus, −93,22 $. Mit Kreuzungen über Nacht (unsicher) wären es Mi–Fr bis zu 11 Käufe / −171 $.
- Hinweis zu Folge 4 („bei allen 8 Aktien nicht kaufen“): stimmt für die Zeit, in der Bert wach war. Apple lag zum Börsenstart am 20.11. kurz über Gelb (Kreuzung vorbörslich) – ob das ein Kauf gewesen wäre, lässt sich nicht sicher sagen. Nicht nachträglich korrigiert.
