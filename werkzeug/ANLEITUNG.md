# Neue Woche einpflegen

Alle Wochen stehen in `wochen.json` unter `weeks`. Eine neue Woche ist ein weiterer Eintrag, alte Einträge bleiben unverändert.

- `id`: `woche-2`, `woche-3` … ; `nr`: fortlaufende Zahl, die höchste wird zuerst angezeigt; `title`: „Woche 2“; `duration`: Text; `bringUrl`: `https://ultrahanni.github.io/Kuechenplaner/<id>.html` (Groß-/Kleinschreibung beachten).
- `days`: sechs Einträge Mo bis Sa. `store` ist genau `Kühlschrank`, `Gefrierfach` oder `Prepmymeal XL`. `before` beginnt mit „Nichts zu tun“, wenn am Vortag nichts anliegt. `box`: 1 bis 3 Fächer aus reis, nudeln, gemuese, tomate, curry, chili, dip, haehnchen, kartoffel, rahm. `color`: helle Farbe als #rrggbb.
- `shopping`: `id` fortlaufend als Text, `group` genau eine von Fleisch, Gemüse und Obst, Kühlregal, Vorrat, Vielleicht noch da. Artikelnamen wie in früheren Wochen schreiben, damit die Vorratsliste sie erkennt. Mengen müssen zu den Kochschritten passen.
- `steps`: `at` in Minuten ab Start, `where`, `title`, `use` (Liste), `do` (Liste), `timer` in Minuten oder 0, `timerName`, `tip`.
- Der Eintrag `notfall` ist das Kurzprogramm und bleibt stehen.

Danach `python3 werkzeug/seiten.py` ausführen (erzeugt die Seiten für Bring), alles committen und auf `main` pushen. Nach ein bis zwei Minuten ist die Woche in der App.

Das Repository ist öffentlich: nur Gerichte, Zutaten und Kochschritte, nichts Persönliches.
