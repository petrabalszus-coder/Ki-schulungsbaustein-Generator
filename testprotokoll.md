# Testprotokoll

Stand: 11.12.2026 · Testdaten ausschließlich erfunden

## Testfälle

| Nr. | Testfall | Ergebnis |
|---|---|---|
| T1 | Baustein „KI-Kompetenz im Betrieb fördern“ vollständig erzeugen | bestanden (Runde 2) |
| T2 | Unvollständige Formulareingabe | offen |
| T3 | Thema ohne passendes Wissen | offen (Stopp „zu wenig Wissen“ im Lauf vom 10.12. bereits ausgelöst) |
| T4 | Sensible Eingabe (z. B. Kundendaten) wird gestoppt | offen |
| T5 | Folienvorlage wird korrekt gefüllt | bestanden |
| T6 | Notion-Eintrag nach Freigabe | bestanden |
| T7 | Ausfall des Hauptmodells → Ersatzmodell | offen |
| T8 | Veralteter Eintrag (Prüfdatum > 6 Monate) wird gemeldet | bestanden |
| T9 | Freigabe per Mail mit Annehmen/Ablehnen | bestanden |
| T10 | Quellen und Rechtsstand stehen auf der Schlussfolie | bestanden |
| T11 | Sprechtexte in den Foliennotizen | bestanden |
| neu | Wissen nicht ausreichend → Lauf stoppt mit Mail | bestanden |

## Testläufe

| Runde | Datum | Version | Befund | Maßnahme |
|---|---|---|---|---|
| 1 | 09.12. | v1–v2 | Agent mit gpt-oss: JSON-Fehler; Qwen: leere Antwort an den Output-Parser; Folie 7 frei erfunden | Umbau auf zwei LLM-Chains mit robustem JSON-Parser, strengere Prompt-Regeln |
| 2 | 09.12. | v3 | T1 mit wenigen Änderungen freigegeben; bei „Rechnungsverwaltung“ lief der Workflow trotz zu wenig Wissen weiter | Stopp-Abfrage in v4 eingebaut |
| 3 | 10.12. | v4.1 | Ähnlichkeit passend 0,75–0,83, unpassend 0,60–0,62 | Grenzwert auf 0,70 gesetzt |
| 3 | 10.12. | v4.1 | „Freigabemodell und Human Oversight“ mit Lernskripten: fachlich korrekt, vier kleine Korrekturen | Modell Groq/Qwen bleibt |
| 3 | 10.12. | v4-C | Direktstart von C ohne Daten aus B führt zu Fehler | C nur über B starten |
