"""PDF-Lernskripte in Markdown umwandeln, damit die KI sie besser lesen kann.

Workflow A liest die Lernskripte als .md-Dateien aus dem Ordner /files/md.
Markdown behält Überschriften, Aufzählungen und Tabellen, die bei reinem
PDF-Text verloren gehen.

Aufruf:
    python3 pdf2md.py skript.pdf md/skript.md     # eine Datei
    python3 pdf2md.py ordner_mit_pdfs/ md/        # alle PDFs eines Ordners

Was das Skript macht:
- Titelzeile „# Dateiname“
- Überschriften nach Schriftgröße (## und ###)
- Tabellen als Markdown-Tabellen
- Aufzählungszeichen einheitlich „- “
- Kopf-/Fußzeilen (auf mehr als der Hälfte der Seiten) und Seitenzahlen entfernt
- Silbentrennungen zusammengefügt, OCR-Fehler „Kl“ → „KI“

Voraussetzung: pip install pdfplumber
Reine Bild-PDFs (Scans) vorher mit OCR in Text-PDFs umwandeln.
"""
import collections
import os
import re
import statistics
import sys

import pdfplumber

KI = re.compile(r'\bK(?:lI|II|l|1)(?![a-zäöüß])')


def inside(w, bb):
    return w['x0'] >= bb[0] - 1 and w['x1'] <= bb[2] + 1 and w['top'] >= bb[1] - 1 and w['bottom'] <= bb[3] + 1


def page_items(page):
    """Zeilen (mit Schriftgröße) und Tabellen einer Seite in Lesereihenfolge."""
    try:
        tabs = [t for t in page.find_tables() if len(t.rows) >= 2]
    except Exception:
        tabs = []
    bbs = [t.bbox for t in tabs]
    words = [w for w in page.extract_words(extra_attrs=['size'], use_text_flow=False)
             if not any(inside(w, b) for b in bbs)]
    rows = []
    for w in words:
        if rows and abs(w['top'] - rows[-1]['top']) < 2.5:
            rows[-1]['t'].append(w['text'])
            rows[-1]['s'].append(w['size'])
        else:
            rows.append({'top': w['top'], 't': [w['text']], 's': [w['size']]})
    items = [(r['top'], 'line', (' '.join(r['t']).strip(), statistics.median(r['s']))) for r in rows]
    for t in tabs:
        data = [[re.sub(r'\s+', ' ', c or '').strip() for c in row] for row in t.extract()]
        data = [r for r in data if any(r)]
        if data:
            items.append((t.bbox[1], 'table', data))
    return sorted(items, key=lambda x: x[0])


def convert(src, dst):
    with pdfplumber.open(src) as pdf:
        pages = [page_items(p) for p in pdf.pages]
    sizes = [v[1] for p in pages for (_, k, v) in p if k == 'line'] or [10]
    body = collections.Counter(round(s) for s in sizes).most_common(1)[0][0]
    # Zeilen, die auf mehr als der Hälfte der Seiten stehen, sind Kopf- oder Fußzeilen
    cnt = collections.Counter(t for p in pages for t in {v[0] for (_, k, v) in p if k == 'line'})
    rep = {t for t, c in cnt.items() if len(pages) >= 3 and c > len(pages) / 2}

    titel = re.sub(r' \(Text\)$', '', os.path.splitext(os.path.basename(dst))[0])
    md = ['# ' + titel, '']
    for p in pages:
        for _, kind, v in p:
            if kind == 'table':
                n = max(len(r) for r in v)
                v = [r + [''] * (n - len(r)) for r in v]
                keep = [j for j in range(n) if any(r[j] for r in v)]
                v = [[r[j] for j in keep] for r in v]
                n = len(keep)
                if n < 2:
                    md += [' '.join(r) for r in v]
                    continue
                md += ['', '| ' + ' | '.join(v[0]) + ' |', '|' + ' --- |' * n]
                md += ['| ' + ' | '.join(r) + ' |' for r in v[1:]] + ['']
                continue
            txt, sz = v
            if txt in rep or re.fullmatch(r'\d{1,3}|Seite \d+( von \d+)?|.*· Seite \d+', txt):
                continue
            txt = re.sub(r'^[•●▪◦■►✔✓–]\s*', '- ', txt)
            if sz >= body * 1.45 and len(txt) < 90:
                md += ['', '## ' + txt, '']
            elif sz >= body * 1.15 and len(txt) < 90:
                md += ['', '### ' + txt, '']
            else:
                md.append(txt)
    text = KI.sub('KI', '\n'.join(md))
    text = re.sub(r'(\w)-\n(\w)', r'\1\2', text)                          # Silbentrennung
    text = re.sub(r'(?<![\n:.!?|])\n(?![\n#|-])(?=[a-zäöüß])', ' ', text)   # Zeilen im Satz verbinden
    text = re.sub(r'\n{3,}', '\n\n', text).strip() + '\n'
    with open(dst, 'w', encoding='utf-8') as f:
        f.write(text)


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    quelle, ziel = sys.argv[1], sys.argv[2]
    if os.path.isdir(quelle):
        os.makedirs(ziel, exist_ok=True)
        for name in sorted(os.listdir(quelle)):
            if name.lower().endswith('.pdf'):
                aus = os.path.join(ziel, re.sub(r' \(Text\)$', '', name[:-4]) + '.md')
                convert(os.path.join(quelle, name), aus)
                print('erstellt:', aus)
    else:
        convert(quelle, ziel)
