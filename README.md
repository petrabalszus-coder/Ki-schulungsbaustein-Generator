# KI-Schulungsbaustein-Generator mit eigener Wissensbasis

Abschlussprojekt der Weiterbildung zur **KI-Integrationsmanagerin** (Dezember 2026) · Petra Balszus

Drei n8n-Workflows erstellen auf der Grundlage einer verifizierten Wissensbasis einsatzbereite Schulungsmaterialien zur Einführung von KI im Unternehmen: eine Präsentation inklusive Sprechtext sowie ein einseitiges Kurzinfo-Blatt (Quick-Info). Bevor Inhalte in die Bibliothek aufgenommen werden, müssen sie von einer Person freigegeben werden.

![Architektur](architektur.png)

## Projektziel

Wenn ein Unternehmen KI einführt, müssen die Mitarbeitenden geschult werden. Nach Artikel 4 der KI-Verordnung sollen Unternehmen die KI-Kompetenz ihrer Belegschaft fördern. Die manuelle Erstellung eigener Schulungsmaterialien nimmt für jedes Thema mehrere Stunden in Anspruch. Allgemeine KI-Tools können Texte zwar schnell generieren, doch geschieht dies ohne verifizierte Quellen und birgt das Risiko, dass erfundene Angaben enthalten sind.

Dieses Projekt löst das so:

- Die KI darf ausschließlich **verifiziertes Wissen** verwenden: die in Notion freigegebenen Kernaussagen sowie die Lernskripte der Weiterbildung.
- Für jede Lerneinheit werden **8 Folien inklusive Sprechtext** (in Google Slides, exportierbar nach PowerPoint) sowie ein **Kurzinfo-Blatt** (in Google Docs, exportierbar als PDF) erstellt.
- **Kein Baustein wird ohne vorherige menschliche Freigabe** per E-Mail verwendet.
- Die Audioaufnahmen spreche ich selbst direkt in PowerPoint ein; das vermeidet den Einsatz einer KI-generierten Stimme und spart Ressourcen.

Diese Materialien unterstützen meine Arbeit als Beraterin für KI-Integration in kleinen und mittleren Unternehmen.

## Verwendete Tools

| Tool | Aufgabe |
|---|---|
| **n8n** (selbst gehostet via Docker) | Steuerung der drei Workflows |
| **Qdrant** (Docker) | Vektordatenbank für die semantische Suche |
| **Google Gemini** | Embeddings (`gemini-embedding-001`) und Fallback-Modell (Gemini 2.5 Flash) |
| **Groq** mit Qwen (`qwen/qwen3.8-27b`) | Hauptmodell für Folientexte und Sprechtexte |
| **Notion** | Wissensdatenbank (Kernaussagen) und Bibliothek der fertigen Bausteine |
| **Google Drive, Slides, Docs** | Lernskripte, Vorlagen und einsatzbereite Bausteine |
| **Gmail** | Freigabe-Mails und Hinweis-Mails bei einem Stopp |
| Optional: **Claude Haiku 5.5** | Alternatives Hauptmodell (`B_Lerneinheiten_KI-Schulung_Claude-Haiku.json`) |

## Workflow

Auf Empfehlung der Prüfungskommission ist das Projekt in **drei Workflows** aufgeteilt:

```mermaid
flowchart LR
    N[Notion<br/>Kernaussagen] --> A
    S[Lernskripte<br/>PDF in Drive] --> A
    A[Workflow A<br/>Wissensbasis indexieren] --> Q[(Qdrant<br/>Vektordatenbank)]
    F[Formular<br/>Lerneinheit wählen] --> B
    Q --> B[Workflow B<br/>Inhalte erstellen]
    B --> C[Workflow C<br/>Folien + Quick-Info]
    C --> M{Freigabe<br/>per Mail}
    M -- ja --> L[Bibliothek<br/>Drive + Notion]
    M -- nein --> X[verworfen]
    L -. nach Prüfung .-> N
```

### Workflow A – Wissensbasis indexieren

1. Die Qdrant-Collection wird geleert, damit sie ausschließlich aktuelle Informationen enthält.
2. Die in Notion freigegebenen Einträge werden eingelesen und aufbereitet; dabei werden Quelle, Kategorie, Prüfdatum und Rechtsstand übernommen.
3. Sämtliche Lernskripte im PDF-Format werden aus einem Drive-Ordner geladen, in Text umgewandelt und in Abschnitte von jeweils etwa 1.200 Zeichen unterteilt.
4. Gemini erzeugt die *Embeddings*, und Qdrant speichert diese.

Der Workflow wird **manuell** gestartet, sobald ein neuer Eintrag freigegeben oder ein neues Lernskript hinzugefügt wird. Hierfür ist keine generative Text-KI erforderlich, sondern lediglich die Erstellung von *Embeddings*.

### Workflow B – Lerneinheiten KI-Schulung

1. **Formular:** Auswahl der Lerneinheit (6 vordefinierte Themen oder ein eigenes Thema), Stichworte, Zielgruppe und Lernziel.
2. **Überprüfung der Eingabe:** Enthält die Eingabe Kundendaten oder personenbezogene Daten (E-Mail-Adresse, Telefonnummer, Firmen- oder Personennamen), wird der Prozess gestoppt und eine E-Mail versendet.
3. **Semantische Suche** in Qdrant: Es werden bis zu 12 Treffer abgerufen, von denen nur diejenigen mit einer Ähnlichkeit von 0,70 oder höher verwendet werden (maximal 8). Einträge mit einem Prüfdatum, das länger als 6 Monate zurückliegt, werden gekennzeichnet.
4. **KI-Modell 1** erstellt die Folientexte sowie die Kurzinfo im JSON-Format. Im Fehlerfall springt das Gemini-Modell ein.
5. **Sind die Informationen ausreichend?** Deckt das Wissen das zentrale Thema nicht ab, wird der Prozess gestoppt und eine E-Mail versendet.
6. **KI-Modell 2** verfasst die Sprechtexte für die Foliennotizen.
7. Die Platzhalter werden erzeugt (der Rechtsstand wird **ohne KI** aus den Einträgen übernommen) und Workflow C wird gestartet.

### Workflow C – Folienerstellung

1. Folien- und Quick-Info-Vorlage werden in die Bibliothek kopiert.
2. Alle Platzhalter wie `{{S1_TITEL}}` oder `{{N1}}` werden ersetzt.
3. **Freigabe-Mail** mit Links und Buttons „Freigeben“ / „Ablehnen“.
4. Bei Freigabe entsteht ein Notion-Eintrag (Typ „Schulungsbaustein“, Status „Zur Prüfung“) mit Exportlinks für PowerPoint und PDF.

C ist ein Unter-Workflow und wird **nur über B** gestartet. So lässt er sich später auch für andere Präsentationen nutzen.

## Screenshots

### Workflow A
![Workflow A](workflow-a.png)

### Workflow B
![Workflow B](workflow-b.png)

### Workflow C
![Workflow C](workflow-c.png)

### Ergebnis: Folienvorlage
![Folienvorschau](folien_vorschau.jpg)

## Herausforderungen

- **Fehlerhafte KI-Ausgaben:** Ein KI-Agent mit Tool-Aufrufen lieferte ungültiges JSON, ein anderes Modell leere Antworten. Gelöst mit zwei einfachen LLM-Chains, einem robusten JSON-Parser und einem Ersatzmodell über den Fehlerausgang.
- **Erfundene Inhalte:** In einem frühen Lauf erfand die KI eine ganze Folie. Gelöst mit klaren Prompt-Regeln („nur Fakten aus den Einträgen“), dem Rechtsstand ohne KI und einem Stopp bei zu wenig Wissen. Die menschliche Freigabe hat jeden fachlichen Fehler abgefangen.
- **Google-Anmeldung (OAuth):** Mehrere Fehler, bis Client-Typ, Weiterleitungsadresse und ein neues Client-Secret stimmten.
- **Grenzwert der Suche:** Gemessen wurden 0,75–0,83 für passende und 0,60–0,62 für unpassende Einträge. Deshalb liegt der Grenzwert bei 0,70.
- **Docker:** Qdrant und n8n müssen beide laufen, sonst bricht A oder B ab.

## Lernerfahrungen

- Ein klar abgegrenzter Wissensbereich macht die Ergebnisse der KI zuverlässiger als ein großes Modell für sich allein.
- Die menschliche Freigabe ist kein bloßer Zusatz, sondern der wichtigste Schritt.
- Die Unterteilung in kleine Workflows erleichtert das Testen und die Fehlersuche erheblich.
- Eine Vektordatenbank findet relevante Informationen auch dann, wenn die Begriffe nicht exakt übereinstimmen.
- Ressourcen schonen bedeutet, die KI nur dort einzusetzen, wo sie tatsächlich erforderlich ist (2 Text-KI-Aufrufe pro Baustein).

## Einrichtung

1. Qdrant in Docker starten:
   ```
   docker run -d --name qdrant -p 6333:6333 -v qdrant_daten:/qdrant/storage --restart unless-stopped qdrant/qdrant
   ```
2. In n8n die Dateien `A_Wissensbasis_indexieren.json`, `B_Lerneinheiten_KI-Schulung.json` und `C_Folienerstellung.json` importieren.
3. Zugangsdaten in n8n anlegen: Google (OAuth), Gmail, Notion, Groq, Gemini.
4. Platzhalter ersetzen:

   | Platzhalter | Wo |
   |---|---|
   | `HIER_NOTION_DATENQUELLE_ID` | A und C, Notion-Knoten |
   | `HIER_ORDNER_ID_LERNSKRIPTE` | A, „Skripte auflisten“ |
   | `HIER_DEINE_EMAIL` | B, „Konfiguration B“ |
   | `HIER_ID_VON_WORKFLOW_C` | B, letzter Knoten |
   | `HIER_ID_FOLIENVORLAGE`, `HIER_ID_QUICKINFO_VORLAGE`, `HIER_ORDNER_ID_BIBLIOTHEK` | C, „Konfiguration C“ |

5. `Folienvorlage_Schulungsbaustein.pptx` und `Quick-Info_Vorlage.html` nach Google Drive hochladen und dabei in Google-Formate umwandeln.
6. Notion-Datenbank mit den Spalten aus `wissensbasis_beispiel.csv` anlegen und für die n8n-Integration freigeben.
7. A ausführen, dann B über das Formular testen.

## Dateien

| Datei | Inhalt |
|---|---|
| `A_Wissensbasis_indexieren.json` | Workflow A |
| `B_Lerneinheiten_KI-Schulung.json` | Workflow B (Hauptmodell Groq) |
| `B_Lerneinheiten_KI-Schulung_Claude-Haiku.json` | Workflow B, optional mit Claude Haiku |
| `C_Folienerstellung.json` | Workflow C |
| `Folienvorlage_Schulungsbaustein.pptx` | Folienvorlage mit Platzhaltern |
| `Quick-Info_Vorlage.html` | Vorlage für das Kurzinfo-Blatt |
| `wissensbasis_beispiel.csv` | Beispiel-Einträge der Wissensbasis |
| `Layout-Beispiel_Folien.pdf` | Layout-Beispiel der Folien |
| `architektur.png`, `architektur.svg` | Architekturbild |
| `testprotokoll.md` | Testfälle und Testläufe |
| `workflow-a.png`, `workflow-b.png`, `workflow-c.png` | Screenshots der Workflows in n8n |

## Hinweise

- Alle Zugangsdaten und persönlichen IDs wurden entfernt.
- Testdaten sind erfunden.
- Die Lernskripte der Weiterbildung sind aus Urheberrechtsgründen **nicht** enthalten.
