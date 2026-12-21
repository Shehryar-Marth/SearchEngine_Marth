# DocSearch – lokale Suchmaschine

Eine lokale Dokumentensuche in Python mit invertiertem Index, BM25-Ranking und Textausschnitten.

## Start (Python 3.8+)

```bash
python3 Sourcecode.py index ./example
python3 Sourcecode.py search netzwerk
```

Optional: `pip install pypdf python-docx` für PDF- und Word-Dateien.

## Architektur

Dateien werden eingelesen, tokenisiert und in einem invertierten Index erfasst. BM25 bewertet Treffer anhand von Worthäufigkeiten und Dokumentlänge. Der Index wird lokal als JSON gespeichert; Änderungen werden beim erneuten Indexieren berücksichtigt.

## Tests

`python3 -m unittest -v test_search`

## Grenzen und Datenschutz

Der Index enthält Dateipfade und Textausschnitte. Er bleibt lokal unter `~/.docsearch_index.json`; nicht veröffentlichen. Keine semantische Suche oder OCR. Das einfache Stemming ist vor allem auf englische Wörter ausgerichtet.
