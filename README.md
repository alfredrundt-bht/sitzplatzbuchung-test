# Sitzplatzbuchungssystem – TST-E1

## Projektidee

Kleines Sitzplatzbuchungssystem.

## A1 Unit-Tests

Unit-Tests für die Klasse `SeatBooking` geschrieben. Dabei wird geprüft, ob ein Sitzplatz gebucht, geprüft und storniert werden kann. 

## A2 TDD – Shopping Cart

Der geforderte Shopping Cart wurde als `BookingCart` umgesetzt. Nutzer können Sitzplätze zuerst in einen Buchungswarenkorb legen, bevor sie endgültig reserviert werden.

Die Git-History zeigt die TDD-Schritte:

- RED: fehlschlagender Test
- GREEN: minimale Implementierung
- REFACTOR: Verbesserung des Codes

## A3 Mocking

Für A3 wurde die Variante Mocking gewählt. Gemockt wurde die Methode `is_available()` aus `SeatRepository`.

Diese Methode wurde gemockt, weil sie in einem echten Sitzplatzbuchungssystem auf eine Datenbank zugreifen würde. 

## A5 AI-Nutzung

Für die Bearbeitung habe ich ChatGPT Plus verwendet.

Prompt:

„Ich habe folgende Idee für diese Aufgabe aus dem Skript:
Ein Sitzplatzbuchungssystem für eine Krankenkasse mit Warenkorb. 
Hilfe mir bei der Aufgabe für das Mocking


Eigene Kritik:

Was mir Chatgpt vorgeschlagen hat war hilfreich. Er hat mir Lösungsansätze genannt und auf meine Nachfragen hin auch erklärt was genau getan werden muss. 
Manchmal schweift es allerdings auch sehr aus sodas man nicht mehr hinterherkommt was er geerade tut. 
