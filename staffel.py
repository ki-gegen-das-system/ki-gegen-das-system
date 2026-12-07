#!/usr/bin/env python3
"""
Staffellauf für Börsen-Bert – Update #10 (1.12., mit Mikas OK)
==============================================================
Problem: GitHub startet geplante Läufe nur „nach bestem Bemühen“. Am Di 1.12. kamen in der ganzen
Börsenzeit nur 3 Starts (statt alle 30 Min.) → Bert war erst um 16:13 Uhr wach und zweimal über
30 Minuten blind (17:35–18:22 und 19:45–20:23 Uhr). Update #8 (85 statt 70 Min.) reicht dafür nicht.

Lösung – an Berts Handelsregeln ändert sich NICHTS:
  anmelden – ganz am Anfang jedes Laufs: Ist die Börse offen (oder öffnet sie in den nächsten
             3 Std. 45 Min.), meldet der Lauf sofort seinen Nachfolger an. Der wartet in der
             Warteschlange „boersen-bert“, bis dieser Lauf fertig ist, und startet dann direkt.
             So reicht jeder Lauf den Staffelstab weiter – egal, ob GitHub den Zeitplan einhält.
             Nach Börsenschluss meldet niemand mehr an → die Staffel endet von selbst.
  warten   – Startet ein Lauf schon vor Börsenbeginn (der Zeitplan beginnt jetzt um 12:07 Uhr
             deutscher Zeit), schläft er bis 3 Min. vor den Start. Den Rest wartet Bert selbst (Update #4).
Der Zeitplan (alle 30 Min.) bleibt als Ersatz, falls die Staffel einmal reißt.

Technik-Test ohne Börse: Workflow „Börsen-Bert“ per Hand mit „staffel_test“ starten → meldet genau
einen Folgelauf an (der Folgelauf selbst meldet nach Börsenschluss niemanden mehr an).

Aufruf (nur im Workflow .github/workflows/bert.yml):  python3 staffel.py anmelden | warten
Nur Python-Standardbibliothek. Die Börsenuhr kommt von Alpaca (dieselbe Funktion wie in bert.py).
"""
import json
import os
import sys
import time
import urllib.error
import urllib.request

import bert

FENSTER_MIN = 225   # so früh vor Börsenbeginn darf ein Lauf schon anmelden und warten (3 Std. 45 Min.)
VORLAUF_MIN = 3     # so viele Minuten vor Börsenbeginn aufwachen
WORKFLOW = os.environ.get("STAFFEL_WORKFLOW", "bert.yml")   # Momentum-Max nutzt dieselbe Staffel (max.yml)


def naechsten_lauf_starten():
    """Meldet bei GitHub einen neuen Lauf von Börsen-Bert an (wie „Run workflow“ per Hand)."""
    repo = os.environ["GITHUB_REPOSITORY"]
    req = urllib.request.Request(
        f"https://api.github.com/repos/{repo}/actions/workflows/{WORKFLOW}/dispatches",
        data=json.dumps({"ref": "main"}).encode(), method="POST",
        headers={"Authorization": f"Bearer {os.environ['GH_TOKEN']}",
                 "Accept": "application/vnd.github+json",
                 "X-GitHub-Api-Version": "2022-11-28"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status


def anmelden():
    if os.environ.get("STAFFEL_TEST") == "true":
        print("Technik-Test: melde genau einen Folgelauf an (ohne Blick auf die Börsenuhr).")
        grund = "Technik-Test"
    else:
        m = bert.minuten_bis_boersenstart()
        if m is None:
            print("Börsenuhr nicht erreichbar – kein Folgelauf angemeldet (der Zeitplan springt ein).")
            return 0
        if m > FENSTER_MIN:
            print(f"Börse öffnet erst in {m / 60:.1f} Std. – kein Folgelauf nötig, die Staffel endet hier.")
            return 0
        grund = "Börse offen" if m <= 0 else f"Börse öffnet in {m:.0f} Min."
    try:
        naechsten_lauf_starten()
    except (urllib.error.URLError, KeyError) as e:
        print(f"ACHTUNG: Folgelauf konnte nicht angemeldet werden ({e}). Der Zeitplan springt ein.")
        return 1
    print(f"{grund} – nächster Lauf angemeldet. Er startet, sobald dieser Lauf fertig ist.")
    return 0


def warten():
    m = bert.minuten_bis_boersenstart()
    if m is None or m <= VORLAUF_MIN + 2 or m > FENSTER_MIN:
        return 0   # Börse offen, gleich offen oder noch lange zu – nichts zu tun
    schlaf = m - VORLAUF_MIN
    print(f"Börse öffnet in {m:.0f} Min. – Bert schläft {schlaf:.0f} Min. und ist "
          f"{VORLAUF_MIN} Min. vor dem Start wach.", flush=True)
    time.sleep(schlaf * 60)
    return 0


if __name__ == "__main__":
    befehle = {"anmelden": anmelden, "warten": warten}
    if len(sys.argv) != 2 or sys.argv[1] not in befehle:
        sys.exit("Aufruf: python3 staffel.py anmelden | warten")
    sys.exit(befehle[sys.argv[1]]())
