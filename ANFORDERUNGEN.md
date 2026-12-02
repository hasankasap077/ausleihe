# Anforderungen – Werkzeugverleih in der Nachbarschaft

## Einsatz
Nachbarinnen und Nachbarn verleihen Werkzeuge untereinander (z. B. Bohrmaschine, Leiter, Rasenmäher). Eine Person verwaltet die Ausleihen über die Anwendung.

## Probleme 
- Niemand weiß sicher, wer gerade welches Werkzeug hat.
- Ein Werkzeug wird zwei Personen gleichzeitig versprochen.
- Rückgaben werden vergessen oder nicht festgehalten.

## Anforderungen

### A1 Werkzeug erfassen
Ein Werkzeug wird mit Namen erfasst und erhält eine eindeutige ID.

| Beispielfall | Erwartetes Verhalten |
|---|---|
| Name „Bohrmaschine“ | Werkzeug erscheint mit ID in der Übersicht. |
| Name leer | Hinweis erscheint, kein neues Werkzeug. |
| „Bohrmaschine“ gibt es schon, eine zweite wird angelegt | Zweite Bohrmaschine erscheint mit eigener ID (z. B. 1 und 2). |

Gleiche Namen sind erlaubt, weil zwei Nachbarn dasselbe Werkzeug besitzen können. Unterschieden werden Werkzeuge über ihre ID.

### A2 Werkzeuge anzeigen und finden
| Beispielfall | Erwartetes Verhalten |
|---|---|
| Übersicht aufrufen | Alle Werkzeuge mit ID und Namen erscheinen. |
| Suche nach ID 1 | Das Werkzeug mit ID 1 wird angezeigt. |
| Suche nach ID 99 | Hinweis „Werkzeug nicht gefunden“. |

### A3 Werkzeug ausleihen
Pro Werkzeug gibt es höchstens eine laufende Ausleihe.

| Beispielfall | Erwartetes Verhalten |
|---|---|
| Bohrmaschine frei, Mia leiht | Ausleihe wird mit Datum gespeichert. |
| Bohrmaschine an Mia verliehen, Leon leiht | Hinweis „schon ausgeliehen“. |
| Werkzeug-ID existiert nicht | Hinweis „Werkzeug nicht gefunden“. |
| Name der Person leer | Hinweis, keine Ausleihe. |

### A4 Werkzeug zurückgeben
| Beispielfall | Erwartetes Verhalten |
|---|---|
| Bohrmaschine an Mia verliehen, Rückgabe | Rückgabedatum gesetzt, Werkzeug wieder frei. |
| Werkzeug ist nicht verliehen | Hinweis „nicht ausgeliehen“. |

## Erste sinnvolle Version
A1, A2 und A3: Werkzeug erfassen, anzeigen, ausleihen.

## Später
- A4 Rückgabe
- Verlauf: Wer hatte ein Werkzeug wann?
- Grafische Oberfläche statt Konsole
- Speichern in einer Datenbank (SQLite)

## Offene Fragen
- Braucht eine Ausleihe ein festes Rückgabedatum?
- Reicht der Name der Person, oder sollen Nachbarn eigene Daten haben (z. B. Adresse)?
- Dürfen kaputte Werkzeuge gesperrt werden?