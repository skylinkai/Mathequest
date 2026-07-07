---German version---
Mathe-Quest
Ein Kommandozeilen-Spiel, mit dem Kinder (ca. 5–10 Jahre) spielerisch Kopfrechnen üben können — mit steigendem Schwierigkeitsgrad, Punktesystem und Belohnungen für erreichte Meilenstein-Level.
Features
100 Level mit stufenweise steigendem Schwierigkeitsgrad
Zahlenbereiche wachsen mit dem Level: 0–10 → 0–20 → 0–50 → 0–100
Rechenoperationen erweitern sich: Addition zuerst, dann Subtraktion, dann Multiplikation (keine Division — bleibt einfach für jüngere Kinder)
Punktesystem: +10 Punkte für richtige Antworten, −5 für falsche (nie unter 0)
Meilenstein-Belohnungen bei bestimmten Leveln (10, 20, 30 … 100), z. B. "Bronzener Mathe-Stern" bis "Ultimativer Mathe-Champion-Pokal"
Jederzeit mit `quit`, `exit`, `ende` oder `stop` beendbar
Eingabevalidierung — ungültige Eingaben werden abgefangen und erneut abgefragt
Voraussetzungen
Python 3.6 oder neuer
Keine externen Abhängigkeiten (nur Standardbibliothek)
Installation
```bash
git clone https://github.com/skylinkai/Mathequest.git
cd Mathequest
```
Verwendung
```bash
python mathe_quest.py
```
Beim Start wird nach einer Zahl gefragt, um jede Rechenaufgabe zu beantworten. Nach jedem Level (10 Fragen) kannst du entscheiden, ob du zum nächsten Level weitermachen möchtest.
Beispiel:
```
Level 1
Du bekommst 10 Fragen.
Schreibe 'quit', um das Spiel zu beenden.

Frage 1/10
3 + 5 = 8
Super! Das ist richtig.
Punkte in diesem Level: 10
Gesamtpunkte: 10
```
Wie die Level funktionieren
Level	Zahlenbereich	Operationen
1–10	0–10	+
11–30	0–20	+, −
31–60	0–50	+, −, ×
61–100	0–100	+, −, ×
Bei Subtraktionsaufgaben wird automatisch sichergestellt, dass das Ergebnis nicht negativ wird.
Belohnungen
Level	Belohnung
10	Bronzener Mathe-Stern
20	Silberner Mathe-Stern
30	Goldener Mathe-Stern
40	Platin-Mathe-Stern
50	Diamant-Mathe-Stern
60	Mathe-Zauberumhang
70	Mathe-Helden-Schild
80	Mathe-Legenden-Krone
90	Galaktische Mathe-Medaille
100	Ultimativer Mathe-Champion-Pokal
Alle anderen Level geben "Coole Mathe-Sticker" als kleine Belohnung.
Projektstruktur
```
Mathequest/
├── mathe_quest.py
└── README.md
```
Mögliche Erweiterungen
Speichern des Punktestands zwischen Spielsitzungen
Grafische Oberfläche (z. B. mit `tkinter` oder als Web-App)
Division als zusätzliche Operation für höhere Level
Mehrsprachige Unterstützung (aktuell nur Deutsch)
Lizenz
Noch keine Lizenz festgelegt.
