# Werkzeugverleih in der Nachbarschaft

Nachbarinnen und Nachbarn verleihen Werkzeuge untereinander, zum Beispiel Bohrmaschine, Leiter oder Rasenmäher. Mit diesem Konsolenprogramm verwaltet eine Person, welche Werkzeuge es gibt und wer sie gerade ausgeliehen hat.

Projekt in der Übung Softwareentwicklung (HKA, WS 2026/27) von Hasan Kasap und Lars Beilharz.

## Voraussetzungen

- Python 3.14
- Git (zum Herunterladen des Projekts)

## Starten

1. Repository klonen (in VS Code: Befehlspalette → `Git: Clone`).
2. Im Projektordner `ausleihe` ein Terminal öffnen.
3. Programm starten:

   py main.py

   (Auf Mac/Linux: `python3 main.py`)

## Bedienung

Das Programm fragt: `Was willst du machen? (add, list)`

- `add`: Ein neues Werkzeug anlegen. Danach den Namen eingeben. Jedes Werkzeug bekommt eine eigene ID. Ein leerer Name wird abgelehnt.
- `list`: Alle Werkzeuge mit ID und Namen anzeigen.
- Nur Enter drücken (leere Eingabe): Programm beenden.

Die Werkzeuge werden nur im Arbeitsspeicher gehalten. Nach dem Beenden sind sie wieder weg.

## Test

Der Ausleihspeicher lässt sich mit diesem Befehl prüfen:

   py test_loan_repository.py

Erwartete Ausgabe: `Alle Prüfungen erfolgreich.`

## Stand

- A1 Werkzeug erfassen: fertig
- A2 Werkzeuge anzeigen: Übersicht fertig, Suche nach ID folgt
- A3 Werkzeug ausleihen: in Arbeit