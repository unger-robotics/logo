# logo3 — Logo „Bus. Roboter. Kraft & Ausdauer. Stock & Klinge."

Persönliches Logo, Stand v04 (07.12.2026): zwei Seiten einer Medaille,
oben links Sport auf Rot, unten rechts Technik auf Basis. Vier Piktogramme
für Beruf, Robotik, Sport und Kampfkunst: Bus, Roboterarm, Kettlebell mit
Pulslinie, Stock und Klinge. Dazu eine eigenständige Plakette.

**Regel:** überall dieselbe Datei — nie neu zuschneiden, nie umfärben,
keine Dark-Mode-Variante.

## Ordner

| Ordner       | Inhalt |
|--------------|--------|
| `master/`    | Logo-Master als SVG: `logo-jan-{quadrat,status,rund}.svg` (Quadrat 1080×1080 kreissicher, Hochformat 1080×1920, Kreisbeschnitt); PNG-Master daraus gerendert; `plakette-jan.svg` |
| `export/`    | Upload-Kopien der Master (GitHub, Google, Handy, WhatsApp), runde Logos mit transparentem Hintergrund (1080/512/256 px), `plakette-jan.png` |
| `dokumente/` | Präsentation und Styleguide v04 (v02 als Historie), AMR-Farbdesign-Blatt |
| `notizen/`   | Farb-Doku mit Entscheidungslog (Quelle der Wahrheit) und weitere Notizen; PDFs baut `make` |
| `latex/`     | Notiz-Pipeline (pandoc/XeLaTeX), übernommen aus `projekts/rc-servo-roboterarm` |

## Verwenden

- Profilbild (Kreisbeschnitt durch die Plattform): passende Datei aus
  `export/` unverändert hochladen.
- WhatsApp-Status/Story: `export/logo-jan-whatsapp-status.png`.
- Website, Signatur, Dokumente: `export/logo-jan-rund-*.png`.
- Druck und beliebige Größen: `master/logo-jan-*.svg`.
- WhatsApp-Info: „Schrauben. Coden. Stemmen. Laufen. Stock & Klinge.
  Status: grün."

## Kennwerte

| Was        | Wert |
|------------|------|
| Farben     | Basis `#0B131E` · Rot `#C1121F` · Cyan `#00E5FF` · Grün `#00FF00` (Binärwerte) · Weiß |
| Aufteilung | Basis auf Rot (Sport, oben links), Cyan auf Basis (Technik, unten rechts), Diagonale 32,2° |
| Fonts      | JetBrains Mono (Code-Zeilen), Oswald (Plakette), beide SIL OFL |

Details und Begründungen: `notizen/Design-Farben-Cover-Bus-Bot-Berg.md`,
Konstruktion: `dokumente/logo-jan-styleguide-v04.pdf`, Überblick:
`dokumente/logo-jan-preasentation-v04.pdf` (v02-PDFs als Historie).

## Bauen

```bash
make             # notizen/*.md -> PDF daneben
make farbblatt   # latex/AMR-Dashboard-Farbdesign.tex -> dokumente/
make clean       # erzeugte PDFs löschen
```

Der Slug `bus-bot-berg` und der Tippfehler `preasentation` sind
historisch und bleiben absichtlich.
