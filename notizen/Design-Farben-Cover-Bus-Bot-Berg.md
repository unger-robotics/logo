---
title: Design-Farben — Cover/Logo „Bus. Roboter. Kraft & Ausdauer. Stock & Klinge."
type: referenz
projekt: cover-bus-bot-berg
erstellt: 2026-07-28
geändert: 2026-12-07 (Logo v04 mit Piktogrammen, Plakette ergänzt; ausführliche Fassung der Farb-Doku im ersten Git-Commit)
tags: [design, farben, cover, logo, whatsapp, github]
quellen:
  - AMR-Dashboard Design-Tokens
  - Sport-Urlaub-2026-Competa.pdf (Text-Spans, PyMuPDF)
  - Chat-Brainstorming 2026-07-28
  - WCAG-2-Kontrastformel (eigene Rechnung)
---

# Design-Farben — Cover/Logo „Bus. Roboter. Kraft & Ausdauer. Stock & Klinge."

Stand v04 (07.12.2026). Master sind die Vektordateien
`master/logo-jan-quadrat.svg` (1080×1080, kreissicher, Schutzzone r=505),
`master/logo-jan-status.svg` (1080×1920) und `master/logo-jan-rund.svg`
(Kreisbeschnitt). Die PNG-Master
`master/cover-bus-bot-berg-final-{quadrat,status}.png` sind daraus gerendert.
Einsatz als allgemeines Logo (GitHub, Google-Konto, Handy-Kontakt, WhatsApp).
Eigenständig daneben: `master/plakette-jan.svg` (siehe Plakette).

## Palette

| Farbe         | Hex       | Verwendung                                   | Herkunft                                             |
|---------------|-----------|----------------------------------------------|------------------------------------------------------|
| Basis         | `#0B131E` | untere Zone, Piktogramme auf Rot             | AMR-Dashboard-Basiston                               |
| Rot           | `#C1121F` | obere Zone, ROBOTER-Buchstaben unten         | Sport-Urlaub-PDF Cómpeta [messung: PyMuPDF]          |
| Cyan          | `#00E5FF` | Piktogramme unten                            | AMR-Dashboard-Akzent                                 |
| Terminal-Grün | `#00FF00` | Binärwerte auf der dunklen Seite (bis v03 LED-Quadrate) | Entscheidung 28.07.2026, ersetzt `#25D366`           |
| Weiß          | `#FFFFFF` | Hex-Werte, Trennlinie (Alpha 90)             | Titelfarbe im Sport-Urlaub-PDF                       |

Bedeutung: zwei Seiten einer Medaille. Oben links Sport (Kettlebell mit
Pulslinie, gekreuzte Stock und Klinge) in Basis auf Rot, unten rechts Technik
(Bus, Roboterarm) in Cyan auf Basis; Basis + Cyan = Robotik (AMR),
Rot = Sport. Auf der Diagonale steht das Wort
ROBOTER als Code, je Buchstabe ein Byte: auf der roten Seite der Hex-Wert
(weiß), auf der dunklen der Binärwert (Terminal-Grün) und darunter der
Buchstabe in Rot (in der Plakette Cyan):

| Buchstabe | Hex    | Binär         |
|:---------:|:------:|:-------------:|
| R | `0x52` | `0b0101.0010` |
| O | `0x4F` | `0b0100.1111` |
| B | `0x42` | `0b0100.0010` |
| O | `0x4F` | `0b0100.1111` |
| T | `0x54` | `0b0101.0100` |
| E | `0x45` | `0b0100.0101` |
| R | `0x52` | `0b0101.0010` |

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
Dark-Mode-Variante. Seit v03 neue Aufteilung, Profilbilder neu hochladen.

| Einsatz                                              | Datei                                        |
|------------------------------------------------------|----------------------------------------------|
| GitHub, Google-Konto, Handy-Kontakt, WhatsApp-Profil | `export/logo-jan-{github,google,handy-kontakt,whatsapp-profil}.png` |
| WhatsApp-Status/Story                                | `export/logo-jan-whatsapp-status.png`        |
| ohne Kreisbeschnitt (Website, Signatur, Doku)        | `export/logo-jan-rund-{1080,512,256}.png`    |
| Druck, beliebige Größe                               | `master/logo-jan-{quadrat,status,rund}.svg`  |

Lesbarkeit [messung: Render]: alle vier Piktogramme bis etwa 64 px Kreis
unterscheidbar, auch im Notiz-Kopf (10,6 mm). Kontrast [eigene Rechnung,
WCAG 2]: Cyan auf Basis 12,1:1, Basis auf Rot 3,0:1.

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

Verworfene Farben: Ziegelrot `#A83028`, Slate `#111820`, Off-White
`#F0EDE7`, Lime `#00FF66`, WhatsApp-Grün `#25D366`, Panel `#101E2B`,
Orange `#FF8A3D`.

## Plakette

`master/plakette-jan.svg` (1600×1000, PNG in `export/`), nach dem Muster der
Pioneer-Plakette, eigenständig neben dem Logo:

- **Einheit:** unten rechts, als Gegenstück zum Logo unten links, ein Bit:
  zwei Kreise mit 0 und 1, verbunden wie die zwei Zustände des Wasserstoffs
  bei Pioneer.
- **Karte:** das Kali Clock System, zerlegt in zwei Teile. Die Uhr wie in der
  Vorlage aus dem Urlaub 2026: Pfeile nach außen nur an den Stunden mit
  Zahl, Linien 1–7, 11–5 und 3–9 durch die Mitte, 12–6 gestrichelt; du
  stehst in der Mitte, der Zeiger zeigt auf 12 = vorn. Daneben die
  Schrittarbeit als Koordinatensystem (Achsen, Raster, gestrichelte
  Diagonalen, idealisiert 45° wie in der Fußarbeit-Skizze): vorderes
  Dreieck (Cyan), Querlinie (Weiß), hinteres Dreieck (Rot).
- **Maßstab:** oben rechts eine Figur mit erhobenem Stock vor einem Stadtbus.
- **Code:** rechts das Wort ROBOTER in Cyan, je Zeile links Hex, in der
  Mitte der Buchstabe, rechts Binär (`0x52  R  0b0101.0010`); links daneben der
  Roboterarm (Cyan).
- **Gruppen:** Kali als Dreieck (oben Stock und Klinge, unten links die Uhr,
  unten rechts die Schrittarbeit), Sport in der Mitte als Dreieck (oben
  Kettlebell mit Pulslinie für Kraft und Ausdauer, unten links Hindernislauf
  mit Figur über einer Wand, unten rechts Triathlon als Dreieck aus Rad,
  Wellen und Läufer; in der Mitte Mobilität als Yoga im Schneidersitz) und
  Roboter (Roboterarm und Tabelle). Rot sind Klinge, Kettlebell, Wand, Rad und
  Yogamatte, der Rest Cyan. Alle Piktogramme etwa gleich hoch; groß ist nur
  der Bus als Maßstab.
- **Bahn:** eine Freihandkurve vom Logo unten links („Sonne“) zur Figur am
  Bus; sie führt unter der Kali-Gruppe durch, um die Sport-Gruppe herum und
  links an der Roboter-Gruppe entlang. Der Bus steht nur einmal, groß als
  Maßstab.

Künftige Änderungen am Logo hier eintragen.
