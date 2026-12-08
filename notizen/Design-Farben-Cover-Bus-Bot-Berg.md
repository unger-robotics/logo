---
title: Design-Farben — Cover/Logo „Bus. Roboter. Kraft & Ausdauer. Stock & Klinge.“
type: referenz
projekt: cover-bus-bot-berg
geändert: 2026-12-08 (v08 — Kleinform mit größeren Piktogrammen, Favicon, Titelflächen; großes Logo weiter v07; ausführliche Fassung der Farb-Doku im ersten Git-Commit)
tags: [design, farben, cover, logo, whatsapp, github]
quellen:
  - AMR-Dashboard Design-Tokens
  - Sport-Urlaub-2026-Competa.pdf (Text-Spans, PyMuPDF)
  - Chat-Brainstorming 2026-07-28
  - WCAG-2-Kontrastformel (eigene Rechnung)
---

# Design-Farben — Cover/Logo „Bus. Roboter. Kraft & Ausdauer. Stock & Klinge.“

Stand v08 (08.12.2026), das große Logo bleibt v07. Master sind die Vektordateien
`master/logo-jan-quadrat.svg` (1080×1080, kreissicher, Schutzzone r=505),
`master/logo-jan-status.svg` (1080×1920), `master/logo-jan-rund.svg`
(Kreisbeschnitt), die Kleinform `master/logo-jan-rund-klein.svg` und das
Favicon `master/logo-jan-favicon.svg`. Die PNG-Master
`master/cover-bus-bot-berg-final-{quadrat,status}.png` sind daraus gerendert.
Einsatz als allgemeines Logo (GitHub, Google-Konto, Handy-Kontakt, WhatsApp).
Eigenständig daneben: `master/plakette-jan.svg` (siehe Plakette). Alle
Piktogramme liegen einzeln als `master/piktogramm-*.svg`: Obus, Kettlebell,
Stock und Klinge, Roboterarm (wie im Logo) sowie Diagnose, Datenbus und
Mechanik (Plakette); Logo-Obus, Plakette und Piktogramme erzeugt
`skripte/obus_beruf.py`.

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
(Obus, Roboterarm) in Cyan auf Basis; Basis + Cyan = Robotik (AMR),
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
| **BUS.**              | Beruf      | Obus – Beruf: Kfz-Mechaniker für Obusse und Dieselbusse, Meister im Kraftfahrzeugtechniker-Handwerk | Obus, Seitenansicht, Fahrtrichtung rechts, Stromabnehmer am Fahrdraht |
| **ROBOTER.**          | Technik    | AMR-Projekt, Fahrzeugtechnik          | Knickarm mit Greifer     |
| **KRAFT & AUSDAUER.** | Sport      | Eisen + Laufen, OCR, Triathlon, Hyrox | Kettlebell und Pulslinie |
| **STOCK & KLINGE.**   | Kampfkunst | Filipino Martial Arts (Kali)          | Stock und Klinge gekreuzt |

- Diagonale 32,2° durch die Bildmitte (wie bis v02); Sport-Paar oben
  links, Technik-Paar unten rechts. Jedes Paar steht mittig in seiner
  Halbscheibe, die beiden Piktogramme parallel zur Diagonale versetzt;
  Kettlebell, Stock und Klinge und Roboterarm wie bis v06, der Obus seit v07
  aus der Punktsymmetrie gelöst (siehe unten). Kein Text im Logo, keine
  LED-Quadrate.
- Obus: Fahrtrichtung rechts, die Türseite zum Betrachter (im Rechtsverkehr
  rechts). Stangenfuß zwischen Fahrzeugmitte und hinterem Drittel, Stange
  schräg nach hinten oben (links oben), Schleifschuh am Fahrdraht; in der
  Seitenansicht decken sich beide Stangen und beide Drähte, sichtbar ist je
  eins. Strich 14 px wie die Pulslinie. Gegenüber dem v05-Bus 75 px nach
  rechts und 30 px nach unten verschoben, Größe gleich. Abstand zum
  Code-Streifen 47 px (Regel: oben mindestens 44 px, unten mindestens 22 px
  vom Streifen), 55 px zum Roboterarm, äußerster Punkt r = 442 px
  [messung: Render 1080 px].
- Piktogramme als eigene Vektorformen; Code-Zeilen in JetBrains Mono.

## Plattform-Regel

Überall dieselbe Datei — nie neu zuschneiden, nie umfärben, keine
Dark-Mode-Variante. Nur Kleinform und Favicon, sonst keine Varianten. Mit v07
Profilbilder neu hochladen (Obus fährt nach rechts); v08 ändert sie nicht.

| Einsatz                                              | Datei                                        |
|------------------------------------------------------|----------------------------------------------|
| GitHub, Google-Konto, Handy-Kontakt, WhatsApp-Profil | `export/logo-jan-{github,google,handy-kontakt,whatsapp-profil}.png` |
| WhatsApp-Status/Story                                | `export/logo-jan-whatsapp-status.png`        |
| ohne Kreisbeschnitt (Website, Signatur, Doku)        | `export/logo-jan-rund-{1080,512,256}.png`    |
| unter 160 px oder 15 mm (Notizkopf)                  | `export/logo-jan-rund-klein-{256,128,64}.png`, `export/logo-jan-rund-klein.pdf` |
| unter 48 px (Browser-Tab)                            | `export/logo-jan-favicon-{48,32,16}.png`, Website-Satz in `formate/website/` |
| Beamer, GitHub, Website, Deckblatt, Schild, Vorstellung | `formate/`, Übersicht in `formate/LIESMICH.md` |
| Druck, beliebige Größe                               | `master/logo-jan-{quadrat,status,rund,rund-klein,favicon}.svg` |

Lesbarkeit [messung: Render]: alle vier Piktogramme bis etwa 64 px Kreis
unterscheidbar, auch im Notiz-Kopf (10,6 mm, dort die Kleinform); Stromabnehmer
und Fahrdraht bis 96 px klar, bei 64 px als Strich über dem Dach. Kontrast
[eigene Rechnung, WCAG 2]: Cyan auf Basis 12,1:1, Linienrot auf Basis
4,96:1, Basis auf Rot 3,0:1.

Status-Spruch (WhatsApp-Info, liest das Logo als zwei Seiten einer Medaille:
Sport mit Kettlebell und Klinge, Technik mit Obus und Roboterarm):

> Two sides, one medal: iron & blade. Trolleybus & robot.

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
| 07.12.2026 | v06: Obus statt Bus, in Logo und Plakette Fahrtrichtung links | Obus für den Beruf (Kfz-Mechaniker für Obusse und Dieselbusse) statt „ÖPNV“; gespiegelt, weil Stange und Draht über dem Heck an den Code-Streifen stießen |
| 07.12.2026 | v06: ein Stromabnehmer, ein Fahrdraht statt zwei Stangen an zweipoliger Fahrleitung | Seitenansicht: beide Stangen und Drähte decken sich (Entscheidung nach Entwurf) |
| 07.12.2026 | v06: drei Berufs-Piktogramme Diagnose, Datenbus, Mechanik | Beruf als drei Ebenen: vom Laptop über den CAN-Bus zum Zahnrad |
| 07.12.2026 | v06: Diagnose nur Laptop, ohne Kabel und ohne CAN-Signal | Stecker las sich als Maus, Signal überfrachtete den Bildschirm |
| 07.12.2026 | v06: Datenbus mit SG1 bis SG4, zwei Datenleitungen, ohne Abschlusswiderstände | Vernetzung über CAN lesbar; Widerstände wirkten wie Endkappen |
| 07.12.2026 | v06: Plakette mit Beruf-Gruppe statt Werkstatt, rechts unter dem Obus; Roboter-Gruppe in die Bahnschleife | Beruf als Gruppe wie Kali und Sport; nah am Obus, Bahn endet beim Beruf |
| 07.12.2026 | v06: Figur ohne Stock, grüßt mit erhobener Hand; roter Laptop auf dem Werkstattwagen | Stock vor dem Obus las sich wie Winken; Laptop ist das Gerät (Rot) |
| 07.12.2026 | v06: Diagnose-Laptop Rot, Zahnradpaar Cyan | Laptop ist das Gerät der Beruf-Gruppe, wie in der Szene am Obus |
| 08.12.2026 | v07: Obus zurückgespiegelt, Fahrtrichtung rechts, 75 px nach rechts und 30 px nach unten; ersetzt „Fahrtrichtung links“ | Türseite: im Rechtsverkehr liegen die Fahrgasttüren rechts, der v06-Obus zeigte die linke Seite mit Türen |
| 08.12.2026 | v07: Diagnose-Laptop mit Rechtecksignal (drei Pulse, Cyan, Strich 6); ersetzt „Diagnose nur Laptop“ | leerer Bildschirm las sich als „Computer“; Cyan und dünn nach Testansicht (Entwurf in Code-Grün) |
| 08.12.2026 | v07: Übersetzung als i = z2/z1, das kleine Rad (z1 = 8) treibt das große (z2 = 12), i = 1,5 | übliche Notation mit Rad 1 als treibendem Rad; Zeichnung unverändert |
| 08.12.2026 | v07: Datenbus in der Plakette größer, Strich kräftiger, ohne SG-Beschriftung | wirkte leichter als Laptop und Zahnräder; Beschriftung in Kali-Ziffergröße passte nicht in die Kästen |
| 08.12.2026 | v08: Kleinform mit größeren Piktogrammen (Kettlebell mit Puls, Stock und Klinge +32 %, Obus +30 %, Roboterarm +36 %); ersetzt die Kleinform v05/v07 | der Platz des Code-Streifens war ungenutzt; bei 32 px klarer [messung: Render] |
| 08.12.2026 | v08: Favicon `logo-jan-favicon.svg` nur mit Kettlebell und Obus, unter 48 px | vier Piktogramme verschwimmen bei 16 px; eine Form je Seite. Obus vereinfacht, ohne Türen |
| 08.12.2026 | v08: Titelflächen für Beamer 16:9, GitHub, Website und Deckblatt in `formate/` | Aufbau wie die Titelseite des Styleguides: Titel weiß auf Rot, Medaille auf Basis |
| 08.12.2026 | v08: Plakette mit neuer Medaille, als Schild 320 × 200 mm, im GitHub-Profil und als Vorstellungsfolie | die Plakette hatte bisher keinen Einsatz |
| 08.12.2026 | v08: Beamer-Inhaltsfolie hell: Weiß, Text `#1A2430`, Titel Basis, Aufzählung `#007A99`, Fuß `#5C6E82` (Notiz-Farben); Titelfolie bleibt Rot, Vorstellung Basis | Inhalt auf Hell liest sich im Hörsaal besser; Kontrast auf Weiß 15,7:1, 4,95:1, 5,2:1 [eigene Rechnung, WCAG 2] |
| 08.12.2026 | Kein Ortsbezug: [Ort] aus Texten, Mastern (Beschreibung) und den v08-PDFs entfernt; `dokumente/` nur noch v08, ältere PDFs und Generatoren nur in der Git-Historie | Logo und Profil ohne Wohnort; alte Fassungen werden nicht mehr gebraucht |
| 08.12.2026 | Obus – Beruf überall „Kfz-Mechaniker für Obusse und Dieselbusse, Meister im Kraftfahrzeugtechniker-Handwerk“; ersetzt „Kfz-Mechatroniker (Meister)“ und „Kfz-Meister“ (in den v08-PDFs mit „—“, „–“ fehlt in deren Schrift) | Beruf: Kfz-Mechaniker in der Buswerkstatt eines Verkehrsbetriebs; Abschluss: Meistertitel im Kraftfahrzeugtechniker-Handwerk |
| 08.12.2026 | Plakette v08: Figur mit Laptop am Wagen rechts neben die Front des Obus, Kabel durch Tür 1 zur Diagnosebuchse am Fahrerarbeitsplatz; Maßstab und Bahnende wandern mit (`FIGUR_DX` in `obus_beruf.py`) | die OBD-Buchse sitzt am Fahrerarbeitsplatz, nicht am Heck; neben der Front verdeckt die Szene den Obus nicht |
| 08.12.2026 | Status-Spruch „Two sides, one medal: iron & blade. Trolleybus & robot.“; ersetzt „Schrauben. Coden. Stemmen. Laufen. Stock & Klinge. Status: grün.“; im Styleguide v08 auf S. 8, in der Präsentation v08 auf S. 2 | Spruch folgt der Medaille wie das Logo seit v04: eine Zeile je Seite statt fünf Tätigkeiten |

Verworfene Farben: Ziegelrot `#A83028`, Slate `#111820`, Off-White
`#F0EDE7`, Lime `#00FF66` (für das Logo verworfen, im Dashboard weiter
`--green`), WhatsApp-Grün `#25D366`, Panel `#101E2B`, Orange `#FF8A3D`.

## Plakette

`master/plakette-jan.svg` (1600×1000, PNG in `export/`), Stand v08
(08.12.2026), nach dem Muster der Pioneer-Plakette, eigenständig neben dem
Logo:

- **Einheit:** unten rechts ein Bit: zwei Kreise mit 0 und 1, verbunden wie
  die zwei Zustände des Wasserstoffs bei Pioneer.
- **Karte:** das Kali Clock System, zerlegt in zwei Teile. Die Uhr wie in der
  Vorlage aus dem Urlaub 2026: Pfeile nach außen nur an den Stunden mit
  Zahl, Linien 1–7, 11–5 und 3–9 durch die Mitte, 12–6 gestrichelt; du
  stehst in der Mitte, der Zeiger zeigt auf 12 = vorn. Daneben die
  Schrittarbeit als Koordinatensystem: vorderes Dreieck (Cyan), Querlinie
  (Weiß), hinteres Dreieck (Linienrot).
- **Maßstab:** oben rechts ein Obus (Umriss, Fahrtrichtung rechts wie im
  Logo, ein Stromabnehmer am Fahrdraht), rechts neben seiner Front eine Figur.
  Sie grüßt mit erhobener Hand wie bei Pioneer; links neben ihr ein roter
  Laptop auf dem Werkstattwagen, ein Kabel führt durch Tür 1 zur
  Diagnosebuchse (OBD) am Fahrerarbeitsplatz. Der Laptop am Wagen ist von der
  Seite zu sehen und bleibt ohne Signal.
- **Beruf:** rechts unter dem Obus als Dreieck: oben Diagnose (Laptop Rot,
  Rechtecksignal Cyan), unten links Datenbus (CAN-Bus mit zwei
  Datenleitungen und vier Steuergeräten, Cyan; in der Plakette ohne
  Beschriftung SG1 bis SG4), unten rechts Mechanik (Zahnradpaar, gleicher
  Modul: das kleine Rad z1 = 8 treibt das große z2 = 12, i = z2/z1 = 12/8 =
  1,5 ins Langsame, Cyan). Kette: Laptop → Datenbus → Steuergeräte → Motor
  und Getriebe.
- **Roboter:** in der Bahnschleife unten links der Roboterarm (Cyan) und das
  Wort ROBOTER, je Zeile links Hex, in der Mitte der Buchstabe (Cyan), rechts
  Binär (`0x52  R  0b0101.0010`).
- **Gruppen:** Kali als Dreieck (Stock und Klinge, Uhr, Schrittarbeit), Sport
  in der Mitte als Dreieck (Kettlebell mit Pulslinie, Hindernislauf,
  Triathlon; Mitte Yoga), Roboter und Beruf. Alle Piktogramme etwa gleich
  hoch; groß ist nur der Obus als Maßstab.
- **Farbregel:** Rot markiert je Gruppe das Gerät (Klinge, Kettlebell, Wand,
  Rad, Matte, Laptop der Diagnose; in der Szene der Laptop am Wagen), alles andere ist Cyan
  oder Weiß. Gefüllte rote Flächen in `#C1121F`, dünne rote Linien (Rad,
  hinteres Dreieck) in Linienrot `#EE4451`. Die Logo-Regel „Rot = Sport,
  Cyan = Technik“ gilt in der Plakette nicht; die Legende steht im
  Styleguide.
- **Bahn:** eine Freihandkurve vom Logo unten links (Medaille mit der
  Kleinform) um die Roboter-Gruppe, unter Kali durch, um die Sport-Gruppe
  herum, an der Beruf-Gruppe vorbei zur Figur neben dem Obus.

Künftige Änderungen am Logo hier eintragen.
