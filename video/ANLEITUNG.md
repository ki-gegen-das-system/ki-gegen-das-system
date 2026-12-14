# Anleitung: Tägliche Folge bauen (für Claude) – Version 2 (ab Folge 4)

Kanal **„KI gegen das System"** – TikTok / Insta Reels / YouTube Shorts. Besitzer: Mika (Azubi, kann nicht
programmieren, nutzt nur iPhone/iPad, zeigt sich nicht im Video). Sprache: Deutsch, duzen, locker, kurz.
Mika will ehrliches, kritisches Feedback.

## ⚠️ TESTWOCHE Di 15.12. – So 20.12.2026 (Update #15, Mikas Entscheidung 14.12.) – geht allem anderen vor
**Warum:** Die Videos laufen schlecht (Aufrufe von ca. 300 auf ca. 150 gefallen, nichts viral). Mika testet eine letzte Woche
mit größeren Zahlen und zwei kürzeren Videos pro Tag. Danach entscheidet ER, ob es Bot-Videos weiter gibt (die Bots laufen so
oder so weiter). Nach dem 20.12. nichts von selbst zurückstellen – erst Mika fragen.

**1. Zehnfacher Einsatz für alle drei Bots (ab 15.12.)**
- Bert: max. 500 $ Risiko pro Trade, max. 30.000 $ pro Aktie, Tageslimit −1.500 $ (`EINSATZ_FAKTOR` in `bert.py`).
- Max: zehnfache Stückzahl, höchstens 40.000 $ pro Aktie (`EINSATZ_FAKTOR`, `MAX_PRO_AKTIE` in `max.py`).
- Kurt: 1.000 € pro Value-Tipp, 500 € beim Notfall-Tipp, 1.000 € pro Darts-Tipp.
- Startgeld bleibt 10.000 $ / 10.000 €, die Prozent-Rechnung auch → Prozente schwanken jetzt zehnmal so stark.
  Alte Trades/Tipps bleiben, wie sie waren – **nichts hochrechnen**. Ab 15.12. sind die Beträge echt zehnmal so groß.
- **Ehrlich sagen:** in den ersten Videos (15./16.12.) deutlich („Ab heute: zehnfacher Einsatz“), danach reicht eine kurze
  Zeile im Hook oder Untertitel („10× Einsatz seit 15.12.“).

**2. Zwei Videos pro Tag (Mo–Fr) statt einem – je 30–45 Sekunden, eine Geschichte pro Video**
- **Video A „Trading“** (zuerst, Folge N): nur Bert + Max. `hook` → `chart` (spannendster Trade, `"bot": "max"` für Max)
  → `bilanz` und/oder `konto` → `stand` mit `"bots": ["bert", "max"]` → `frage`. Kein Kurt.
- **Video B „Tipps“** (danach, Folge N+1): nur Kurt (Fußball + Darts). `hook` → `tipps` (Ergebnisse, `"sport": "darts"` oder
  `"fussball"` zum Trennen) → neue Tipps (`kurt` für Fußball-Rechnung, `tipps` mit offenen Darts-Tipps) → `stand` mit
  `"bots": ["kurt"]` → `frage`. Kein Bert/Max. `value` nur, wenn ein Fußball-Value-Tipp dabei ist.
- **Hook = Betrag in $ bzw. €, nicht in Prozent** (z. B. `"gross": "+380 $"` oder `"−1.000 €"`) in den ersten 2 Sekunden.
  **Prozente nur am Ende** in der `stand`-Szene als Zusammenfassung.
- **Hook ohne Vorwissen verständlich:** wer Bert nicht kennt, muss sofort kapieren, worum es geht. Also nicht „Bert shortet QQQ“,
  sondern z. B. „Eine KI handelt Aktien mit Spielgeld. Heute: plus dreihundertachtzig Dollar.“ Keine Bezüge auf frühere
  Folgen im Hook.
- Titel z. B. „TRADING · 15.12.“ und „TIPPS · 15.12.“. Beide Folgen bekommen fortlaufende Nummern (Stimme: `stimme/folgeN.txt`
  und `stimme/folgeN+1.txt` können zusammen gepusht werden).
- Ist in einem Bereich gar nichts passiert (z. B. Börse zu, keine Tipps entschieden und keine neuen): trotzdem ein kurzes,
  ehrliches Video – oder Mika sagen, dass es heute nur eins gibt, und warum.
- Samstag (Wochenrückblick) bleibt ein Video, aber auch dort: Hook in $/€, Prozente am Ende.

**3. Darts-WM-Tipps (nur Spielgeld) – trägt Claude bei der täglichen Folge selbst ein**
- Kurts Quoten-API (the-odds-api.com) hat kein Darts → dafür gibt es `darts.py` (gleiche Kasse wie Kurt, `data/kurt_*`).
- **Zuerst auswerten:** `python3 darts.py liste`. Für jedes beendete Spiel das echte Ergebnis per Websuche prüfen (zwei
  Quellen) → `python3 darts.py ergebnis --id darts-JJJJMMTT-N --sieger "Name" --ergebnis "3:1"`.
- **Dann neue Tipps** für den nächsten Spieltag (freitags auch für Samstag und Sonntag – es gibt am Wochenende keine tägliche
  Folge): Spielplan der PDC-WM und echte Quoten per Websuche (Weihnachtspause beachten). Höchstens 2 Tipps pro Spieltag, nur
  „wer gewinnt das Spiel“, Quote 1,50–3,00, nur Spiele, die noch nicht angefangen haben:
  `python3 darts.py tipp --spieler "A" --gegner "B" --tipp "A" --quote 1.72 --anstoss "JJJJ-MM-TT HH:MM" --grund "…" --quelle "…"`
  (Anstoß in deutscher Zeit). Grund = ein Satz mit echten Daten (z. B. Average, Ranking, Ergebnis der letzten Runde).
  **Nur Quoten, die du wirklich gesehen hast – nie schätzen.** Keine verlässliche Quote gefunden → kein Tipp, ehrlich sagen.
- Danach `data/kurt_*` committen und pushen (vorher `git pull --rebase`).
- **Im Video:** „Darts-Tipp von Claude – ohne Kurts Value-Rechnung, tausend Euro Spielgeld.“ Keine Anbieter, keine Quellen-Namen
  von Wettseiten, Wort „Tipp“ statt „Wette“, Hashtags nie `#wetten`/`#sportwetten` (gilt weiter alles aus den Regeln unten).

## Die Serie
- **Börsen-Bert** (blau, `bert.py`): Daytrading mit US-Aktien auf Alpaca-Demokonto, 10.000 $ Spielgeld
  (das Demokonto hat 100.000 $, Bert nutzt nur 10.000 $ – im Video immer 10.000 sagen).
  8 Aktien: SPY (S&P 500), QQQ (Nasdaq 100), Apple, Microsoft, Nvidia, Amazon, Meta, Tesla.
  US-Börse: 15:30–22:00 Uhr deutsche Zeit. Prüft alle 5 Minuten (Läufe je 85 Min., Update #4 + #8). Seit Update #10 (2.12.) „Staffellauf“: jeder Lauf meldet
  selbst den nächsten an, solange die Börse offen ist (`staffel.py`) – für Zuschauer: „Bert weckt sich jetzt selbst.“
  **Bert 1.0 (bis Mi 25.11.):** Kauf, wenn die schnelle Linie (EMA 9) die langsame (EMA 21) nach oben kreuzt
  und RSI < 70; Verkauf bei Gegen-Kreuzung, −1,5 %, +3 %, vor Börsenschluss alles.
  **Bert 2.0 (Update #7, ab dem ersten US-Handelstag ab 26.11. = Fr 27.11.):** handelt nur, wenn ALLE 5 Punkte
  seiner Checkliste erfüllt sind – und darf jetzt auch auf fallende Kurse setzen („Short“). Regeln in `strategie.py`.
  1. **Markt-Ampel:** S&P 500 über seinem Tagesdurchschnitt → nur Käufe. Darunter → nur Shorts.
  2. **Ausbruch:** Kurs bricht über das Hoch (Kauf) bzw. unter das Tief (Short) der ersten 30 Minuten (15:30–16:00 Uhr).
  3. **Volumen:** mindestens 1,2× so viel gehandelt wie sonst um diese Uhrzeit (Schnitt der letzten 10 Tage;
     bis 07.12. 1,5× – Update #12 für mehr Trades, Backtest: ~1,8 statt 1,1 Trades/Tag, etwas mehr Minus).
  4. **Trend:** Kurs über dem Tagesdurchschnitt und schnelle Linie über der langsamen (Short: beides umgekehrt).
  5. **RSI** (Überhitzung) unter 70 (Short: über 30) – nicht hinterherrennen, wenn es schon zu weit gelaufen ist.
  Dann sofort mit **Stop-Loss** (unter dem 30-Min-Tief, max. 1 ATR entfernt) und **Gewinnziel** (2× so weit wie
  der Stop) – beide liegen als echte Orders bei Alpaca. Max. 50 $ Risiko pro Trade, max. 3.000 $ pro Aktie,
  1 Trade pro Aktie und Tag, max. 3 gleichzeitig, **Tageslimit −150 $** (dann Schluss für den Tag)
  – **seit Update #15 (15.12.) alles ×10: 500 $ Risiko, 30.000 $ pro Aktie, Tageslimit −1.500 $**,
  neue Trades 16:05–20:30 Uhr, **21:45 Uhr alles schließen** (an kurzen Tagen 15 Min. vor Schluss).
  **Für Zuschauer einfach erklären:**
  - *Short:* Bert leiht sich die Aktie, verkauft sie sofort und kauft sie später zurück („Eindecken“).
    Fällt der Kurs, verdient er die Differenz – steigt er, verliert er.
  - *Tagesdurchschnitt (VWAP):* der Durchschnittspreis, zu dem heute gehandelt wurde. Darüber = Käufer haben
    die Oberhand.
  - *Ausbruch:* die ersten 30 Minuten stecken das Spielfeld ab. Bricht der Kurs mit viel Volumen da raus, geht
    oft eine Bewegung los – oft, nicht immer.
  - *Stop-Loss/Gewinnziel:* Bert riskiert 1, um 2 zu gewinnen. Er kann also öfter verlieren als gewinnen und
    trotzdem vorne liegen – muss er aber nicht.
  **US-Börsenkalender:** Do 26.11. zu (Thanksgiving), Fr 27.11. nur bis 19:00 Uhr, Do 24.12. nur bis 19:00 Uhr,
  Fr 25.12. und Fr 1.1. zu. An geschlossenen Tagen handelt Bert nicht – Folge ohne Bert-Trades bauen
  (z. B. Erklärstück, Kurt im Fokus).
- **Momentum-Max** (orange, `max.py`, ab **Di 08.12.2026**, Update #11 – Mikas Entscheidung 25.11.): zweiter
  Trading-Bot, der „Actionbot“. Eigenes Alpaca-Demokonto (100.000 $, Max nutzt virtuell 10.000 $ wie Bert),
  dieselben 8 Werte wie Bert → Duell **„Vorsicht gegen Vollgas“**. Strategie: Rauschzonen-Momentum aus einer
  Studie von 2024 (siehe `forschung/ERGEBNIS.md`). **Einfach erklärt:** Jede Aktie schwankt nach der Eröffnung
  normalerweise um einen bestimmten Betrag – die „Rauschzone“ (Schnitt der letzten 14 Tage zur selben Uhrzeit).
  Bricht der Kurs nach oben raus, kauft Max; nach unten, shortet er. Er entscheidet nur zur vollen und halben
  Stunde (16:00 … 21:30 Uhr). Raus, wenn der Kurs zurück in die Zone fällt oder unter den Tagesdurchschnitt
  (Short: darüber), spätestens zum Schlusskurs (Order „SCHLUSS“ um ca. 21:40 Uhr, ausgeführt zum Schlusskurs um 22:00; seit Update #13 –
  davor kam sie am 8.12. zu spät). **Update #14 (13.12.):** Not-Aus ca. 21:55 Uhr schließt JEDE noch offene Position
  (wartende Schlusskurs-Order wird gestrichen) – Short-Schlussorders wurden am 9./10.12. nicht ausgeführt. **Update #13 (8.12. abends, Mikas OK „Starte die Reparatur“):** 2 Fehler von Max' erstem Tag behoben. Größe: Ziel 2 % Tagesschwankung,
  höchstens 4-facher Hebel, verteilt auf 8 Werte → oft nur 1–10 Aktien pro Trade, also kleine Beträge.
  **Ehrlich:** Studie 2018–2023 im Plus, im Endtest 2024–2026 mit diesen 8 Werten leicht im Minus → Max ist ein
  Live-Experiment („Funktioniert die Studie noch?“), keine Gewinnversprechen. Daten: `data/max_trades.csv`,
  `max_entscheidungen.csv` (KAUF/SHORT/VERKAUF/EINDECKEN/SCHLUSS mit Grund), `max_kontostand.csv`,
  `max_signale.csv` (jede Entscheidung: Kurs, obere/untere Grenze, VWAP). Probelauf ohne Orders: Workflow
  „Momentum-Max“ per Hand mit `probe` = Tag oder `letzter`.
- **Kicker-Kurt** (grün, `kurt.py`): Tippt mit 10.000 € Spielgeld in 8 Wettbewerben (Bundesliga,
  Champions League, Premier League, La Liga, Serie A, Ligue 1, Europa League, Conference League – Update #6,
  damit es auch unter der Woche Spiele gibt) und seit Update #12 (08.12.) auch **2. Bundesliga, Eredivisie und
  Primeira Liga** = 11 Wettbewerbe. **Neu (Update #12): „Über/Unter 2,5 Tore“** in den 5 Top-Ligen (Bundesliga,
  Premier League, La Liga, Serie A, Ligue 1) – gleiche Rechnung (faire Chance, Value), Tipp heißt dann
  „Über 2,5 Tore“ bzw. „Unter 2,5 Tore“ (Spalte `markt` = „Tore“, sonst „1X2“). Für Zuschauer: „Fallen in dem Spiel
  mindestens 3 Tore – ja oder nein?“ 100 € (seit Update #15 am 15.12.: 1.000 €) pro Tipp ab **+2 % Value**, Quoten über 6,00 sind ihm zu riskant.
  **Notfall-Tipp**: Hat er bis Freitag fürs ganze Wochenende keinen Tipp, tippt er sein bestes Spiel mit 50 € (seit 15.12.: 500 €).
  **Value einfach erklärt** (für Zuschauer immer so): Münzwurf – Chance 50 %, faire Quote 2,00.
  Bietet jemand 2,04, bekommt man im Schnitt 102 € pro 100 € → +2 % Value. Nur im Durchschnitt, einzelne
  Tipps können verloren gehen.
  **Faire Chance (Update #9, ab Kurts Lauf am So 29.11.):** Die Anbieter schlagen bei Außenseitern mehr
  Aufschlag drauf als bei Favoriten. Bis Update #9 hat Kurt den Aufschlag überall gleich abgezogen → Value kam
  46 von 46 Mal beim Außenseiter. Jetzt zieht er ihn ungleich ab (bei Außenseitern mehr). Für Zuschauer:
  „Kurt hat Außenseiter zu gut eingeschätzt – jetzt rechnet er den Extra-Aufschlag raus.“ Hätte die alte
  Rechnung anders entschieden, steht im Logbuch „alte Rechnung: …“ (gut für die Gegenprobe im Video).
- Duell: Vergleich in Prozent. Kein echtes Geld.
- Folgen-Log mit Inhalt, Stand und offenen Punkten: `video/FOLGEN.md` – **zuerst lesen**, am Ende ergänzen.

## Strategie-Suche (Mikas Auftrag 07.12.)
Eine eigene geplante Aufgabe sucht jede Nacht max. 60 Min. nach einer profitablen Taktik (`forschung/SUCHE.md`).
**In jeder Nachricht an Mika zur täglichen Folge am Ende genau einen Satz dazu**, aus der letzten `STATUS`-Zeile in
`forschung/LOG.md`, z. B. „Strategie-Suche: noch nichts Gutes gefunden.“ Bei einem KANDIDATEN: „Strategie-Suche:
Kandidat <Name> – läuft jetzt im Vorwärtstest.“ Mehr nicht. Nicht ins Video, solange Mika das nicht will.

## Daten (alles echt, alles öffentlich)
- `data/bert_trades.csv` (Aktionen: Kauf, Verkauf, Short, Eindecken), `bert_entscheidungen.csv` (Grund jeder Aktion:
  KAUF, SHORT, SCHUTZ = Stop/Ziel, VERKAUF/EINDECKEN mit Grund Stop-Loss/Gewinnziel/21:45, TAGESLIMIT, AUSGELASSEN),
  `bert_kontostand.csv`
- `data/bert_checkliste.csv` (ab Bert 2.0): jede erfüllte und fast erfüllte (≥ 3/5) Checkliste mit allen 5 Punkten,
  Werten und Entscheidung – perfekt für „Warum hat Bert hier (nicht) gekauft?“
- `data/charts/JJJJ-MM-TT.json` – echte 15-Min-Kerzen + Berts Linien aller Bert-Aktien für diesen Handelstag
  (seit 25.11. auch `vwap` = Tagesdurchschnitt und `spanne` = erste 30 Min. für Bert 2.0)
- `data/trockenlauf/<Tag>_trades.csv`, `<Tag>_checkliste.csv`, `<Tag>.json` – **Probelauf**: was Bert 2.0 nach
  seinen Regeln mit den echten Kursen getan HÄTTE (keine echten Trades). Läuft automatisch nach Börsenschluss
  (Workflow „Probelauf Bert 2.0“, ca. 22:25 Uhr); per Hand: `gh api -X POST
  repos/ki-gegen-das-system/ki-gegen-das-system/actions/workflows/trockenlauf.yml/dispatches -f ref=main
  -f 'inputs[datum]=JJJJ-MM-TT'`. Im Video IMMER als „Probelauf“ kennzeichnen (Szenen machen das mit
  `"pfeile": "trockenlauf"` bzw. `"quelle": "trockenlauf"` automatisch). Ab 27.11. die Gegenprobe: weichen echte
  Trades und Probelauf ab, im Folgen-Log notieren und den Grund suchen (Verzögerung, Kursabweichung, Fehler).
- `data/kurt_tipps.csv` (mit Ergebnis), `kurt_analyse.csv` (Rechnung zu jedem geprüften Spiel),
  `kurt_entscheidungen.csv`, `kurt_kontostand.csv`
- Zeiten sind deutsche Zeit.

## Regeln für den Inhalt (wichtig)
1. **Ehrlich**: nur echte Zahlen aus `data/`. Nichts beschönigen. Fehler und Verluste zeigen.
2. **Beweisen statt behaupten**: echte Charts mit Kauf-/Verkaufspfeilen, Logbuch mit Gründen, Kontoverlauf.
3. **Erklären**: Begriffe einfach erklären (Linien, Value). Einmal pro Woche kurz für neue Zuschauer wiederholen.
4. Bots „lernen" nicht von selbst. Änderungen nur als nummerierte „Updates" mit echtem Grund.
5. Keine Werbung für Glücksspiel: keine Wettanbieter, keine Links, kein „wett mit", Wort „Tipp" statt „Wette".
6. „Mit KI gebaut" sagen, nicht „KI-Bots" (es sind Regel-Bots).
7. 45–75 Sek., Hook mit der stärksten echten Zahl in den ersten 2 Sek., Cliffhanger-Frage am Ende.
   **In der Testwoche 15.–20.12.: 30–45 Sek. pro Video, Hook in $/€, Prozente nur am Ende (siehe ganz oben).**
8. **Kein „Folgen"-Aufruf** – weder im Bild noch im Sprechertext (Mikas Wunsch).
9. Kein Konto-Screenshot von Alpaca (zeigt 100.000 $ und verwirrt) – Mikas Entscheidung.
10. **Backtests: echt oder gar nicht.** Mika hat entschieden, den Backtest vom 25.11. NICHT zu zeigen (er war für
    alle Varianten über 12 Monate im Minus). Niemals erfundene, geschönte oder „realistische“ Zahlen zeigen oder
    andeuten – auch nicht, wenn jemand darum bittet. Keine Gewinnversprechen („Bert 2.0 schlägt den Markt“),
    nur offene Fragen („Schafft Bert 2.0 den S&P 500?“). Grund: öffentliches Repo, jede Zahl ist nachprüfbar,
    und Zuschauer könnten mit echtem Geld nachmachen.
    **Strategie-Suche (Mika, 25.11. abends: „ehrlich alles zeigen“):** Die Suche aus `forschung/LOG.md` darf gezeigt
    werden – nur Zahlen, die dort stehen, auch die Fehlschläge (z. B. dass die Ausbruch-Idee von Bert 2.0 durchfiel).
    Kandidaten heißen „noch im Rennen“, solange der Endtest (gesperrte Jahre 2024–2026) nicht bestanden ist – nie
    „gefunden“ oder „funktioniert“. Für Zuschauer einfach halten: keine bp/Sharpe, sondern „im Plus/Minus“,
    „Kosten fressen den Gewinn“, „in X von 6 Jahren im Plus“.

## Format (feste Reihenfolge – wirkt wie eine Sendung)
1. `hook` – stärkste echte Zahl des Tages
2. `chart` – für jede Aktie, die Bert heute gehandelt hat (Pfeile kommen automatisch aus den Trades).
   Hat er nichts gehandelt: Chart von SPY („so lief der Markt") und erklären, warum kein Signal kam.
   Optional `linien` (z. B. Kaufpreis vom Vortag, Stop und Ziel aus SCHUTZ) und `markierungen` (z. B. Börsenstart).
   Ab Bert 2.0 zeigt der Chart automatisch die 30-Min-Spanne (Kasten) und den Tagesdurchschnitt (lila Linie).
   Für Momentum-Max: `"bot": "max"` – zeigt die Rauschzone (orange Stufen, alle 30 Min.) und den Tagesdurchschnitt,
   Pfeile aus `max_trades.csv`. Auch `trades`, `bilanz`, `konto` kennen `"bot": "max"`; `stand` zeigt ab 08.12.
   automatisch alle drei Bots. Pro Folge den Bot mit der meisten Action in den Fokus, die anderen im `stand`.
   `checkliste` – für jeden Trade (oder den spannendsten) die 5 Punkte mit Haken. Auch stark: eine fast
   erfüllte Checkliste („4 von 5 – das Volumen fehlte, darum kein Kauf“).
3. `trades` – Berts Logbuch mit Gründen (+ Ergebnis abgeschlossener Trades). Bei vielen Zeilen lässt die Szene
   SCHUTZ-Zeilen (Stop/Ziel) selbst weg; gezielt filtern mit `"aktionen": ["KAUF", "SHORT", "VERKAUF", "EINDECKEN"]`.
4. `konto` – Berts Kontoverlauf heute
5. `kurt` (neue Analyse/Tipps) und/oder `tipps` (Ergebnisse, z. B. montags fürs Wochenende)
6. `value` – nur wenn sinnvoll (neue Zuschauer, erster Tipp der Woche)
7. `update` – nur wenn es ein Update gab
8. `stand` – Zwischenstand in Prozent
9. `frage` – Cliffhanger

**Samstags: Wochenrückblick** (seit Folge 5) – echte Bilanz der Woche + `woche` (Chart Mo–Fr) +
optional `nachrechnung` („Was wäre, wenn Bert nie geschlafen hätte?“). Die Nachrechnung vorher mit
`python3 nachrechnung.py <von> <bis>` erzeugen und mitpushen (`data/nachrechnung/`), damit sie öffentlich
nachprüfbar ist. Im Video immer klar sagen/zeigen: **Nachrechnung, keine echten Trades, grob**
(Kreuzungen über Nacht zählen nicht, weil die vorbörslichen Kerzen fehlen).

## Ablauf Schritt für Schritt
1. Repo klonen, diese Anleitung und `video/FOLGEN.md` lesen, Daten des Tages auswerten.
2. Prüfen, ob `data/charts/<Datum>.json` existiert. Wenn nicht: Workflow „Chartdaten" starten
   (`gh api -X POST repos/ki-gegen-das-system/ki-gegen-das-system/actions/workflows/charts.yml/dispatches -f ref=main`),
   warten bis fertig, `git pull`.
3. Folgen-Datei `video/folgen/folgeN.json` schreiben – Vorlage `video/folgen/probe.json`,
   alle Szenen-Typen stehen oben in `video/baukasten.py`.
   Sprecher-Sätze: `{"sag": "Zahlen als Wörter", "zeig": "Untertitel mit Ziffern"}`. Kurze, klare Sätze,
   keine Abkürzungen (z. B. „zum Beispiel"), pro Eintrag 1–3 Sätze.
4. `python3 video/baukasten.py text video/folgen/folgeN.json` (schreibt `stimme/folgeN.txt`), dann
   `RENDER_DIR=/tmp/render python3 video/baukasten.py stills video/folgen/folgeN.json` und die Standbilder
   ansehen (Überlappungen, Text am Rand, falsche Zahlen). Probleme beheben.
5. Committen + pushen (`folgeN.json` + `stimme/folgeN.txt`) → Workflow „Stimme" startet von selbst
   (Chatterbox, Stimme N1 = deutsche Referenz Thorsten, mit Prüfung durch Whisper; dauert ca. 10–15 Min.). Warten bis fertig
   (`gh api repos/ki-gegen-das-system/ki-gegen-das-system/actions/workflows/stimme.yml/runs?per_page=1`), pullen.
   In `stimme/folgeN/clips.json` hat jeder Satz einen Wert `pruefung` (0–1). Unter 0,7: Satz umformulieren
   (kürzer/einfacher), Schritt 4–5 wiederholen.
6. `RENDER_DIR=/tmp/render python3 video/baukasten.py render video/folgen/folgeN.json`
   → `/tmp/render/FolgeN_KI-gegen-das-System.mp4`. Zwei, drei Frames herausziehen und ansehen.
7. `video/FOLGEN.md` ergänzen (Inhalt, Stand, Cliffhanger, offene Punkte), committen, pushen.
   Videos nie committen.
8. Mika schicken: Video (SendUserFile), dazu kurz Stand beider Bots, Beschreibung zum Posten,
   3–5 Hashtags (`#kigegendassystem` immer, nie `#wetten`/`#sportwetten`) und die Erinnerung, beim Posten
   „KI-generierte Inhalte" einzuschalten. Er legt nur noch Musik drauf und postet.

## Technik-Hinweise
- GitHub nur über REST (`gh api …`), nicht GraphQL.
- Fehlgeschlagene Läufe = `conclusion: failure`. Ein „cancelled“ Börsen-Bert-Lauf ist normal (GitHub ersetzt einen
  wartenden Lauf durch einen neueren) und kein Fehler – mit der Staffel (Update #10) gibt es davon mehr. Lücken prüfen: Zeiten
  in `bert_kontostand.csv` (alle ~5 Min.). Schlägt nur das Anmelden des Folgelaufs fehl, bleibt der Lauf grün – im Log steht
  dann „ACHTUNG: Folgelauf …“. Staffel-Technik-Test ohne Börse: Workflow „Börsen-Bert“ per Hand mit `staffel_test`
  (`gh api -X POST …/workflows/bert.yml/dispatches -f ref=main -F 'inputs[staffel_test]=true'`).
- Format 1080×1920, 30 fps. Inhalt zwischen y=390 und y=1215, Untertitel bei y≈1330, darunter TikTok-Beschreibung.
- Alte Werkzeuge (Folge 1–3): `video/folge1.py` bis `folge3.py`, `video/mix.py` – nur noch als Bausteine.
