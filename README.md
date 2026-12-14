# 🎞 GO!ETHE! Präsentation

Eigene Präsentations-Seite für den Unterricht (statt Keynote/Google Slides), unabhängig vom Live-Quiz. Läuft auf GitHub Pages, kein Konto, nichts wird gespeichert. Echtzeit über öffentliche MQTT-Server (shiftr.io, HiveMQ, EMQX).

Präsentation wählen, **▶ Präsentation starten** (geht in den Vollbild-Modus).

- **Am Laptop:** Weiter mit Pfeil rechts/unten, Leertaste, Enter, Bild ab (Presenter-Klicker). Zurück mit Pfeil links/oben, Bild auf. B oder . = schwarzer Bildschirm, F = Vollbild, O = Folienübersicht, Q = QR-Code für die Klasse, Zahl + Enter = zu Folie springen. Leiste unten erscheint, wenn man die Maus bewegt.
- **📱 Handy/iPad als Fernbedienung:** In der Leiste 📱 antippen, Code mit dem eigenen Gerät scannen (gilt für ein Gerät). Zeigt aktuelle und nächste Folie, Moderationsnotizen, Uhr und Zeit seit Beginn, Weiter/Zurück, Schwarz, Folienliste zum Springen und bei Mitmach-Folien die Zahl der Antworten.
- **🖥 Referentenansicht:** öffnet ein zweites Fenster mit Notizen und nächster Folie (für den Laptop, wenn der Beamer ein zweiter Bildschirm ist). Läuft ohne Internet.
- **Schüler:** QR-Code (`#s<PIN>`) oder `#pin` zum Eintippen, dann Vornamen eingeben (sieht nur die Lehrkraft beim Freigeben). Zwischen den Mitmach-Folien steht „Schau nach vorne“.
- **👁 Folien und Notizen:** alle Folien mit Notizen untereinander, zum Durchsehen oder Drucken (`#notizen-<id>`).

## Neue Präsentation anlegen
Datei `praesentationen/<id>.json` mit `{"titel","fach","folien":[…]}` und Eintrag in `praesentationen/liste.json`. Im Eintrag legt `klassen` (z. B. `[7,8]`) fest, unter welchen Klassen die Präsentation auf der Startseite erscheint (Auswahl Klasse 7 · 8 · 9 · 10, wird im Browser gemerkt; Direktlink `#klasse-7`). Jede Folie hat `typ`, optional `kicker` (gelbes Schild oben links), `bild` (Hintergrund), `dim` (Abdunklung 0–1), `heft:true` („Ins Heft!“-Sticker), `nacheinander:true` (Punkte erscheinen per Klick) und `notiz` (Moderationsnotiz).

| typ | Felder |
|---|---|
| `titel` | `titel`, `unter` |
| `ende` | `titel`, `unter`, `naechste` (Kasten „Nächste Mission“) |
| `beitritt` | `titel`, `unter` (großer QR-Code + Zahl der Schüler) |
| `karte` | `bild` (Karte), `titel`, `liste` ["11 Nil", …] (Namen kommen mit dem nächsten Klick; mit `zeigen:true` sofort + „Ergänze auf deinem Arbeitsblatt!“), `farbe` pink/teal/ora/yel |
| `text` | `titel`, `kasten`, `chips` [..], `punkte` [..], `fuss` |
| `mindmap` | `mitte`, `aeste` [["Sozial","a · b · c","pink"], …] |
| `vergleich` | `titel`, `spalten` [["Dharavi",["…"],"pink"], …], `kasten` |
| `merke` | `punkte` [..], `farbe` |
| `bild` | `bild`, `fit` cover/contain, `titel` |
| `versuch` | Untertassen-Versuch als Animation (Leitungswasser/Salzwasser auf der Heizung): `titel`, `frage` (Vermutung vor dem Start), `fuss` (Ergebnis). Klick 1 = Zeitraffer, Wasser verdunstet; Klick 2 = Ergebnis mit Salzrand. |
| `kreislauf` | `mitte` (gelber Kasten in der Mitte), `schritte` [["Text","teal"], …] im Uhrzeigersinn, optional `fuss`. Mit `nacheinander:true` kommt pro Klick ein Kasten; der rosa Pfeil zurück zu 1 schließt den Kreis. |
| `wolke` | 📲 `frage`, `max` (Begriffe je Schüler), `freigabe` (Standard an: Wörter erscheinen erst nach ✓ am Handy, mit Namen). Weiter-Klick beendet die Eingabe. |
| `abst` | 📲 `frage`, `optionen` (bis 6), `richtig` (ab 0, optional), `bild`. Weiter-Klick löst auf. |
| `zuord` | 📲 `frage`, `kategorien` [["Sozial","Untertitel","pink"],…], `karten` [["Text",0],…]. Schüler sortieren Karte für Karte; Auflösung zeigt je Karte % richtig. |
| `waage` | 📲 `frage`, `links`/`rechts` ["Dafür","Untertitel"], `args` [gemischte Begriffe], `eigene:true` (eigene Argumente nach Freigabe). Jeder Schüler wählt pro Begriff 👍 dafür / 👎 dagegen und Gewicht 1–3. Weiter-Klick: Begriffe wandern auf die Seite der Mehrheit, Waage kippt. |
| `tipp` | 📲 Karte antippen: `frage`, `bild` (stumme Karte, z. B. img/welt_stumm.svg), `ratio` (Breite/Höhe des Bildes), `ziel` [x %, y %], `radius` (Toleranz in % der Breite), `name`, `info`. Während der Eingabe sieht man nur die Anzahl, Weiter-Klick zeigt alle Punkte + Lösung. |
| `raeume` | 📲 Think – Pair – Share in 3 Klicks: `frage`, `raeume` (Zahl der Gruppenräume, Standard 4), `auftrag` (Text unten in Phase 2). Phase 1: alle schreiben gleichzeitig bis zu 3 Punkte, am Beamer leuchtet je Schüler eine Kachel auf. Klick 1: Die Seite verteilt alle zufällig auf die Räume; am iPad sieht man die Ideen der Gruppe und speichert gemeinsam die 3 wichtigsten Punkte, „fertig“ macht den Ampelpunkt grün. Lehrkraft schaut am Handy in jeden Raum. Klick 2: Ergebnisse aller Räume nebeneinander. |
| `exit` | 📲 Exit-Ticket: `frage`, `satz`. Schüler wählen Ampel (verstanden/teilweise/noch nicht) + ein Satz. Beamer zeigt nur die Ampel-Balken (nach Klick), die Sätze mit Namen nur Handy/Referentenansicht. |

Bilder liegen in `img/`. Lokal testen: `python3 -m http.server` und ein MQTT-Broker mit WebSocket auf `ws://localhost:8888` (bei localhost wird der automatisch genutzt).
