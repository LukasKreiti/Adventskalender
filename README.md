# Adventskalender Gewinncheck

Prüft, ob die Kalender von Kreiti, Kathi und Lukas beim Lionsclub-Adventskalender Pfaffenhofen 2026 gewonnen haben.
Die Seite läuft auf GitHub Pages, man braucht zum Anschauen kein Konto.

## Was wo liegt

| Datei | Zweck |
|---|---|
| `index.html` | Die Seite mit dem Prüfen-Button |
| `data/draws.json` | Die Gewinnlisten, die die Seite liest |
| `scripts/update.py` | Liest die Lionsclub-Seite und schreibt `data/draws.json` |
| `.github/workflows/update.yml` | Startet das Skript jeden Tag um 7 und 10 Uhr |

## Einrichten (einmalig, ca. 10 Minuten)

1. **Repository anlegen:** Auf github.com oben rechts „+“ → „New repository“. Name z. B. `adventskalender`, **Public** auswählen, „Create repository“.
2. **Dateien hochladen:** Im neuen Repo auf „uploading an existing file“ klicken und den **Inhalt** des entpackten Ordners hineinziehen (nicht den Ordner selbst). „Commit changes“.
   - Der Ordner `.github` ist versteckt. Falls er beim Hochladen fehlt: Im Repo „Add file“ → „Create new file“, als Namen `.github/workflows/update.yml` eintippen und den Inhalt der Datei hineinkopieren.
3. **Schreibrechte für die Action:** Settings → Actions → General → ganz unten „Workflow permissions“ → **Read and write permissions** → Save.
4. **GitHub Pages einschalten:** Settings → Pages → Source „Deploy from a branch“, Branch `main`, Ordner `/ (root)` → Save.
   Nach 1–2 Minuten steht dort die Adresse, z. B. `https://DEINNAME.github.io/adventskalender/`.
5. **Einmal testen:** Reiter „Actions“ → „Gewinnlisten holen“ → „Run workflow“. Nach etwa einer Minute sollte ein grüner Haken erscheinen.
   Danach zeigt die Seite unter den Karten, bis zu welchem Tag die Liste geht.

## Gut zu wissen

- GitHub startet geplante Läufe manchmal 5–30 Minuten später als eingestellt.
- Die Zeiten im Workflow sind in UTC (6 und 9 Uhr UTC = 7 und 10 Uhr Winterzeit).
- Nummern und Namen kann man auf der Seite unten ändern. Das merkt sich nur der jeweilige Browser.
  Wer andere Standard-Nummern will, ändert in `index.html` die Zeile `DEFAULT_PEOPLE`.
- Fürs nächste Jahr: in `scripts/update.py` die Adresse (`URL`) anpassen und `data/draws.json` löschen.
