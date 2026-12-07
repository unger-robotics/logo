# logo3 — Persönliches Logo „Bus. Roboter. Kraft & Ausdauer. Stock & Klinge."

**Stand: v02.3 — 28.07.2026 — Jan**

Vier Zeilen, fünf Welten: Beruf (Busmechaniker), Robotik (AMR-Projekt
und Fahrzeugtechnik), Kraft & Ausdauer (Eisen und Laufen/OCR/
Triathlon/Hyrox) und Kampfkunst (Filipino Martial Arts, Kali).
Durchgehend deutsch, semantische Größen-Hierarchie (BUS voran), hinter
jeder Zeile ein grünes LED-Quadrat: jeder Bereich „läuft".

Einsatz als **allgemeines Logo** — GitHub, Google-Konto,
Handy-Kontaktbild, WhatsApp. Einheitlichkeit ist Pflicht: überall
dieselbe Datei, nie neu zuschneiden, nie umfärben, keine helle
Dark-Mode-Sondervariante.

## Ordnerinhalt

```text
logo3/
├── master/      Logo-Master (Quelle aller Kopien)
├── export/      Upload-Kopien und runde Logos
├── dokumente/   Präsentation, Styleguide, Farbdesign-Blatt (fertige PDFs)
├── notizen/     Markdown-Notizen + per make gebaute PDFs
├── latex/       Notiz-Pipeline (Style, Filter, Fonts, Branding-Assets)
├── Makefile     baut notizen/*.md → PDF
├── README.md
└── CLAUDE.md
```

| Datei | Inhalt |
|---|---|
| `master/cover-bus-bot-berg-final-quadrat.png` | **Master Quadrat** 1080×1080 — kreissicher (Schutzzone r=505), Quelle aller Profilbilder |
| `master/cover-bus-bot-berg-final-status.png` | **Master Hochformat** 1080×1920 — WhatsApp-Status/Story |
| `export/logo-jan-github.png` | Upload-Kopie GitHub (identisch mit Quadrat-Master) |
| `export/logo-jan-google.png` | Upload-Kopie Google-Konto (identisch) |
| `export/logo-jan-handy-kontakt.png` | Upload-Kopie Handy-Kontaktbild (identisch) |
| `export/logo-jan-whatsapp-profil.png` | Upload-Kopie WhatsApp-Profil (identisch) |
| `export/logo-jan-whatsapp-status.png` | Upload-Kopie WhatsApp-Status (= Hochformat-Master) |
| `export/logo-jan-rund-1080.png` | Rundes Logo, transparenter Hintergrund, 1080 px — für Website, Signatur, Einbettung |
| `export/logo-jan-rund-512.png` | dito, 512 px |
| `export/logo-jan-rund-256.png` | dito, 256 px |
| `dokumente/logo-jan-preasentation-v02.pdf` | Präsentation, 4 Seiten — Überblick, Vorher/Nachher, WhatsApp-Einsatz |
| `dokumente/logo-jan-styleguide-v02.pdf` | Styleguide, 7 Seiten — Konstruktion, Farben, Typografie, Formate, Don'ts |
| `dokumente/AMR-Dashboard-Farbdesign.pdf` | Farbdesign-Blatt des AMR-Dashboards (1 S.) — kanonische Palette, aus der die Notiz-Farben abgeleitet sind; Kopie von `latex/AMR-Dashboard-Farbdesign.pdf`, gebaut per `make farbblatt` |
| `notizen/Design-Farben-Cover-Bus-Bot-Berg.md` | Referenz: Palette mit Herkunft, Bedeutungsebene, **Entscheidungslog** aller Änderungen — Quelle der Wahrheit |
| `notizen/Design-Farben-Cover-Bus-Bot-Berg.pdf` | generierte Ansichtsfassung der MD (6 S.) — Titelseite mit kleinem Rund-Logo und scanbarem QR-Code zu github.com/unger-robotics |
| `notizen/link.md` → `notizen/link.pdf` | Beispiel-Notiz; PDF wird per `make` gebaut |
| `Makefile` + `latex/` | pandoc/XeLaTeX-Notiz-Pipeline (AMR-Stil, acht Lua-Filter, Fonts), übernommen aus `projekts/rc-servo-roboterarm` (Stand 07.12.2026) — `make` baut jede `notizen/*.md` als PDF daneben, `make liste` zeigt die gefundenen Notizen, `make clean` löscht die PDFs. SVGs unter `images/` wandelt `make` per `rsvg-convert` in PDFs um (Querformatseite oder im Text). Details und Stolpersteine: `latex/BUILD-HINWEISE.md` |
| `latex/logo-jan-rund-512.png`, `latex/qr-github-unger-robotics.png` | Branding-Assets der Pipeline |
| `README.md` | diese Datei |

Seit 28.07.2026 bekommt **jede per `make` gebaute Notiz-PDF** automatisch
das Ecken-Branding der Farbdoku-PDF: Rund-Logo oben links, klickbarer
QR-Code zu `github.com/unger-robotics` unten rechts, je 18 pt (≈ 6,35 mm)
Randabstand, damit beide beim Druck nicht im unbedruckbaren Rand landen,
nur auf Seite 1. Es steckt im Block „Ecken-Branding" am Ende von
`latex/amr-notes-style.tex` — dort lässt es sich zentral ändern oder
entfernen.

Hinweis: Der Datei-Slug `bus-bot-berg` stammt aus der ersten
Wortsatz-Fassung und bleibt aus Kontinuitätsgründen bestehen.
Der Tippfehler „preasentation" in den PDF-Namen ist von v01 geerbt
und absichtlich beibehalten.

## Schnellanleitung

Profilbild setzen: die passende Datei aus `export/` unverändert
hochladen — alle Plattformen beschneiden rund, das Quadrat ist dafür
gebaut. WhatsApp-Status/Story: `logo-jan-whatsapp-status.png`.
Überall dort, wo KEIN automatischer Kreisbeschnitt passiert (Website,
Dokumente, Signatur), die fertig runden `logo-jan-rund-*.png` mit
transparentem Hintergrund verwenden.

Dazu die WhatsApp-Info-Zeile (64 Zeichen, spiegelt das Logo Zeile
für Zeile):

> Schrauben. Coden. Stemmen. Laufen. Stock & Klinge. Status: grün.

## Kennwerte

| Was | Wert |
|---|---|
| Farben | Basis `#0B131E` · Rot `#C1121F` · Cyan `#00E5FF` · Terminal-Grün `#00FF00` (LEDs) · Weiß (Binärstreifen a165, Diagonale a90) |
| Hierarchie (rel. Zeilenhöhen) | BUS 1,00 · ROBOTER 0,48 · KRAFT & AUSDAUER 0,44 · STOCK & KLINGE 0,34 |
| Konstruktion | Diagonale 32° durch die Bildmitte, Knockout Cyan/Basis, rechtsbündige Spalte, LED-Quadrate 41 px (Quadrat) / 70 px (Status) |
| Binärstreifen | ASCII-Code der vier Zeilen (8 Bit je Zeichen), kein Dekocode |
| Fonts | Oswald Bold/Medium + JetBrains Mono (Google Fonts, SIL OFL) |
| Lesbarkeit | ab ca. 360 px Kreis alle vier Zeilen, 160 px BUS + ROBOTER, 48 px nur Farbe/Struktur [Render-Simulation] |

## Wo steht was?

Konstruktions- und Verwendungsregeln: **Styleguide** (`dokumente/`, S. 2, 5, 7).
Warum etwas so ist, wie es ist — inklusive aller verworfenen
Varianten (WhatsApp-Grün, B-Alliteration, BERG/BARBELL, BASTON &
BLADE …): **Entscheidungslog in `notizen/Design-Farben-Cover-Bus-Bot-Berg.md`**. Bei künftigen
Änderungen dort fortschreiben.

---
*README erstellt am 28.07.2026, Ordnerstruktur am 07.12.2026 überarbeitet, ohne Erklär-Module (Minimal-Set:
Ehrlichkeit + Quellen-Traceability). Quellen: Styleguide v02,
Farb-Doku v02.3, Entscheidungen aus der Design-Session vom 28.07.2026.*
