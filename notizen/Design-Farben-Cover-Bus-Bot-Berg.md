---
title: Design-Farben — Cover/Logo „Bus. Roboter. Kraft & Ausdauer. Stock & Klinge.“
type: referenz
projekt: cover-bus-bot-berg
erstellt: 2026-07-28
geändert: 2026-12-07 (Logo und Plakette v05 mit Linienrot, Kleinform und Werkstatt-Gruppe; ausführliche Fassung der Farb-Doku im ersten Git-Commit)
tags: [design, farben, cover, logo, whatsapp, github]
quellen:
  - AMR-Dashboard Design-Tokens
  - Sport-Urlaub-2026-Competa.pdf (Text-Spans, PyMuPDF)
  - Chat-Brainstorming 2026-07-28
  - WCAG-2-Kontrastformel (eigene Rechnung)
---

# Design-Farben — Cover/Logo „Bus. Roboter. Kraft & Ausdauer. Stock & Klinge.“

Stand v05 (07.12.2026). Master sind die Vektordateien
`master/logo-jan-quadrat.svg` (1080×1080, kreissicher, Schutzzone r=505),
`master/logo-jan-status.svg` (1080×1920), `master/logo-jan-rund.svg`
(Kreisbeschnitt) und die Kleinform `master/logo-jan-rund-klein.svg`. Die PNG-Master
`master/cover-bus-bot-berg-final-{quadrat,status}.png` sind daraus gerendert.
Einsatz als allgemeines Logo (GitHub, Google-Konto, Handy-Kontakt, WhatsApp).
Eigenständig daneben: `master/plakette-jan.svg` (siehe Plakette).

## Palette

| Farbe         | Hex       | Verwendung                                   | Herkunft                                             |
|---------------|-----------|----------------------------------------------|------------------------------------------------------|
| Basis         | `#0B131E` | untere Zone, Piktogramme auf Rot             | AMR-Dashboard-Basiston                               |
| Rot (Fläche)  | `#C1121F` | obere Zone; Flächen und alles auf Weiß; Geräte der Plakette | Sport-Urlaub-PDF Cómpeta [messung: PyMuPDF]          |
| Linienrot     | `#EE4451` | ROBOTER-Buchstaben unten, dünne rote Linien der Plakette; Text und Linien auf Dunkel | aus `#C1121F` aufgehellt, gleicher Farbton (355°) [eigene Rechnung] |
| Cyan          | `#00E5FF` | Piktogramme unten                            | AMR-Dashboard-Akzent                                 |
| Terminal-Grün | `#00FF00` | nur Binärwerte, in Logo und Plakette (bis v03 LED-Quadrate) | Entscheidung 28.07.2026, ersetzt `#25D366`           |
| Weiß          | `#FFFFFF` | Hex-Werte, Trennlinie (Alpha 90)             | Titelfarbe im Sport-Urlaub-PDF                       |

Bedeutung: zwei Seiten einer Medaille. Oben links Sport (Kettlebell mit
Pulslinie, gekreuzte Stock und Klinge) in Basis auf Rot, unten rechts Technik
(Bus, Roboterarm) in Cyan auf Basis; Basis + Cyan = Robotik (AMR),
Rot = Sport. Auf der Diagonale steht das Wort
ROBOTER als Code, je Buchstabe ein Byte: auf der roten Seite der Hex-Wert
(weiß), auf der dunklen der Binärwert (Terminal-Grün) und darunter der
Buchstabe in Linienrot, JetBrains Mono Bold (in der Plakette Cyan):

| Buchstabe | Hex    | Binär         |
|:---------:|:------:|:-------------:|
| R | `0x52` | `0b0101.0010` |
| O | `0x4F` | `0b0100.1111` |
| B | `0x42` | `0b0100.0010` |
| O | `0x4F` | `0b0100.1111` |
| T | `0x54` | `0b0101.0100` |
| E | `0x45` | `0b0100.0101` |
| R | `0x52` | `0b0101.0010` |

Rot und Grün haben je zwei Rollen [eigene Rechnung, WCAG 2]:

- **Rot:** `#C1121F` für Flächen und auf Weiß (6,2:1), auf Basis nur 3,0:1.
  Linienrot `#EE4451` für Text und dünne Linien auf Dunkel: 4,96:1 auf
  `#0B131E`, 4,56:1 auf `#111C2B`, 4,74:1 auf `#0E1826`. Nicht auf Weiß
  (3,76:1) und nicht auf `#1D2C40` (3,75:1).
- **Grün:** `#00FF00` ist das Code-Grün, nur für Binärwerte. `#00FF66` bleibt
  `--green` im Dashboard (positiv, Praxis). Nicht vereinheitlichen.

Abgeleitete Farben der Notizen (`latex/amr-notes-style.tex`, heller Grund):
ein Rot `amrred` = `#C1121F` für Tags und Gefahr-Kästen; Code-Farben
`#0A813A` (Zeichenkette) und `#B1560E` (Zahl) als abgedunkelte Ableger von
`amrgreen` `#0B8A3E` und `amrorange` `#C25E0F`, die auf dem Code-Panel
`#F2F6FA` nur 4,1:1 und 3,95:1 erreichen, die Ableger 4,6:1.

## Wortsatz und Konstruktion

| Zeile                 | Bereich    | Steht für                             | Piktogramm               |
|-----------------------|------------|---------------------------------------|--------------------------|
| **BUS.**              | Beruf      | Busmechaniker                         | Stadtbus, Seitenansicht  |
| **ROBOTER.**          | Technik    | AMR-Projekt, Fahrzeugtechnik          | Knickarm mit Greifer     |
| **KRAFT & AUSDAUER.** | Sport      | Eisen + Laufen, OCR, Triathlon, Hyrox | Kettlebell und Pulslinie |
| **STOCK & KLINGE.**   | Kampfkunst | Filipino Martial Arts (Kali)          | Stock und Klinge gekreuzt |

- Diagonale 32,2° durch die Bildmitte (wie bis v02); Sport-Paar oben
  links, Technik-Paar unten rechts. Jedes Paar steht mittig in seiner
  Halbscheibe, die beiden Piktogramme parallel zur Diagonale versetzt; alle
  vier liegen punktsymmetrisch zur Bildmitte. Kein Text im Logo, keine
  LED-Quadrate.
- Piktogramme als eigene Vektorformen; Code-Zeilen in JetBrains Mono.

## Plattform-Regel

Überall dieselbe Datei — nie neu zuschneiden, nie umfärben, keine
Dark-Mode-Variante. Nur die Kleinform, sonst keine Varianten. Seit v05
Profilbilder neu hochladen (Buchstaben in Linienrot).

| Einsatz                                              | Datei                                        |
|------------------------------------------------------|----------------------------------------------|
| GitHub, Google-Konto, Handy-Kontakt, WhatsApp-Profil | `export/logo-jan-{github,google,handy-kontakt,whatsapp-profil}.png` |
| WhatsApp-Status/Story                                | `export/logo-jan-whatsapp-status.png`        |
| ohne Kreisbeschnitt (Website, Signatur, Doku)        | `export/logo-jan-rund-{1080,512,256}.png`    |
| unter 160 px oder 15 mm (Notizkopf, Favicon)         | `export/logo-jan-rund-klein-{256,128,64}.png`, `export/logo-jan-rund-klein.pdf` |
| Druck, beliebige Größe                               | `master/logo-jan-{quadrat,status,rund,rund-klein}.svg` |

Lesbarkeit [messung: Render]: alle vier Piktogramme bis etwa 64 px Kreis
unterscheidbar, auch im Notiz-Kopf (10,6 mm, dort die Kleinform). Kontrast
[eigene Rechnung, WCAG 2]: Cyan auf Basis 12,1:1, Linienrot auf Basis
4,96:1, Basis auf Rot 3,0:1.

Status-Spruch (WhatsApp-Info, spiegelt das Logo Zeile für Zeile):

> Schrauben. Coden. Stemmen. Laufen. Stock & Klinge. Status: grün.

## Entscheidungslog

| Datum      | Entscheidung                          | Grund                                                              |
|------------|---------------------------------------|--------------------------------------------------------------------|
| 28.07.2026 | Grün `#00FF00` statt `#25D366`        | lebendiger, Lesart „Code läuft"; Kontrast auf Rot 4,5:1 statt 3,1:1 |
| 28.07.2026 | Größen-Hierarchie statt gleicher Satzbreite | BUS voran, Rest gestuft                                      |
| 28.07.2026 | KRAFT & AUSDAUER statt BERG & BARBELL | Kategorien statt Objekte; B-Alliteration damit aufgegeben          |
| 28.07.2026 | STOCK & KLINGE statt BASTON & BLADE   | deutsch, deckt alle Klingenwaffen, steht wörtlich im Status-Spruch |
| 28.07.2026 | ROBOTER statt BOT/ROBOT               | durchgehend deutsch, keine Chatbot-Doppeldeutigkeit                |
| 07.12.2026 | v03: Trennlinie 10° zwischen den Paaren, Technik auf Rot, Sport auf Basis | zwei Seiten einer Medaille; kleine Zeilen in Cyan auf Basis 12,1:1 statt dunkel auf Rot 3,0:1 |
| 07.12.2026 | SVG als Master, PNGs daraus gerendert | Druck und kleine Größen ohne Rasterverlust                         |
| 07.12.2026 | weiße Schrift auf Rot verworfen       | gut lesbar, passt aber nicht zur Palette                           |
| 07.12.2026 | v04: Piktogramme statt Text, ohne LED-Quadrate, Diagonale wieder 32,2°; Sport auf Rot, Technik auf Basis | in jeder Größe erkennbar; steile Diagonale gibt mehr Biss; Farben wieder wie ihre Herkunft |
| 07.12.2026 | Code nur noch „ROBOTER“: Hex weiß auf Rot, Binär grün und Buchstabe Cyan auf Basis | lesbar statt Dekor; Schreibweise 0x52 und 0b0101.0010 |
| 07.12.2026 | ROBOTER-Buchstaben im Logo Rot statt Cyan | nach Testansicht entschieden; Kontrast auf Basis 3,0:1, Hex und Binär tragen die Lesbarkeit |
| 07.12.2026 | Master-SVGs ohne feste `width`/`height`, nur `viewBox` | skalieren mit dem Container; Rendering per `rsvg-convert` unverändert |
| 07.12.2026 | E1: Rot in zwei Rollen, Linienrot `#EE4451` neben Flächenrot `#C1121F` | `#C1121F` erreicht auf `#0B131E` nur 3,0:1; Linienrot 4,96:1, gleicher Farbton |
| 07.12.2026 | E2: Grün in zwei Rollen, `#00FF00` nur Binärwerte, `#00FF66` bleibt `--green` | Code-Grün und Dashboard-Grün haben verschiedene Aufgaben |
| 07.12.2026 | E3: ein Rot in den Notizen (`amrred` = `#C1121F`, `#C21E3C` entfällt) | Rot nur für Tags und Gefahr; Haken grün, Code-Kommentare `amrmut` kursiv |
| 07.12.2026 | v05: ROBOTER-Buchstaben im Logo Linienrot `#EE4451`, JetBrains Mono Bold | ersetzt die Zeile „Rot statt Cyan“ oben: 4,96:1 statt 3,0:1, Bold trägt in kleinen Größen |
| 07.12.2026 | v05: Kleinform `logo-jan-rund-klein.svg` ohne Code-Streifen | unter 160 px oder 15 mm ist der Streifen nur Textur; Diagonale bleibt als Linie |
| 07.12.2026 | Plakette v05: Werkstatt-Gruppe (Ring-Maul-Schlüssel, CAN-Signal) | der Beruf kam nur als Bus-Umriss vor; Schlüssel rot als Gerät, CAN in Cyan |
| 07.12.2026 | Plakette v05: Figur mit Stock in Grundstellung, Schlüssel in der anderen Hand | erhobener Stock zum Bus las sich wie Winken |

Verworfene Farben: Ziegelrot `#A83028`, Slate `#111820`, Off-White
`#F0EDE7`, Lime `#00FF66` (für das Logo verworfen, im Dashboard weiter
`--green`), WhatsApp-Grün `#25D366`, Panel `#101E2B`, Orange `#FF8A3D`.

## Plakette

`master/plakette-jan.svg` (1600×1000, PNG in `export/`), Stand v05
(07.12.2026), nach dem Muster der Pioneer-Plakette, eigenständig neben dem
Logo:

- **Einheit:** unten rechts, als Gegenstück zum Logo unten links, ein Bit:
  zwei Kreise mit 0 und 1, verbunden wie die zwei Zustände des Wasserstoffs
  bei Pioneer.
- **Karte:** das Kali Clock System, zerlegt in zwei Teile. Die Uhr wie in der
  Vorlage aus dem Urlaub 2026: Pfeile nach außen nur an den Stunden mit
  Zahl, Linien 1–7, 11–5 und 3–9 durch die Mitte, 12–6 gestrichelt; du
  stehst in der Mitte, der Zeiger zeigt auf 12 = vorn. Daneben die
  Schrittarbeit als Koordinatensystem (Achsen, Raster, gestrichelte
  Diagonalen, idealisiert 45° wie in der Fußarbeit-Skizze): vorderes
  Dreieck (Cyan), Querlinie (Weiß), hinteres Dreieck (Linienrot).
- **Maßstab:** oben rechts eine Figur vor einem Stadtbus, den Stock schräg vor
  dem Körper in Grundstellung (Spitze oben, nicht zum Bus), in der anderen
  Hand einen Schraubenschlüssel.
- **Code:** rechts das Wort ROBOTER in Cyan, je Zeile links Hex, in der
  Mitte der Buchstabe, rechts Binär (`0x52  R  0b0101.0010`); links daneben der
  Roboterarm (Cyan).
- **Werkstatt:** in der Bahnschleife unten links ein Ring-Maul-Schlüssel (Rot)
  und ein CAN-Signal als Messkurve (Cyan), CAN-H und CAN-L spiegelbildlich,
  vier Bit lang. Steht für den Beruf: Kfz-Meister, Arbeit an Bussen.
- **Gruppen:** Kali als Dreieck (oben Stock und Klinge, unten links die Uhr,
  unten rechts die Schrittarbeit), Sport in der Mitte als Dreieck (oben
  Kettlebell mit Pulslinie für Kraft und Ausdauer, unten links Hindernislauf
  mit Figur über einer Wand, unten rechts Triathlon als Dreieck aus Rad,
  Wellen und Läufer; in der Mitte Mobilität als Yoga im Schneidersitz) und
  Roboter (Roboterarm und Tabelle), dazu die Werkstatt. Alle Piktogramme etwa
  gleich hoch; groß ist nur der Bus als Maßstab.
- **Farbregel:** Rot markiert je Gruppe das Gerät (Klinge, Kettlebell, Wand,
  Rad, Matte, Schraubenschlüssel), alles andere ist Cyan oder Weiß. Gefüllte
  rote Flächen in `#C1121F`, dünne rote Linien (Rad, hinteres Dreieck) in
  Linienrot `#EE4451`. Die Logo-Regel „Rot = Sport, Cyan = Technik“ gilt in
  der Plakette nicht; die Legende steht im Styleguide.
- **Bahn:** eine Freihandkurve vom Logo unten links („Sonne“) zur Figur am
  Bus; sie führt unter der Kali-Gruppe durch, um die Werkstatt und die
  Sport-Gruppe herum und links an der Roboter-Gruppe entlang. Der Bus steht nur einmal, groß als
  Maßstab.

Künftige Änderungen am Logo hier eintragen.
