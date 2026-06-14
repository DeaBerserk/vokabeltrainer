"""
Vokabeltrainer
==============
Ein kleines Konsolen-Quiz, das Vokabeln abfragt und sich den Lernfortschritt merkt.

Starten:  python3 vokabeltrainer.py
"""

import json
import os
import random

DATEI = os.path.join(os.path.dirname(__file__), "vokabeln.json")

# Start-Vokabeln (Deutsch nach Englisch). Werden beim ersten Start angelegt.
STANDARD_VOKABELN = [
    {"frage": "Haus", "antwort": "house", "richtig": 0, "falsch": 0},
    {"frage": "Baum", "antwort": "tree", "richtig": 0, "falsch": 0},
    {"frage": "Computer", "antwort": "computer", "richtig": 0, "falsch": 0},
    {"frage": "Katze", "antwort": "cat", "richtig": 0, "falsch": 0},
    {"frage": "Wasser", "antwort": "water", "richtig": 0, "falsch": 0},
]


def lade_vokabeln():
    """Lädt die Vokabeln aus der JSON-Datei und legt sie beim ersten Mal an."""
    if not os.path.exists(DATEI):
        speichere_vokabeln(STANDARD_VOKABELN)
        return list(STANDARD_VOKABELN)
    with open(DATEI, "r", encoding="utf-8") as f:
        return json.load(f)


def speichere_vokabeln(vokabeln):
    """Speichert die Vokabeln samt Statistik zurück in die JSON-Datei."""
    with open(DATEI, "w", encoding="utf-8") as f:
        json.dump(vokabeln, f, ensure_ascii=False, indent=2)


def quiz(vokabeln):
    """Fragt alle Vokabeln in zufälliger Reihenfolge ab."""
    reihenfolge = list(vokabeln)
    random.shuffle(reihenfolge)

    punkte = 0
    for vokabel in reihenfolge:
        antwort = input(f"\n  Was heißt '{vokabel['frage']}' auf Englisch?  ").strip().lower()
        if antwort == vokabel["antwort"].lower():
            print("  Richtig!")
            vokabel["richtig"] += 1
            punkte += 1
        else:
            print(f"  Leider falsch. Richtig wäre: {vokabel['antwort']}")
            vokabel["falsch"] += 1

    print(f"\n  Ergebnis: {punkte} von {len(reihenfolge)} richtig.")
    speichere_vokabeln(vokabeln)


def statistik(vokabeln):
    """Zeigt für jede Vokabel, wie oft sie richtig oder falsch beantwortet wurde."""
    print("\n  Lernstatistik:")
    for v in vokabeln:
        gesamt = v["richtig"] + v["falsch"]
        quote = f"{(v['richtig'] / gesamt * 100):.0f}%" if gesamt else "-"
        print(f"   {v['frage']:<12} richtig: {v['richtig']}  falsch: {v['falsch']}  Quote: {quote}")


def neue_vokabel(vokabeln):
    """Lässt den Nutzer eine eigene Vokabel hinzufügen."""
    frage = input("  Deutsches Wort: ").strip()
    antwort = input("  Englisches Wort: ").strip()
    if frage and antwort:
        vokabeln.append({"frage": frage, "antwort": antwort, "richtig": 0, "falsch": 0})
        speichere_vokabeln(vokabeln)
        print("  Vokabel gespeichert.")
    else:
        print("  Abgebrochen, die Eingabe war leer.")


def main():
    print("=== Vokabeltrainer ===")
    vokabeln = lade_vokabeln()
    while True:
        print("\n  1) Quiz starten")
        print("  2) Statistik anzeigen")
        print("  3) Vokabel hinzufügen")
        print("  4) Beenden")
        auswahl = input("  Auswahl: ").strip()

        if auswahl == "1":
            quiz(vokabeln)
        elif auswahl == "2":
            statistik(vokabeln)
        elif auswahl == "3":
            neue_vokabel(vokabeln)
        elif auswahl == "4":
            print("  Viel Erfolg beim Lernen!")
            break
        else:
            print("  Bitte 1 bis 4 eingeben.")


if __name__ == "__main__":
    main()
