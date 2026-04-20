import tkinter as tk
from tkinter import messagebox
import random

# -----------------------------
# Konfiguration
# -----------------------------
FRAGEN_PRO_LEVEL = 10
PUNKTE_RICHTIG = 10
PUNKTE_FALSCH = 5
MAX_LEVEL = 100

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


def zahlenbereich_fuer_level(level):
    if level <= 10:
        return 0, 10
    elif level <= 30:
        return 0, 20
    elif level <= 60:
        return 0, 50
    else:
        return 0, 100


def operationen_fuer_level(level):
    if level <= 10:
        return ["+"]
    elif level <= 30:
        return ["+", "-"]
    else:
        return ["+", "-", "*"]


def frage_erzeugen(level):
    low, high = zahlenbereich_fuer_level(level)
    ops = operationen_fuer_level(level)
    op = random.choice(ops)
    a = random.randint(low, high)
    b = random.randint(low, high)

    if op == "-" and a < b:
        a, b = b, a

    if op == "+":
        korrekt = a + b
    elif op == "-":
        korrekt = a - b
    else:
        korrekt = a * b

    frage_text = f"{a} {op} {b} = ?"
    return frage_text, korrekt


def preis_fuer_level(level):
    if level in MILESTONE_PREISE:
        return MILESTONE_PREIZE[level]
    return "Coole Mathe-Sticker"


class MatheQuestGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Mathe-Quest")
        self.root.geometry("500x350")

        self.level = 1
        self.frage_nummer = 0
        self.gesamt_punkte = 0
        self.level_punkte = 0
        self.korrekte_antwort = None

        self.baue_ui()
        self.neues_level()

    def baue_ui(self):
        # Oben: Level- und Punkteanzeige
        top_frame = tk.Frame(self.root)
        top_frame.pack(pady=10)

        self.level_label = tk.Label(top_frame, text="Level: 1", font=("Arial", 14))
        self.level_label.pack(side=tk.LEFT, padx=10)

        self.fragen_label = tk.Label(top_frame, text="Frage: 0/10", font=("Arial", 14))
        self.fragen_label.pack(side=tk.LEFT, padx=10)

        self.punkte_label = tk.Label(top_frame, text="Punkte: 0 (Level: 0)", font=("Arial", 14))
        self.punkte_label.pack(side=tk.LEFT, padx=10)

        # Frage
        self.frage_label = tk.Label(self.root, text="", font=("Arial", 24))
        self.frage_label.pack(pady=20)

        # Eingabe
        entry_frame = tk.Frame(self.root)
        entry_frame.pack(pady=10)

        tk.Label(entry_frame, text="Deine Antwort:", font=("Arial", 14)).pack(side=tk.LEFT, padx=5)

        self.antwort_entry = tk.Entry(entry_frame, font=("Arial", 16), width=8)
        self.antwort_entry.pack(side=tk.LEFT, padx=5)
        self.antwort_entry.bind("<Return>", lambda event: self.pruefe_antwort())

        # Buttons
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)

        self.pruefen_button = tk.Button(button_frame, text="Antwort prüfen", font=("Arial", 14),
                                        command=self.pruefe_antwort)
        self.pruefen_button.pack(side=tk.LEFT, padx=5)

        self.nachstes_level_button = tk.Button(button_frame, text="Nächstes Level", font=("Arial", 14),
                                               state=tk.DISABLED, command=self.naechstes_level)
        self.nachstes_level_button.pack(side=tk.LEFT, padx=5)

        # Feedback
        self.feedback_label = tk.Label(self.root, text="", font=("Arial", 14))
        self.feedback_label.pack(pady=10)

        # Beenden
        self.beenden_button = tk.Button(self.root, text="Beenden", font=("Arial", 12),
                                        command=self.root.destroy)
        self.beenden_button.pack(pady=10)

    def aktualisiere_anzeigen(self):
        self.level_label.config(text=f"Level: {self.level}")
        self.fragen_label.config(text=f"Frage: {self.frage_nummer}/{FRAGEN_PRO_LEVEL}")
        self.punkte_label.config(
            text=f"Punkte: {self.gesamt_punkte} (Level: {self.level_punkte})"
        )

    def neue_frage(self):
        self.frage_nummer += 1
        if self.frage_nummer > FRAGEN_PRO_LEVEL:
            self.beende_level()
            return

        frage_text, korrekt = frage_erzeugen(self.level)
        self.korrekte_antwort = korrekt
        self.frage_label.config(text=frage_text)
        self.feedback_label.config(text="")
        self.antwort_entry.delete(0, tk.END)
        self.antwort_entry.focus()
        self.aktualisiere_anzeigen()

    def pruefe_antwort(self):
        text = self.antwort_entry.get().strip()
        if not text:
            self.feedback_label.config(text="Bitte gib eine Zahl ein.", fg="red")
            return

        if not text.lstrip("-").isdigit():
            self.feedback_label.config(text="Nur ganze Zahlen sind erlaubt.", fg="red")
            return

        antwort = int(text)

        if antwort == self.korrekte_antwort:
            self.gesamt_punkte += PUNKTE_RICHTIG
            self.level_punkte += PUNKTE_RICHTIG
            self.feedback_label.config(text="Super! Das ist richtig.", fg="green")
        else:
            self.gesamt_punkte = max(0, self.gesamt_punkte - PUNKTE_FALSCH)
            self.level_punkte = max(0, self.level_punkte - PUNKTE_FALSCH)
            self.feedback_label.config(
                text=f"Leider falsch. Richtige Antwort: {self.korrekte_antwort}", fg="red"
            )

        self.aktualisiere_anzeigen()
        self.root.after(800, self.neue_frage)

    def beende_level(self):
        # Level fertig
        preis = MILESTONE_PREISE.get(self.level, "Coole Mathe-Sticker")

        if self.level in MILESTONE_PREISE:
            titel = "Große Belohnung!"
            text = (
                f"Du hast Level {self.level} geschafft!\n"
                f"Level-Punkte: {self.level_punkte}\n"
                f"Gesamtpunkte: {self.gesamt_punkte}\n\n"
                f"Du erhältst: {preis}"
            )
        else:
            titel = "Level geschafft!"
            text = (
                f"Du hast Level {self.level} geschafft!\n"
                f"Level-Punkte: {self.level_punkte}\n"
                f"Gesamtpunkte: {self.gesamt_punkte}\n\n"
                f"Belohnung: {preis}"
            )

        messagebox.showinfo(titel, text)

        if self.level >= MAX_LEVEL:
            messagebox.showinfo("Spielende", "Du hast das höchste Level erreicht. Großartig!")
            self.pruefen_button.config(state=tk.DISABLED)
            self.nachstes_level_button.config(state=tk.DISABLED)
            return

        self.pruefen_button.config(state=tk.DISABLED)
        self.nachstes_level_button.config(state=tk.NORMAL)
        self.frage_label.config(text="Level beendet")

    def neues_level(self):
        self.frage_nummer = 0
        self.level_punkte = 0
        self.pruefen_button.config(state=tk.NORMAL)
        self.nachstes_level_button.config(state=tk.DISABLED)
        self.neue_frage()

    def naechstes_level(self):
        self.level += 1
        self.neues_level()


if __name__ == "__main__":
    root = tk.Tk()
    app = MatheQuestGUI(root)
    root.mainloop()
