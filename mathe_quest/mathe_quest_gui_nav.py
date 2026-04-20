import tkinter as tk
from tkinter import messagebox
import random
import json
import os

FRAGEN_PRO_LEVEL = 10
PUNKTE_RICHTIG = 10
PUNKTE_FALSCH = 5
MAX_LEVEL = 100
SAVE_FILE = "mathe_quest_save.json"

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

# ---------- Aufgabenkonfiguration (2.–3. Klasse) ----------

def zahlenbereich_fuer_level(level):
    # 2.–3. Klasse typische Bereiche
    # Level 1–10: 0–20
    # Level 11–30: 0–50
    # Level 31–60: 0–100
    # Level 61–100: 0–200
    if level <= 10:
        return 0, 20
    elif level <= 30:
        return 0, 50
    elif level <= 60:
        return 0, 100
    else:
        return 0, 200


def operationen_fuer_level(level):
    # Nur Addition und Subtraktion für 2.–3. Klasse
    return ["+", "-"]


def frage_erzeugen(level):
    low, high = zahlenbereich_fuer_level(level)
    ops = operationen_fuer_level(level)
    op = random.choice(ops)

    a = random.randint(low, high)
    b = random.randint(low, high)

    # Subtraktion ohne negative Ergebnisse
    if op == "-" and a < b:
        a, b = b, a

    if op == "+":
        korrekt = a + b
    else:
        korrekt = a - b

    frage_text = f"{a} {op} {b} = ?"
    return frage_text, korrekt


class MatheQuestGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Mathe-Quest")
        self.root.geometry("700x480")

        self.level = 1
        self.gesamt_punkte = 0
        self.level_punkte = 0
        self.fragen = []
        self.aktuelle_index = 0
        self.frage_buttons = []

        self.baue_ui()
        self.root.protocol("WM_DELETE_WINDOW", self.beenden_mit_speichern)

        # Startdialog
        self.zeige_startfenster()

    # ---------- Save/Load ----------

    def speichere_spiel(self):
        daten = {
            "level": self.level,
            "gesamt_punkte": self.gesamt_punkte,
            "level_punkte": self.level_punkte,
            "aktuelle_index": self.aktuelle_index,
            "fragen": self.fragen,
        }
        try:
            with open(SAVE_FILE, "w", encoding="utf-8") as f:
                json.dump(daten, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print("Fehler beim Speichern:", e)

    def lade_spiel(self):
        if not os.path.exists(SAVE_FILE):
            return False
        try:
            with open(SAVE_FILE, "r", encoding="utf-8") as f:
                daten = json.load(f)
            self.level = daten.get("level", 1)
            self.gesamt_punkte = daten.get("gesamt_punkte", 0)
            self.level_punkte = daten.get("level_punkte", 0)
            self.aktuelle_index = daten.get("aktuelle_index", 0)
            self.fragen = daten.get("fragen", [])
            if not self.fragen or len(self.fragen) != FRAGEN_PRO_LEVEL:
                return False
            self.lade_aktuelle_frage()
            return True
        except Exception as e:
            print("Fehler beim Laden:", e)
            return False

    # ---------- Start-Fenster ----------

    def zeige_startfenster(self):
        self.start_win = tk.Toplevel(self.root)
        self.start_win.title("Mathe-Quest starten")
        self.start_win.geometry("300x180")
        self.start_win.grab_set()  # blockiert Eingaben im Hauptfenster

        label = tk.Label(self.start_win, text="Mathe-Quest", font=("Arial", 18))
        label.pack(pady=10)

        info = tk.Label(
            self.start_win,
            text="Neues Spiel beginnen oder\nletzten Spielstand fortsetzen?",
            font=("Arial", 11)
        )
        info.pack(pady=5)

        btn_frame = tk.Frame(self.start_win)
        btn_frame.pack(pady=10)

        neu_btn = tk.Button(btn_frame, text="Neues Spiel", width=12,
                            command=self.start_neues_spiel)
        neu_btn.pack(side=tk.LEFT, padx=5)

        fort_btn = tk.Button(btn_frame, text="Fortsetzen", width=12,
                             command=self.start_fortsetzen)
        fort_btn.pack(side=tk.LEFT, padx=5)

        if not os.path.exists(SAVE_FILE):
            fort_btn.config(state=tk.DISABLED)

    def start_neues_spiel(self):
        if os.path.exists(SAVE_FILE):
            try:
                os.remove(SAVE_FILE)
            except Exception:
                pass
        self.level = 1
        self.gesamt_punkte = 0
        self.neues_level()
        self.start_win.destroy()
        self.antwort_entry.focus_set()

    def start_fortsetzen(self):
        ok = self.lade_spiel()
        if not ok:
            messagebox.showinfo(
                "Fehler",
                "Gespeicherter Stand konnte nicht geladen werden.\nEs wird ein neues Spiel gestartet."
            )
            self.level = 1
            self.gesamt_punkte = 0
            self.neues_level()
        self.start_win.destroy()
        self.antwort_entry.focus_set()

    # ---------- UI ----------

    def baue_ui(self):
        top_frame = tk.Frame(self.root)
        top_frame.pack(pady=10)

        self.level_label = tk.Label(top_frame, text="Level: 1", font=("Arial", 14))
        self.level_label.pack(side=tk.LEFT, padx=10)

        self.fragen_label = tk.Label(top_frame, text="Frage: 1/10", font=("Arial", 14))
        self.fragen_label.pack(side=tk.LEFT, padx=10)

        self.punkte_label = tk.Label(top_frame, text="Punkte: 0 (Level: 0)", font=("Arial", 14))
        self.punkte_label.pack(side=tk.LEFT, padx=10)

        overview_frame = tk.Frame(self.root)
        overview_frame.pack(pady=5)

        tk.Label(overview_frame, text="Fragenübersicht:", font=("Arial", 12)).pack(anchor="w")

        self.buttons_frame = tk.Frame(overview_frame)
        self.buttons_frame.pack()

        for i in range(FRAGEN_PRO_LEVEL):
            btn = tk.Button(
                self.buttons_frame,
                text=str(i + 1),
                width=3,
                command=lambda idx=i: self.gehe_zu_frage(idx),
                bg="#dddddd",
                activebackground="#bbbbbb"
            )
            btn.grid(row=0, column=i, padx=2, pady=2)
            self.frage_buttons.append(btn)

        self.frage_label = tk.Label(self.root, text="", font=("Arial", 24))
        self.frage_label.pack(pady=15)

        entry_frame = tk.Frame(self.root)
        entry_frame.pack(pady=10)

        tk.Label(entry_frame, text="Deine Antwort:", font=("Arial", 14)).pack(side=tk.LEFT, padx=5)

        self.antwort_entry = tk.Entry(entry_frame, font=("Arial", 16), width=8)
        self.antwort_entry.pack(side=tk.LEFT, padx=5)
        self.antwort_entry.bind("<Return>", lambda event: self.speichere_antwort())

        nav_frame = tk.Frame(self.root)
        nav_frame.pack(pady=5)

        self.zurueck_button = tk.Button(nav_frame, text="← Zurück", font=("Arial", 12),
                                        command=self.zurueck_frage)
        self.zurueck_button.pack(side=tk.LEFT, padx=5)

        self.weiter_button = tk.Button(nav_frame, text="Weiter →", font=("Arial", 12),
                                       command=self.weiter_frage)
        self.weiter_button.pack(side=tk.LEFT, padx=5)

        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)

        self.speichern_button = tk.Button(button_frame, text="Antwort speichern", font=("Arial", 12),
                                          command=self.speichere_antwort)
        self.speichern_button.pack(side=tk.LEFT, padx=5)

        self.werten_button = tk.Button(button_frame, text="Frage werten", font=("Arial", 12),
                                       command=self.werte_frage)
        self.werten_button.pack(side=tk.LEFT, padx=5)

        self.nachstes_level_button = tk.Button(button_frame, text="Level abschließen", font=("Arial", 12),
                                               command=self.beende_level)
        self.nachstes_level_button.pack(side=tk.LEFT, padx=5)

        self.feedback_label = tk.Label(self.root, text="", font=("Arial", 12))
        self.feedback_label.pack(pady=10)

        self.beenden_button = tk.Button(self.root, text="Beenden", font=("Arial", 11),
                                        command=self.beenden_mit_speichern)
        self.beenden_button.pack(pady=5)

    # ---------- Status ----------

    def aktualisiere_anzeigen(self):
        self.level_label.config(text=f"Level: {self.level}")
        self.fragen_label.config(
            text=f"Frage: {self.aktuelle_index + 1}/{FRAGEN_PRO_LEVEL}"
        )
        self.punkte_label.config(
            text=f"Punkte: {self.gesamt_punkte} (Level: {self.level_punkte})"
        )

    def update_frage_button_farben(self):
        for i, frage in enumerate(self.fragen):
            if frage["scored"]:
                if frage["answer"] == frage["correct"]:
                    color = "#88ff88"
                else:
                    color = "#ff8888"
            else:
                if frage["answer"] is None:
                    color = "#dddddd"
                else:
                    color = "#fff5aa"

            self.frage_buttons[i].config(bg=color)

            if i == self.aktuelle_index:
                self.frage_buttons[i].config(relief=tk.SUNKEN)
            else:
                self.frage_buttons[i].config(relief=tk.RAISED)

    def lade_aktuelle_frage(self):
        if not self.fragen:
            return
        frage = self.fragen[self.aktuelle_index]
        self.frage_label.config(text=frage["text"])

        self.antwort_entry.delete(0, tk.END)
        if frage["answer"] is not None:
            self.antwort_entry.insert(0, str(frage["answer"]))

        if frage["scored"]:
            self.feedback_label.config(
                text="Diese Frage wurde bereits gewertet.", fg="blue"
            )
        else:
            self.feedback_label.config(text="", fg="black")

        self.aktualisiere_anzeigen()
        self.update_frage_button_farben()

    # ---------- Navigation ----------

    def neues_level(self):
        self.level_punkte = 0
        self.fragen = []
        for _ in range(FRAGEN_PRO_LEVEL):
            text, korrekt = frage_erzeugen(self.level)
            self.fragen.append({
                "text": text,
                "correct": korrekt,
                "answer": None,
                "scored": False
            })
        self.aktuelle_index = 0
        self.lade_aktuelle_frage()

    def gehe_zu_frage(self, idx):
        if 0 <= idx < FRAGEN_PRO_LEVEL:
            self.aktuelle_index = idx
            self.lade_aktuelle_frage()

    def zurueck_frage(self):
        if self.aktuelle_index > 0:
            self.aktuelle_index -= 1
            self.lade_aktuelle_frage()

    def weiter_frage(self):
        if self.aktuelle_index < FRAGEN_PRO_LEVEL - 1:
            self.aktuelle_index += 1
            self.lade_aktuelle_frage()

    # ---------- Antworten & Wertung ----------

    def speichere_antwort(self):
        text = self.antwort_entry.get().strip()
        frage = self.fragen[self.aktuelle_index]

        if not text:
            frage["answer"] = None
            self.feedback_label.config(text="Antwort geleert.", fg="black")
            self.update_frage_button_farben()
            self.speichere_spiel()
            return

        if not text.lstrip("-").isdigit():
            self.feedback_label.config(text="Nur ganze Zahlen sind erlaubt.", fg="red")
            return

        frage["answer"] = int(text)
        self.feedback_label.config(text="Antwort gespeichert (noch nicht gewertet).", fg="green")
        self.update_frage_button_farben()
        self.speichere_spiel()

    def werte_frage(self):
        frage = self.fragen[self.aktuelle_index]

        if frage["scored"]:
            self.feedback_label.config(
                text="Diese Frage wurde schon gewertet.", fg="blue"
            )
            return

        if frage["answer"] is None:
            self.feedback_label.config(
                text="Bitte zuerst eine Antwort eingeben und speichern.", fg="red"
            )
            return

        if frage["answer"] == frage["correct"]:
            self.gesamt_punkte += PUNKTE_RICHTIG
            self.level_punkte += PUNKTE_RICHTIG
            self.feedback_label.config(text="Richtig gewertet! 👍", fg="green")
        else:
            self.gesamt_punkte = max(0, self.gesamt_punkte - PUNKTE_FALSCH)
            self.level_punkte = max(0, self.level_punkte - PUNKTE_FALSCH)
            self.feedback_label.config(
                text=f"Falsch gewertet. Richtige Antwort: {frage['correct']}", fg="red"
            )

        frage["scored"] = True
        self.aktualisiere_anzeigen()
        self.update_frage_button_farben()
        self.speichere_spiel()

    # ---------- Level-Ende & Beenden ----------

    def beende_level(self):
        ungewertet = [f for f in self.fragen if not f["scored"]]
        if ungewertet:
            if not messagebox.askyesno(
                "Level abschließen?",
                "Es sind noch nicht alle Fragen gewertet.\n"
                "Willst du das Level trotzdem abschließen?"
            ):
                return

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
            self.speichere_spiel()
            self.root.destroy()
            return

        if messagebox.askyesno("Nächstes Level?", "Möchtest du zum nächsten Level wechseln?"):
            self.level += 1
            self.neues_level()
            self.speichere_spiel()
        else:
            self.speichere_spiel()

    def beenden_mit_speichern(self):
        self.speichere_spiel()
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = MatheQuestGUI(root)
    root.mainloop()