# Testprotokoll

Stand: 15.12.2026 · Testdaten ausschließlich erfunden

## Testfälle

| Nr. | Testfall | Ergebnis |
|---|---|---|
| T1 | Baustein „KI-Kompetenz im Betrieb fördern“ vollständig erzeugen | bestanden (Runde 2) |
| T2 | Unvollständige Formulareingabe | offen |
| T3 | Thema ohne passendes Wissen | offen (Stopp „zu wenig Wissen“ im Lauf vom 10.12. bereits ausgelöst) |
| T4 | Sensible Eingabe (z. B. Kundendaten) wird gestoppt | offen |
| T5 | Folienvorlage wird korrekt gefüllt | bestanden (Vorlage v3 seit 14.12.) |
| T6 | Notion-Eintrag nach Freigabe | bestanden (zuletzt 15.12., „Datenschutz und Ethik beim KI-Einsatz“) |
| T7 | Ausfall des Hauptmodells → Ersatzmodell | offen |
| T8 | Veralteter Eintrag (Prüfdatum > 6 Monate) wird gemeldet | bestanden |
| T9 | Freigabe per Mail mit Annehmen/Ablehnen | bestanden |
| T10 | Quellen und Rechtsstand stehen auf der Schlussfolie | bestanden |
| T11 | Sprechtexte in den Foliennotizen, Länge im Rahmen | bestanden (15.12.: alle 8 Texte 155–173 Wörter) |
| T12 | Wissen nicht ausreichend → Lauf stoppt mit Mail | bestanden |
| T13 | Fehlerhafte KI-Ausgabe (fehlende Sprechtexte) wird in der Freigabe-Mail gemeldet | bestanden (15.12.: „Anzahl Sprechtexte: 1 statt 8“) |

## Testläufe

| Runde | Datum | Version | Befund | Maßnahme |
|---|---|---|---|---|
| 1 | 09.12. | v1–v2 | Agent mit gpt-oss: JSON-Fehler; Qwen: leere Antwort an den Output-Parser; Folie 7 frei erfunden | Umbau auf zwei LLM-Chains mit robustem JSON-Parser, strengere Prompt-Regeln |
| 2 | 09.12. | v3 | T1 mit wenigen Änderungen freigegeben; bei „Rechnungsverwaltung“ lief der Workflow trotz zu wenig Wissen weiter | Stopp-Abfrage in v4 eingebaut |
| 3 | 10.12. | v4.1 | Ähnlichkeit passend 0,75–0,83, unpassend 0,60–0,62 | Grenzwert auf 0,70 gesetzt |
| 3 | 10.12. | v4.1 | „Freigabemodell und Human Oversight“ mit Lernskripten: fachlich korrekt, vier kleine Korrekturen | Modell Groq/Qwen bleibt |
| 3 | 10.12. | v4-C | Direktstart von C ohne Daten aus B führt zu Fehler | C nur über B starten |
| 4 | 14.12. | v4.3-A | Lernskripte lokal statt aus Drive: „No file(s) found“, Ordner im Docker-Container falsch eingebunden | Container neu erstellt, Ordner als `/files` eingebunden |
| 4 | 14.12. | v4.3-A | 5 Lernskripte sind reine Bild-PDFs ohne Text, eines steht auf dem Kopf | Texterkennung (OCR) mit automatischer Seitendrehung, Text-PDFs ergänzt |
| 4 | 14.12. | v4.3-B | „Freigabemodell“ und „Datenschutz und Ethik“: Wiederholungen, Begründungen fehlen, Sprechtexte zu kurz, Fachbegriffe ungenau („Nutzer“ statt „Betroffene“, „Pflicht“ statt „unverzichtbar“, „SCC“ nicht ausgeschrieben) | Prompts KI 1 und KI 2: Kontext-Regel, keine Wiederholungen, genau 3 Stichpunkte; Korrekturen von Hand vor der Freigabe |
| 4 | 14.12. | v4.3-C | „The OAuth client was disabled“: Google-Cloud-Projekt vom Anbieter gesperrt | Einspruch eingereicht; neuer OAuth-Client in einem eigenen Projekt nur mit Drive-, Slides-, Docs- und Gmail-API |
| 4 | 14.12. | Vorlage v3 | Schrift zu klein, Darstellung zu textlastig | Folienvorlage v3: größere Schrift, jeder Punkt in einer eigenen Karte |
| 5 | 15.12. | v4.3-A | Lernskripte als Markdown statt PDF: 55 Skripte, 1.117 Abschnitte (vorher 22 Skripte, 402 Abschnitte) | `pdf2md.py`, Workflow A liest `/files/md/*.md` |
| 5 | 15.12. | v4.3-B | „Richtig Prompten für Büro und Projekte“ Lauf 1: fachlich korrekt, aber Folie 1 und 8 zu lang (223/263 Wörter), Füllsätze, Formulierungen wie „Das stellt sicher …“ | KI 2: Texte 2–7 auf 150–250 Wörter, Regeln „Keine Füllsätze“ und „Keine Garantien“ |
| 5 | 15.12. | v4.3-B | Lauf 2: Endlosschleife, alle Sprechtexte in Folie 1 (658 Wörter), Folien 2–8 ohne Text; die Prüfung meldet „1 statt 8“ | Ursache: Anweisung „Zähle die Wörter“ ohne Denkphase. Ersetzt durch Satzangaben je Text; Platzhalter N1–N8 werden immer gefüllt |
| 5 | 15.12. | v4.3-B | Lauf 3: alle 8 Sprechtexte im Rahmen (155–173 Wörter), Hinweis auf menschliche Prüfung enthalten; zwei sprachliche Fehler und einzelne Garantie-Formulierungen | Korrektur von Hand, dann Freigabe |

## Ergebnis

Die menschliche Freigabe hat in jedem Lauf alle fachlichen und sprachlichen Fehler abgefangen. Die automatische Prüfung in „Platzhalter bauen“ meldet Längen- und Formatfehler zuverlässig in der Freigabe-Mail.
