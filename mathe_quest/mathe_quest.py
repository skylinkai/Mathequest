import random

# -----------------------------
# Konfiguration
# -----------------------------
FRAGEN_PRO_LEVEL = 10
PUNKTE_RICHTIG = 10
PUNKTE_FALSCH = 5
MAX_LEVEL = 100

# Belohnungen für besondere Levels
MILESTONE_PREISE = {
    10: "Bronzener Mathe-Stern",
    20: "Silberner Mathe-Stern",
    30: "Goldener Mathe-Stern",
    40: "Platin-Mathe-Stern",
    50: "Diamant-Mathe-Stern",
    60: "Mathe-Zauberumhang",
    70: "Mathe-Helden-Schild",
    80: "Mathe-Legenden-Krone",
    90: "Galaktische Mathe-Medaille",
    100: "Ultimativer Mathe-Champion-Pokal"
}

# -----------------------------
# Hilfsfunktionen
# -----------------------------
def zahlenbereich_fuer_level(level):
    """
    Zahlengrößen steigen mit dem Level.
    Level 1–10: 0–10
    11–30: 0–20
    31–60: 0–50
    61–100: 0–100
    """
    if level <= 10:
        return 0, 10
    elif level <= 30:
        return 0, 20
    elif level <= 60:
        return 0, 50
    else:
        return 0, 100


def operationen_fuer_level(level):
    """
    Niedrige Levels: +, -
    Höhere Levels: +, -, ×
    (keine Division, damit es einfach bleibt).
    """
    if level <= 10:
        return ["+"]
    elif level <= 30:
        return ["+", "-"]
    else:
        return ["+", "-", "*"]


def frage_erzeugen(level):
    """Erzeugt eine Mathefrage passend zum Level."""
    low, high = zahlenbereich_fuer_level(level)
    ops = operationen_fuer_level(level)
    op = random.choice(ops)
    a = random.randint(low, high)
    b = random.randint(low, high)

    # Negative Ergebnisse möglichst vermeiden
    if op == "-" and a < b:
        a, b = b, a

    if op == "+":
        korrekt = a + b
    elif op == "-":
        korrekt = a - b
    elif op == "*":
        korrekt = a * b
    else:
        korrekt = a + b  # sollte nicht vorkommen

    frage_text = f"{a} {op} {b} = "
    return frage_text, korrekt


def frage_int(eingabe_text):
    """Fragt eine ganze Zahl ab, wiederholt bis gültig."""
    while True:
        nutzer_eingabe = input(eingabe_text)
        if nutzer_eingabe.lower().strip() in ["quit", "exit", "ende", "stop"]:
            return None
        try:
            return int(nutzer_eingabe)
        except ValueError:
            print("Bitte gib eine ganze Zahl ein (oder 'quit' zum Beenden).")


def preis_fuer_level(level):
    """Gibt die Belohnung für ein Level zurück."""
    if level in MILESTONE_PREISE:
        return MILESTONE_PREISE[level]
    return "Coole Mathe-Sticker"


def level_spielen(level, gesamt_punkte):
    """Spielt ein Level und gibt den aktualisierten Punktestand zurück."""
    print("\n" + "=" * 40)
    print(f"Level {level}")
    print("=" * 40)
    print(f"Du bekommst {FRAGEN_PRO_LEVEL} Fragen.")
    print("Schreibe 'quit', um das Spiel zu beenden.\n")

    level_punkte = 0

    for q in range(1, FRAGEN_PRO_LEVEL + 1):
        frage_text, richtige_antwort = frage_erzeugen(level)
        print(f"Frage {q}/{FRAGEN_PRO_LEVEL}")
        nutzer_antwort = frage_int(frage_text)

        if nutzer_antwort is None:
            print("Du hast das Spiel beendet. Auf Wiedersehen!")
            return gesamt_punkte, True

        if nutzer_antwort == richtige_antwort:
            level_punkte += PUNKTE_RICHTIG
            gesamt_punkte += PUNKTE_RICHTIG
            print("Super! Das ist richtig.")
        else:
            level_punkte = max(0, level_punkte - PUNKTE_FALSCH)
            gesamt_punkte = max(0, gesamt_punkte - PUNKTE_FALSCH)
            print(f"Leider falsch. Die richtige Antwort war {richtige_antwort}.")

        print(f"Punkte in diesem Level: {level_punkte}")
        print(f"Gesamtpunkte: {gesamt_punkte}\n")

    # Level beendet
    print("-" * 40)
    print(f"Du hast Level {level} mit {level_punkte} Punkten beendet!")
    print(f"Dein Punktestand insgesamt: {gesamt_punkte} Punkte.")

    preis = preis_fuer_level(level)
    if level in MILESTONE_PREISE:
        print("\n*** GROSSE BELOHNUNG! ***")
        print(f"Du hast Level {level} erreicht und gewonnen: {preis}!")
    else:
        print(f"Du erhältst eine kleine Belohnung für dieses Level: {preis}.")

    print("-" * 40 + "\n")
    return gesamt_punkte, False


def main():
    print("=" * 50)
    print("WILLKOMMEN BEI MATHE-QUEST!")
    print("=" * 50)
    print("Übe einfache Matheaufgaben und gewinne tolle Preise!")
    print("Für Kinder von 5–10 Jahren mit leichter Addition, Subtraktion")
    print("und einfacher Multiplikation in höheren Levels.\n")
    print("Gib deine Antwort als Zahl ein oder 'quit', um zu beenden.\n")

    gesamt_punkte = 0
    level = 1

    while level <= MAX_LEVEL:
        gesamt_punkte, gestoppt = level_spielen(level, gesamt_punkte)
        if gestoppt:
            break

        if level == MAX_LEVEL:
            print("Du hast das letzte Level erreicht. Großartige Leistung!")
            break

        # Fragen, ob weitergespielt werden soll
        while True:
            weiter = input(f"Weiter zu Level {level + 1}? (j/n): ").strip().lower()
            if weiter in ["j", "ja"]:
                level += 1
                break
            elif weiter in ["n", "nein"]:
                print("Danke fürs Spielen von Mathe-Quest!")
                print(f"Dein Endstand: {gesamt_punkte} Punkte.")
                return
            else:
                print("Bitte antworte mit 'j' oder 'n'.")

    print("\nSpiel beendet!")
    print(f"Dein Endstand: {gesamt_punkte} Punkte.")
    print("Komm bald wieder und übe noch mehr Mathe!")


if __name__ == "__main__":
    main()