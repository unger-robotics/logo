# logo3 — Logo „Bus. Roboter. Kraft & Ausdauer. Stock & Klinge."

Persönliches Logo, Stand v02.3 (28.07.2026). Vier Zeilen für Beruf,
Robotik, Sport und Kampfkunst, hinter jeder Zeile ein grünes
LED-Quadrat: jeder Bereich „läuft".

**Regel:** überall dieselbe Datei — nie neu zuschneiden, nie umfärben,
keine Dark-Mode-Variante.

## Ordner

| Ordner       | Inhalt |
|--------------|--------|
| `master/`    | Logo-Master: Quadrat 1080×1080 (kreissicher) und Hochformat 1080×1920 |
| `export/`    | Upload-Kopien der Master (GitHub, Google, Handy, WhatsApp) und runde Logos mit transparentem Hintergrund (1080/512/256 px) |
| `dokumente/` | Präsentation (4 S.), Styleguide (7 S.), AMR-Farbdesign-Blatt |
| `notizen/`   | Farb-Doku mit Entscheidungslog (Quelle der Wahrheit) und weitere Notizen; PDFs baut `make` |
| `latex/`     | Notiz-Pipeline (pandoc/XeLaTeX), übernommen aus `projekts/rc-servo-roboterarm` |

## Verwenden

- Profilbild (Kreisbeschnitt durch die Plattform): passende Datei aus
  `export/` unverändert hochladen.
- WhatsApp-Status/Story: `export/logo-jan-whatsapp-status.png`.
- Website, Signatur, Dokumente: `export/logo-jan-rund-*.png`.
- WhatsApp-Info: „Schrauben. Coden. Stemmen. Laufen. Stock & Klinge.
  Status: grün."

## Kennwerte

| Was        | Wert |
|------------|------|
| Farben     | Basis `#0B131E` · Rot `#C1121F` · Cyan `#00E5FF` · Grün `#00FF00` · Weiß |
| Hierarchie | BUS 1,00 · ROBOTER 0,48 · KRAFT & AUSDAUER 0,44 · STOCK & KLINGE 0,34 |
| Fonts      | Oswald Bold/Medium, JetBrains Mono (SIL OFL) |

Details und Begründungen: `notizen/Design-Farben-Cover-Bus-Bot-Berg.md`,
Konstruktion: `dokumente/logo-jan-styleguide-v02.pdf`.

## Bauen

```bash
make             # notizen/*.md -> PDF daneben
make farbblatt   # latex/AMR-Dashboard-Farbdesign.tex -> dokumente/
make clean       # erzeugte PDFs löschen
```

Der Slug `bus-bot-berg` und der Tippfehler `preasentation` sind
historisch und bleiben absichtlich.
