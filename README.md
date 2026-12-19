# logo3 — Logo „Bus. Roboter. Kraft & Ausdauer. Stock & Klinge.“

Persönliches Logo, Stand v08 (08.12.2026), großes Logo v07: zwei Seiten einer Medaille,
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
| `dokumente/` | Präsentation und Styleguide v08 (ältere Fassungen nur in der Git-Historie), AMR-Farbdesign-Blatt, Druckvorlage für das Schild 320 × 200 mm, Vorlage `Pioneer-Plakette.png` (NASA, gemeinfrei) |
| `notizen/`   | Farb-Doku mit Entscheidungslog (Quelle der Wahrheit) und weitere Notizen; PDFs baut `make` |
| `latex/`     | Notiz-Pipeline (pandoc/XeLaTeX); Werkzeuge gleich mit den Repositorys schreiben_md_pdf und roboterarm, abgeglichen am 19.12.2026. Änderungen zuerst in schreiben_md_pdf an der Testnotiz prüfen, hier an `notizen/testnotiz.md` |
| `skripte/`   | Generatoren: Obus und Beruf-Gruppe, Exporte, Kleinform, QR-Code |

## Verwenden

- Profilbild (Kreisbeschnitt durch die Plattform): passende Datei aus
  `export/` unverändert hochladen.
- WhatsApp-Status/Story: `export/logo-jan-whatsapp-status.png`.
- Website, Signatur, Dokumente: `export/logo-jan-rund-{1080,512,256}.png`.
- Unter 160 px oder 15 mm (Notizkopf): `export/logo-jan-rund-klein-*`.
- Unter 48 px (Browser-Tab): `export/logo-jan-favicon-*`, Website-Satz in
  `formate/website/`.
- Druck und beliebige Größen: `master/logo-jan-*.svg`.
- WhatsApp-Info (Status-Spruch): „Two sides, one medal: iron & blade.
  Trolleybus & robot.“

## Kennwerte

| Was        | Wert |
|------------|------|
| Farben     | Basis `#0B131E` · Rot `#C1121F` (Flächen) · Linienrot `#EE4451` (Buchstaben, Linien auf Dunkel) · Cyan `#00E5FF` · Grün `#00FF00` (nur Binärwerte) · Weiß |
| Aufteilung | Basis auf Rot (Sport, oben links), Cyan auf Basis (Technik, unten rechts), Diagonale 32,2° |
| Fonts      | JetBrains Mono (Code-Zeilen, Buchstaben Bold), Oswald (Plakette), beide SIL OFL |

Details und Begründungen: `notizen/Design-Farben-Cover-Bus-Bot-Berg.md`,
Konstruktion: `dokumente/logo-jan-styleguide-v08.pdf`, Überblick:
`dokumente/logo-jan-praesentation-v08.pdf`.

## Bauen

```bash
make             # notizen/*.md -> PDF daneben
make farbblatt   # latex/AMR-Dashboard-Farbdesign.tex -> dokumente/
make clean       # erzeugte PDFs löschen
skripte/.venv/bin/python skripte/obus_beruf.py master  # Obus, Plakette, Piktogramme (aus Tag v05-vor-obus)
sh skripte/export.sh              # PNG/PDF-Exporte aus den Master-SVGs
```

Python-Umgebung für `skripte/` einmalig anlegen:
`python3 -m venv skripte/.venv && skripte/.venv/bin/pip install -r skripte/requirements.txt`

Der Slug `bus-bot-berg` ist historisch und bleibt absichtlich.

## Schreibregeln für Notizen, die der Build verlangt

Gelten für jede Notiz in `notizen/`; „§“ meint die Abschnitte von `latex/BUILD-HINWEISE.md`.

- Nur Wesentliches: Jeder Satz trägt zu Grundlagen, Erkenntnis, Erklärung oder Thema bei. Keine Sätze über die Notiz selbst, keine Ankündigungen, keine Wiederholungen, keine Einleitungsfloskeln vor Listen.

- Frontmatter mit `title`/`titel`, sonst bricht der Build mit „No \title“ ab.
- Callouts: Nach `> [!typ] Titel` folgt eine Zeile `>`. Im Titel weder Mathe noch `\qty` noch Wikilinks. Im Kasten echte Listen (`> 1.`, `> -`), sonst laufen Zeilen zu einem Absatz zusammen (§7).
- Messwerte als `\qty{12}{\volt}`, Bereiche als `\qtyrange{0,5}{1}{\volt}`, Einheiten allein als `\unit{\ohm}`. Eigene Einheiten (`\oszidiv`, `\amperehour`, `\baud` …) sind im Style deklariert; nicht `\div` für Oszi-„Div“ verwenden.
- Inline-Mathe darf `$…$` oder `\(…\)` sein.
- Tiefgestellte Ziffern als `$\mathrm{C_3H_2F_4}$`, nicht als Unicode `₃`. Griechisch außerhalb von `\mathrm`: `\mathrm{k}\Omega` (§11).
- SVG-Grafiken als eigener Absatz mit Alt-Text: `![Bildunterschrift](images/datei.svg){width=100%}` (oder `{.quer}`) gibt eine Querformatseite, `{width=70%}` (unter 100 %, oder cm/mm/in/pt) setzt die Grafik skaliert in den Text, `{.hoch}` in voller Breite. Breite Tabellen kommen in einen Block `::: quer … :::`, Tabellen mit sehr vielen Spalten in `::: {.quer .eng} … :::` (engerer Spaltenabstand). Die SVG selbst nur mit `viewBox`, ohne feste `width`/`height`. Nie `![[images/datei.svg]]` (§10).
- Ein Einleitungssatz direkt vor Codeblock, Tabelle, Grafik, Zitat oder Callout endet auf „:“. Nur dann hält der Build ihn samt Überschrift mit dem Block zusammen (§14, §16, §19).
- Lösungen in `<details><summary>Lösung</summary> … </details>`; das Kurzlabel des Sprungknopfs kommt aus der letzten Überschrift `Aufgabe <Kennung>` (§12).
- Fehlt ein Zeichen in der Schrift, eine `\newunicodechar`-Zeile im Glyphen-Fallback-Block des Styles ergänzen (§2).

## Kopfzeile jeder Notiz

Direkt unter der H1 steht eine kurze Zeile, nur dort und nur einmal:

```markdown
**KI:** Claude Opus 5.5, von Jan Unger gepromptet und korrigiert · **Version:** 2026-12-07
```

- KI: nur das zuletzt beteiligte Modell, kein „überarbeitet von“. Der Zusatz „von Jan Unger gepromptet und korrigiert“ steht nur, wenn er zutrifft. Version: Datum der letzten KI-Arbeit als JJJJ-MM-TT.
- Kein `datum:`/`erstellt:` im YAML-Kopf, die Version ist das Datum; sonst steht im Titelblock ein zweites Datum. Im PDF setzt `kisymbol.lua` die Zeile mit KI-Symbol in den Titelblock (BUILD-HINWEISE §18). Ältere Notizen mit `**KI-Nutzung:**` setzt der Build genauso.
- Was die KI ohne Quelle ergänzt, trägt im Text die Marke `[KI-Ergänzung]` direkt an der Aussage, in Tabellen am Spaltenkopf oder in der Zelle. So bleibt sichtbar, was aus einer Quelle stammt und was von der KI. Gesichertes Grundwissen braucht weder Quelle noch Marke. Eine Legende in der Kopfzeile entfällt, die Marke erklärt sich selbst.

## Quellenregel

Die sechs Grundsätze stehen in `latex/SCHREIB-HINWEISE.md`. Für die Notiz heißt das:

Zitiert wird im Autor-Jahr-System (Harvard), wie in den Naturwissenschaften üblich:

- Im Text stehen Verfasser, Jahr und Stelle in Klammern, z. B. „(Kaiser & Guddat 2014, S. 24)“, oder im Satz „Kaiser und Guddat (2014) …“. Ab drei Verfassern „(Erster et al. 2020, S. 3)“. Gleicher Verfasser im gleichen Jahr: 2026a, 2026b. Ohne Datum: „o. J.“.
- Die volle Angabe steht einmal am Ende unter „Literaturverzeichnis“ oder „Quellen“ (H1, damit `loesungen.lua` den Anhang davor setzt). Ein Absatz je Eintrag, alphabetisch nach Verfasser, keine Tabelle und keine Aufzählungszeichen; Muster in `notizen/testnotiz.md`.
- Bücher: Angaben aus dem Eintrag in `latex/literatur.bib`. Eine Fundstelle der Fachbuch-Bibliothek („mitschke, Kap. 03, S. 45“) wird zu Verfasser, Jahr und Buchseite. Die Kurznamen bleiben nur Schlüssel zum Nachschlagen und erscheinen nicht in der Notiz.
- Angegeben wird nur, was gelesen wurde, und in der gelesenen Fassung. Liegt von einer Norm nur der Katalogeintrag vor, steht das in der Angabe.
- Web-Adressen als beschriftete Links, jede nur einmal: `linkfussnoten.lua` macht aus jedem Link eine eigene Fußnote. Im Verzeichnis daher „Online unter [docs.python.org](https://…)“. Anhängsel wie `?utm_source=…` entfernen; gibt es einen DOI, steht der DOI in der Angabe.

| Quellenart | Im Text | Eintrag im Verzeichnis |
|:--|:--|:--|
| Fachbuch | (Kaiser & Guddat 2014, S. 24) | Name, V.; Name, V. (Jahr): *Titel.* Auflage. Ort: Verlag. ISBN oder DOI. |
| Handbuch mit Kapitelautoren | (Kapitelautor Jahr, S. 45) | Kapitelautor, V. (Jahr): Kapiteltitel. In: Name, V. (Hrsg.): *Titel.* Auflage. Ort: Verlag, S. von–bis. ISBN oder DOI. |
| Norm | (DIN 72552-2:2014-07, Abschn. 3) | Nummer mit Ausgabe: *Titel.* Liegt nur der Katalogeintrag vor, steht das dabei. Im Verzeichnis nach der Nummer einsortiert. |
| Datenblatt | (Texas Instruments 2024, Abschn. 3) | Hersteller (Jahr): *Titel.* Dokumentnummer mit Revision, Datum. |
| Herstellerunterlage, Stromlaufplan | (Hersteller Jahr, Blatt 3, Strompfad 12) | Hersteller (Jahr): Art der Unterlage, Fahrzeug, Nummer. Ausgabe. |
| Webseite | (Python Software Foundation 2026, Abschn. print) | Verfasser oder Organisation (Jahr): *Titel.* Fassung. Online unter [Host](https://…). Abgerufen am Datum. |
| Eigene Messung | (Unger o. J., Messreihe 1) | Name, V. (Jahr): *Thema.* Eigene Messung. Messgröße, Messgerät, Datum. |
| Messung oder Probe der KI | (Claude 2026, Messreihe 1) | Claude (Jahr): *Thema.* Messung der KI Claude <Modell> (Anthropic). Messgröße, Messgerät, Datum. |

Ein Beispielverzeichnis mit allen Quellenarten steht im Repository [schreiben_md_pdf](https://github.com/unger-robotics/schreiben_md_pdf) unter `docs/leitfaeden/Quellen-angeben-Kfz-Robotik.md`.

## Lizenz

Logo, Plakette, Piktogramme und Dokumente: alle Rechte vorbehalten.
Pipeline und Skripte (`Makefile`, `latex/`, `skripte/`): MIT. Schriften in
`latex/fonts/`: eigene Lizenzen, Texte daneben. Einzelheiten in `LICENSE`.
