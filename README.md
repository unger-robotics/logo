# logo3 — Logo „Bus. Roboter. Kraft & Ausdauer. Stock & Klinge.“

Persönliches Logo, Stand v07 (08.12.2026): zwei Seiten einer Medaille,
oben links Sport auf Rot, unten rechts Technik auf Basis. Vier Piktogramme
für Beruf, Robotik, Sport und Kampfkunst: Obus, Roboterarm, Kettlebell mit
Pulslinie, Stock und Klinge. Für unter 160 px eine Kleinform ohne
Code-Streifen, für unter 48 px ein Favicon (beide v08). Dazu eine eigenständige Plakette mit Beruf-Gruppe
(Diagnose, Datenbus, Mechanik).

**Regel:** überall dieselbe Datei — nie neu zuschneiden, nie umfärben,
keine Dark-Mode-Variante; einzige Varianten sind Kleinform und Favicon.

## Ordner

| Ordner       | Inhalt |
|--------------|--------|
| `master/`    | Logo-Master als SVG: `logo-jan-{quadrat,status,rund,rund-klein,favicon}.svg` (Quadrat 1080×1080 kreissicher, Hochformat 1080×1920, Kreisbeschnitt, Kleinform, Favicon); PNG-Master daraus gerendert; `plakette-jan.svg`; `piktogramm-{obus,kettlebell,stock-klinge,roboterarm,diagnose,datenbus,mechanik}.svg` |
| `export/`    | Upload-Kopien der Master (GitHub, Google, Handy, WhatsApp), runde Logos mit transparentem Hintergrund (1080/512/256 px), Kleinform (256/128/64 px, PDF), Favicon (48/32/16 px), `plakette-jan.png` |
| `formate/`   | Titelflächen für Beamer, GitHub, Website und Deckblatt; Plakette als Schild, im GitHub-Profil und als Vorstellung (`LIESMICH.md`) |
| `dokumente/` | Präsentation und Styleguide v08 (v07, v06, v05, v04, v02 als Historie), AMR-Farbdesign-Blatt |
| `notizen/`   | Farb-Doku mit Entscheidungslog (Quelle der Wahrheit) und weitere Notizen; PDFs baut `make` |
| `latex/`     | Notiz-Pipeline (pandoc/XeLaTeX), übernommen aus `projekts/rc-servo-roboterarm` |
| `skripte/`   | Generatoren: Obus und Beruf-Gruppe, Exporte, Kleinform, QR-Code, Styleguide und Präsentation |

## Verwenden

- Profilbild (Kreisbeschnitt durch die Plattform): passende Datei aus
  `export/` unverändert hochladen.
- WhatsApp-Status/Story: `export/logo-jan-whatsapp-status.png`.
- Website, Signatur, Dokumente: `export/logo-jan-rund-{1080,512,256}.png`.
- Unter 160 px oder 15 mm (Notizkopf): `export/logo-jan-rund-klein-*`.
- Unter 48 px (Browser-Tab): `export/logo-jan-favicon-*`, Website-Satz in
  `formate/website/`.
- Druck und beliebige Größen: `master/logo-jan-*.svg`.
- WhatsApp-Info: „Schrauben. Coden. Stemmen. Laufen. Stock & Klinge.
  Status: grün."

## Kennwerte

| Was        | Wert |
|------------|------|
| Farben     | Basis `#0B131E` · Rot `#C1121F` (Flächen) · Linienrot `#EE4451` (Buchstaben, Linien auf Dunkel) · Cyan `#00E5FF` · Grün `#00FF00` (nur Binärwerte) · Weiß |
| Aufteilung | Basis auf Rot (Sport, oben links), Cyan auf Basis (Technik, unten rechts), Diagonale 32,2° |
| Fonts      | JetBrains Mono (Code-Zeilen, Buchstaben Bold), Oswald (Plakette), beide SIL OFL |

Details und Begründungen: `notizen/Design-Farben-Cover-Bus-Bot-Berg.md`,
Konstruktion: `dokumente/logo-jan-styleguide-v08.pdf`, Überblick:
`dokumente/logo-jan-praesentation-v08.pdf` (v07-, v06-, v05-, v04- und v02-PDFs als Historie).

## Bauen

```bash
make             # notizen/*.md -> PDF daneben
make farbblatt   # latex/AMR-Dashboard-Farbdesign.tex -> dokumente/
make clean       # erzeugte PDFs löschen
skripte/.venv/bin/python skripte/obus_beruf.py master  # Obus, Plakette, Piktogramme (aus Tag v05-vor-obus)
sh skripte/export.sh              # PNG/PDF-Exporte aus den Master-SVGs
skripte/.venv/bin/python skripte/dokumente_v07.py  # Styleguide und Präsentation v07 (v08 noch ohne Generator)
```

Python-Umgebung für `skripte/` einmalig anlegen:
`python3 -m venv skripte/.venv && skripte/.venv/bin/pip install -r skripte/requirements.txt`

Der Slug `bus-bot-berg` und der Tippfehler `preasentation` (bis v04) sind
historisch und bleiben absichtlich.
