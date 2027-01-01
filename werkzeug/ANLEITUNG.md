# Neue Woche einpflegen

Alle Wochen stehen in `wochen.json` unter `weeks`. Eine neue Woche ist ein weiterer Eintrag, alte Einträge bleiben unverändert.

- `start`: der Montag als `JJJJ-MM-TT`. Daraus berechnet die App Kalenderwoche und Tagesspanne. `title`: „KW 2“ (Kalenderwoche nach ISO). `id`: `2027-kw02`; `nr`: `202702` (Jahr und zweistellige KW, die höchste wird zuerst angezeigt). `duration`: Text. `bringUrl`: `https://ultrahanni.github.io/Kuechenplaner/<id>.html` (Groß-/Kleinschreibung beachten). Die erste Woche hat noch die id `woche-1`.
- `days`: sechs Einträge Mo bis Sa. `store` ist genau `Kühlschrank`, `Gefrierfach` oder `Prepmymeal XL`. `before` beginnt mit „Nichts zu tun“, wenn am Vortag nichts anliegt. `box`: 1 bis 3 Fächer aus reis, nudeln, gemuese, tomate, curry, chili, dip, haehnchen, kartoffel, rahm. Die Farbe der Kachel ergibt sich aus `store`, `color` wird nicht mehr gebraucht.
- `shopping`: `id` fortlaufend als Text, `group` genau eine von Fleisch, Gemüse und Obst, Kühlregal, Vorrat, Vielleicht noch da. Artikelnamen wie in früheren Wochen schreiben, damit die Vorratsliste sie erkennt. Mengen müssen zu den Kochschritten passen.
- `steps`: `at` in Minuten ab Start, `where`, `title`, `use` (Liste), `do` (Liste), `timer` in Minuten oder 0, `timerName`, `tip`.
- Der Eintrag `notfall` ist das Kurzprogramm und bleibt stehen.

## Historie schützen

`wochen.json` ist die einzige dauerhafte Historie. Frühere Wochen nie löschen oder überschreiben, neue nur ergänzen, nie mit Force pushen. `seiten.py` bricht ab, wenn eine frühere Woche fehlt. `--historie-aendern` nur, wenn eine schon hochgeladene Woche auf ausdrücklichen Wunsch geändert wird.

## Bewertungen

`bewertungen.json` ordnet jedem Gericht genau einen Wert zu: `{"Linsen-Hack-Bolognese": "Wieder"}`. Erlaubt sind `Wieder`, `Ändern`, `Nie wieder`.

Vor der Planung lesen und mit den Bewertungen aus dem Chat zusammenführen, die aus dem Chat gehen vor. Beim Hochladen einer Woche mit speichern: vorhandene Einträge behalten, neue ergänzen, geänderte ersetzen, ausdrücklich zurückgenommene entfernen. **Notizen nie speichern**, die Datei ist öffentlich.

## Abwechslung

Vor jeder Planung alle Einträge in `wochen.json` lesen, sie sind die vollständige Historie.

- `wochen.json` zeigt, was geplant war. Meldet der Chat ein Gericht als „nicht gekocht“, zählt es nicht als gegessen: keine Sperre, bevorzugt wieder vorschlagen. Frühere Wochen trotzdem nicht ändern.
- Kein Gericht aus den letzten drei Wochen, auch nicht leicht verändert oder unter anderem Namen.
- Ältere Gerichte höchstens zweimal pro Woche und nur, wenn sie gut bewertet sind. Mindestens zwei Gerichte pro Woche sind ganz neu.
- Jeder Tag eine andere Geschmacksrichtung, jedes Haupteiweiß höchstens zweimal, andere Schwerpunkte als in der Vorwoche.
- Wird ein Gericht wiederholt, exakt denselben Namen verwenden, sonst zählt die App es als neu.

## Hochladen

Danach `python3 werkzeug/seiten.py` ausführen (erzeugt die Seiten für Bring), alles committen und auf `main` pushen. Nach ein bis zwei Minuten ist die Woche in der App.

Das Repository ist öffentlich: nur Gerichte, Zutaten und Kochschritte, nichts Persönliches.
