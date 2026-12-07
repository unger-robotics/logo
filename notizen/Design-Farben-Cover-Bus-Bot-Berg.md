---
title: Design-Farben — Cover/Logo „Bus. Roboter. Kraft & Ausdauer. Stock & Klinge."
type: referenz
projekt: cover-bus-bot-berg
erstellt: 2026-07-28
geändert: 2026-12-07 (gekürzt aufs Wesentliche; Logo-Stand v02.3 unverändert, ausführliche Fassung im ersten Git-Commit)
tags: [design, farben, cover, logo, whatsapp, github]
quellen:
  - AMR-Dashboard Design-Tokens
  - Sport-Urlaub-2026-Competa.pdf (Text-Spans, PyMuPDF)
  - Chat-Brainstorming 2026-07-28
  - WCAG-2-Kontrastformel (eigene Rechnung)
---

# Design-Farben — Cover/Logo „Bus. Roboter. Kraft & Ausdauer. Stock & Klinge."

Master: `master/cover-bus-bot-berg-final-quadrat.png` (1080×1080,
kreissicher, Schutzzone r=505) und
`master/cover-bus-bot-berg-final-status.png` (1080×1920). Einsatz als
allgemeines Logo (GitHub, Google-Konto, Handy-Kontakt, WhatsApp).

## Palette

| Farbe         | Hex       | Verwendung                                   | Herkunft                                             |
|---------------|-----------|----------------------------------------------|------------------------------------------------------|
| Basis         | `#0B131E` | obere Zone, Knockout-Text auf Rot            | AMR-Dashboard-Basiston                               |
| Rot           | `#C1121F` | untere Zone                                  | Sport-Urlaub-PDF Cómpeta [messung: PyMuPDF]          |
| Cyan          | `#00E5FF` | Zeilen in der oberen Zone                    | AMR-Dashboard-Akzent                                 |
| Terminal-Grün | `#00FF00` | LED-Quadrate hinter allen vier Zeilen        | Entscheidung 28.07.2026, ersetzt `#25D366`           |
| Weiß          | `#FFFFFF` | Binärstreifen (Alpha 165), Diagonale (Alpha 90) | Titelfarbe im Sport-Urlaub-PDF                    |

Bedeutung: Basis + Cyan = Robotik (AMR), Rot + Weiß = Sport,
Grün = „läuft". Der Binärstreifen ist der ASCII-Code der vier Zeilen
(8 Bit je Zeichen), kein Dekocode.

## Wortsatz und Konstruktion

| Zeile                 | Bereich    | Steht für                                          | rel. Höhe |
|-----------------------|------------|----------------------------------------------------|-----------|
| **BUS.**              | Beruf      | Busmechaniker                                      | 1,00      |
| **ROBOTER.**          | Technik    | AMR-Projekt, Fahrzeugtechnik                       | 0,48      |
| **KRAFT & AUSDAUER.** | Sport      | Eisen + Laufen, OCR, Triathlon, Hyrox              | 0,44      |
| **STOCK & KLINGE.**   | Kampfkunst | Filipino Martial Arts (Kali)                       | 0,34      |

- Diagonale 32° durch die Bildmitte, Knockout Cyan/Basis,
  rechtsbündige Spalte.
- LED-Quadrate konstant groß (41 px Quadrat, 70 px Status): Bereiche
  ungleich laut, aber gleich aktiv.
- Fonts: Oswald Bold/Medium (Zeilen), JetBrains Mono (Binärstreifen),
  AMR-Dashboard-Fontpaar.

## Plattform-Regel

Überall dieselbe Datei — nie neu zuschneiden, nie umfärben, keine
Dark-Mode-Variante.

| Einsatz                                              | Datei                                        |
|------------------------------------------------------|----------------------------------------------|
| GitHub, Google-Konto, Handy-Kontakt, WhatsApp-Profil | `export/logo-jan-{github,google,handy-kontakt,whatsapp-profil}.png` |
| WhatsApp-Status/Story                                | `export/logo-jan-whatsapp-status.png`        |
| ohne Kreisbeschnitt (Website, Signatur, Doku)        | `export/logo-jan-rund-{1080,512,256}.png`    |

Lesbarkeit [Render-Simulation]: ab ca. 360 px Kreis alle vier Zeilen,
160 px BUS + ROBOTER, 48 px nur Farbe/Struktur.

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

Verworfene Farben: Ziegelrot `#A83028`, Slate `#111820`, Off-White
`#F0EDE7`, Lime `#00FF66`, WhatsApp-Grün `#25D366`, Panel `#101E2B`,
Orange `#FF8A3D`.

Künftige Änderungen am Logo hier eintragen.
