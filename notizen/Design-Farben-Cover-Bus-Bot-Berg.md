---
title: Design-Farben — Cover/Logo „Bus. Roboter. Kraft & Ausdauer. Stock & Klinge."
type: referenz
projekt: cover-bus-bot-berg
erstellt: 2026-07-28
geändert: 2026-07-28 (v02.3 — Wortsatz final, Größen-Hierarchie, Terminal-Grün, Entscheidungslog, Status-Spruch)
tags: [design, farben, cover, logo, whatsapp, github]
quellen:
  - AMR-Dashboard Design-Tokens
  - Sport-Urlaub-2026-Competa.pdf (Text-Spans, PyMuPDF)
  - WhatsApp Markenfarbe (historisch, ersetzt)
  - Chat-Brainstorming 2026-07-28 (Grün, Wörter, Hierarchie, Plattform-Regel)
  - WCAG-2-Kontrastformel (eigene Rechnung)
---

# Design-Farben — Cover/Logo „Bus. Roboter. Kraft & Ausdauer. Stock & Klinge."

Finale Palette und Aufbau der Cover-Dateien
`master/cover-bus-bot-berg-final-status.png` (1080×1920) und
`master/cover-bus-bot-berg-final-quadrat.png` (1080×1080, kreissicher,
Schutzzone r=505). Der Datei-Slug „bus-bot-berg" ist **historisch**
(Wortsatz der ersten Fassung) und bleibt aus Kontinuitätsgründen.
Einsatz: **allgemeines Logo** (GitHub, Google-Konto,
Handy-Kontaktbild, WhatsApp) — Einheitlichkeit ist Pflicht.

## Aktive Palette

| Farbe         | Hex       | RGB           | Verwendung                                           | Herkunft                                                                                       |
|---------------|-----------|---------------|------------------------------------------------------|------------------------------------------------------------------------------------------------|
| Basis         | `#0B131E` | 11, 19, 30    | Obere Zone; Knockout-Text auf Rot                    | AMR-Dashboard-Basiston [projektstandard]                                                       |
| Rot           | `#C1121F` | 193, 18, 31   | Untere Zone                                          | Sport-Urlaub-2026-Competa.pdf, einziger Rotwert aller Text-Spans [messung: PyMuPDF-Extraktion] |
| Cyan          | `#00E5FF` | 0, 229, 255   | Zeilen in der oberen Zone (Knockout-Wechsel)         | AMR-Dashboard-Akzent [projektstandard]                                                         |
| Terminal-Grün | `#00FF00` | 0, 255, 0     | Satzpunkte hinter allen vier Zeilen („LEDs")         | Festlegung 28.07.2026 nach Direktvergleich [entscheidung]; ersetzt WhatsApp-Grün `#25D366`     |
| Weiß          | `#FFFFFF` | 255, 255, 255 | Binärstreifen + Diagonallinie                        | Titelfarbe „Sport im Urlaub" im PDF [messung: Span-Farbe Seite 1]                              |

## Transparenzen

| Element              | Alpha   | Effektive Wirkung                                                                                                |
|----------------------|---------|------------------------------------------------------------------------------------------------------------------|
| Binärstreifen (Weiß) | 165/255 | ergibt über `#0B131E` ca. Grauwert 169 — lesbar, aber hinter der Typo zurückstehend [herleitung: Alpha-Blending] |
| Diagonallinie (Weiß) | 90/255  | dezente Kantenmarkierung                                                                                         |

## Bedeutungsebene

- **Basis + Cyan** → AMR-Projekt (Robotik)
- **Rot + Weiß** → Sport-Urlaub-PDF Cómpeta (Ausdauer/Training)
- **Terminal-Grün** → „läuft/aktiv" — Code-Lesart, spricht mit dem
  Binärstreifen
- **Binärstreifen** = ASCII-Code der vier Zeilen selbst
  (`BUS ROBOTER KRAFT & AUSDAUER STOCK & KLINGE`, je Zeichen 8 Bit),
  kein Dekocode [herleitung: `ord(c):08b` je Buchstabe]

## Die vier Zeilen (fünf Welten)

| Zeile                  | Bereich    | Steht für                                                    |
|------------------------|------------|----------------------------------------------------------------|
| **BUS.**               | Beruf      | Busmechaniker — Werkstatt, Schrauben, ÖPNV                   |
| **ROBOTER.**           | Technik    | Robotik: AMR-Projekt und Fahrzeugtechnik                     |
| **KRAFT & AUSDAUER.**  | Sport      | Langhantel, Kettlebell („Bärbel"), Sandbag + Laufen, OCR, Triathlon, Hyrox |
| **STOCK & KLINGE.**    | Kampfkunst | Filipino Martial Arts — Baston und Blade (Kali)              |

Formale Ebene: Der Punkt hinter jeder Zeile macht sie zur
abgeschlossenen Aussage — vier gleichwertige Statements, keine
Aufzählung. Genau diese Punkte sind grün (Terminal-Grün): jeder
Bereich „läuft". Das Logo ist durchgehend deutsch; die frühere
B-Alliteration wurde mit v02.3 bewusst aufgegeben (siehe
Entscheidungslog).

Größen-Hierarchie [festlegung 28.07.2026]: relative Zeilenhöhen
BUS 1,00 — ROBOTER 0,48 — KRAFT & AUSDAUER 0,44 — STOCK & KLINGE
0,34. Rechtsbündige Spalte, LED-Quadrate konstant groß (41 px im
Quadrat, 70 px im Status): die Bereiche sind ungleich laut, aber
gleich aktiv.

Kurzfassung als Einzeiler (z. B. für Info-Text oder Bildunterschrift):

> Vier Zeilen, fünf Welten: Beruf, Robotik, Kraft, Ausdauer,
> Kampfkunst — alles an.

## Entscheidungslog / Brainstorming (28.07.2026)

### Grün-Frage: passt die Farbe ins Logo?

Ausgangsfrage: passt `#25D366` (WhatsApp-Grün), wenn das Cover als
allgemeines Logo dient? Pro: „grüner Punkt = online/aktiv" ist
plattformübergreifende Konvention; auf GitHub bedeuten grüne
Quadrate im Contribution-Graph wörtlich „aktiv". Grün ist zudem die
einzige Farbe, die in beiden Zonen unverändert bleibt („LED bleibt
an"). Contra: Markenbindung an WhatsApp und Rot-Grün als klassische
Farbfehlsichtigkeits-Kombination — Punkte bleiben dank
Helligkeitsabstand sichtbar, die Farb-Codierung hängt aber allein an
der Farbe [einschätzung].

Direktvergleich `#25D366` vs. `#00FF00` (Kontraste nach
WCAG-2-Formel [rechnung]):

| Grün      | auf Basis `#0B131E` | auf Rot `#C1121F` |
|-----------|---------------------|--------------------|
| `#25D366` | ca. 9,4:1           | ca. 3,1:1          |
| `#00FF00` | ca. 13,6:1          | ca. 4,5:1          |

**Entscheidung: `#00FF00` Terminal-Grün** [nutzer-entscheidung:
„sieht lebendiger aus"]. Lesart „Code läuft" statt „online". Damit
dreht die Palette zurück Richtung des früher verworfenen Lime
`#00FF66` — diesmal als bewusste Entscheidung nach Direktvergleich.

### Wortsatz: von fünf B-Wörtern zu vier deutschen Zeilen

Chronologie des Tages (jede Stufe war zwischenzeitlich Stand):

1. **Ausgang:** BUS. BOT. BERG. BARBELL. BLADE. — fünf Wörter,
   gleiche Satzbreite, alle auf B.
2. **Alternativen geprüft** (BIT, BAHN, BÄRBEL, BOLO, BASTON) —
   zunächst alle verworfen zugunsten Außenlesbarkeit.
3. **Größen-Hierarchie** ersetzt die gleiche Satzbreite
   [nutzer-vorgabe]: BUS groß, Rest gestuft; fünfte Zeile wurde
   „BASTON & BLADE."
4. **Paar-Zeile Kraft/Ausdauer:** Direktvergleich „BERG & BARBELL"
   (Objekt-Ebene, B-System intakt) vs. „KRAFT & AUSDAUER"
   (Kategorien, verlässt B) — **Entscheidung: KRAFT & AUSDAUER**
   [nutzer-entscheidung]; damit war die B-Alliteration gebrochen.
5. **Fünfte Zeile:** Vergleich STICK & BLADE / STOCK & MESSER /
   STOCK & KLINGE / BASTON & BLADE — **Entscheidung: STOCK &
   KLINGE** (deutsch wie Zeile 3, deckt alle Klingenwaffen,
   spiegelt den Status-Spruch wörtlich).
6. **Zweite Zeile:** ROBOT vs. ROBOTER — **Entscheidung: ROBOTER**
   (durchgehend deutsches Logo, eindeutig physischer Roboter; die
   alte Chatbot-Doppeldeutigkeit von BOT entfällt).

Final (v02.3): **BUS. ROBOTER. KRAFT & AUSDAUER. STOCK & KLINGE.**
Neues Systemmerkmal statt B-Alliteration: durchgehend deutsch, zwei
Einzelwörter + zwei &-Paare, semantische Größen-Hierarchie.
Nebenwirkung [ehrlichkeit]: Der frühere Einzeiler „alle auf B" und
der GitHub-Bio-Kandidat „5 Welten, 1 Buchstabe, 0 Ruhetage" stimmen
nicht mehr; der gewählte Status-Spruch funktioniert weiter (coden →
ROBOTER, „Stock & Klinge" wörtlich im Logo).

### Status-Spruch (WhatsApp-Info)

Gewählt [nutzer-entscheidung 28.07.2026], mit v02.3 in der
Reihenfolge ans Logo angepasst (Stemmen vor Laufen = KRAFT vor
AUSDAUER):

> Schrauben. Coden. Stemmen. Laufen. Stock & Klinge. Status: grün.

64 Zeichen — Verb-Spiegelung des Logos Zeile für Zeile
(BUS→schrauben, ROBOTER→coden, KRAFT & AUSDAUER→stemmen+laufen,
STOCK & KLINGE→wörtlich); „Status: grün" zitiert die LED-Punkte.
Verworfen: „Heben. Kämpfen." (unspezifisch), „Baston & Blade"
(Insider-Vokabel), „Schlagen & Schneiden" (S-Reihe); Erstfassung
hatte „Laufen. Stemmen." in Spruch-eigener Reihenfolge.

### Plattform-Regel (Pflicht: einheitlich)

Ein Master für alle Profile — überall dieselbe Datei, nie neu
zuschneiden, nie umfärben, keine helle Dark-Mode-Sondervariante
(dunkle Hälfte darf auf dunklen UIs verschmelzen; Rot + Diagonale
halten die Form).

| Einsatz                                              | Datei                                                        |
|------------------------------------------------------|--------------------------------------------------------------|
| GitHub, Google-Konto, Handy-Kontakt, WhatsApp-Profil | Quadrat 1080×1080 — `export/logo-jan-github.png`, `-google`, `-handy-kontakt`, `-whatsapp-profil` (identische Kopien) |
| WhatsApp-Status/Story                                | Hochformat 1080×1920 — `export/logo-jan-whatsapp-status.png` |
| Ohne Auto-Kreisbeschnitt (Website, Signatur, Doku)   | fertig rund, transparent — `export/logo-jan-rund-1080/-512/-256.png` |

Lesbarkeit: ab ca. 360 px Kreisdurchmesser alle vier Zeilen, bei
160 px BUS und ROBOTER (Paar-Zeilen grenzwertig), bei 96 px sicher
nur BUS, bei 48 px nur Farbe/Struktur
[ablesung: Render-Simulation, keine Plattform-Spezifikation].

## Verworfene Werte (Varianten-Historie)

| Farbe            | Hex       | Variante              | Ersetzt durch / Grund                                                                                                           |
|------------------|-----------|-----------------------|---------------------------------------------------------------------------------------------------------------------------------|
| Avatar-Ziegelrot | `#A83028` | v1 + Hybrid           | `#C1121F` (PDF-Rot, leuchtender, konsistent mit Urlaubs-Doku); Wert war Schätzung nach Avatar-Optik [geschätzt, nicht gemessen] |
| Slate            | `#111820` | v1                    | `#0B131E` (echter AMR-Basiston)                                                                                                 |
| Off-White        | `#F0EDE7` | v1                    | `#FFFFFF` (PDF-Titelweiß)                                                                                                       |
| Lime             | `#00FF66` | AMR-Variante          | zunächst `#25D366`; v02.1 dreht zurück Richtung Reingrün                                                                        |
| WhatsApp-Grün    | `#25D366` | v02 (bis 28.07.2026)  | `#00FF00` Terminal-Grün [entscheidung nach Direktvergleich, siehe Entscheidungslog]                                             |
| Panel            | `#101E2B` | AMR-Variante          | `#C1121F` als untere Zone                                                                                                       |
| Orange           | `#FF8A3D` | AMR-Variante + Hybrid | Weiß für Binär/Diagonale; Orange entfiel ersatzlos                                                                              |

## Typografie (Kontext)

Oswald Bold (Knockout-Zeilen; Höhen nach Größen-Hierarchie
1,00 / 0,48 / 0,44 / 0,34, rechtsbündig), JetBrains Mono Regular
(Binärstreifen) — beide gemäß AMR-Dashboard-Fontpaar
[projektstandard]. In den v02-Dateien: Oswald 700/500 + JetBrains
Mono 400/700 (Latin-Subset, @fontsource, Stand 2026-07).
