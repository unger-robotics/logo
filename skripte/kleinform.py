#!/usr/bin/env python3
"""Kleinform des Logos aus der runden Fassung ableiten (Logo v07, 08.12.2026).

master/logo-jan-rund.svg -> master/logo-jan-rund-klein.svg: gleicher
Kreisbeschnitt, gleiche Flächen und Piktogramme, die Diagonale bleibt als Linie;
ohne Code-Streifen (Hex-Werte, Binärwerte, ROBOTER-Buchstaben) und ohne die
Glyphen-Definitionen dafür. Einsatz unter 160 px oder unter 15 mm, wo der
Code-Streifen nur noch Textur wäre (Notizkopf, Favicon).

Aufruf aus dem Projektordner: skripte/.venv/bin/python skripte/kleinform.py [ordner]
(ordner: Vorgabe master/; skripte/obus_beruf.py ruft es für entwurf/ auf)
Danach die Exporte: sh skripte/export.sh
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ORDNER = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "master"
s = (ORDNER / "logo-jan-rund.svg").read_text(encoding="utf-8")

# Code-Streifen: die gedrehte Gruppe auf der Diagonale mit ihren drei Zeilen
streifen = re.search(
    r'<g transform="translate\(540 540\) rotate\(-32\.2337\)">\n(?:<g [^\n]*</g>\n){3}</g>\n', s)
assert streifen, "Code-Streifen nicht gefunden"
s = s.replace(streifen.group(0), "")
# Glyphen (j… Regular, k… Bold) werden nicht mehr gebraucht
s, n = re.subn(r'<path id="[jk][^"]*" d="[^"]*"/>', "", s)
assert n > 0 and "xlink:href" not in s, "Glyphen unvollständig entfernt"
s = s.replace(' xmlns:xlink="http://www.w3.org/1999/xlink"', "")
s = re.sub(r"<desc>.*?</desc>", (
    "<desc>Logo v07, Kleinform (08.12.2026): Kreisbeschnitt wie die runde "
    "Fassung, oben links Sport (Kettlebell mit Pulslinie, Stock und Klinge) in "
    "Basis auf Rot, unten rechts Technik (Obus mit Fahrtrichtung rechts, ein "
    "Stromabnehmer am Fahrdraht; Roboterarm) in Cyan auf Basis, Diagonale 32,2 Grad als Linie. "
    "Ohne Code-Streifen; für Größen unter 160 px oder 15 mm.</desc>"), s, flags=re.S)
(ORDNER / "logo-jan-rund-klein.svg").write_text(s, encoding="utf-8")
print(f"{ORDNER.name}/logo-jan-rund-klein.svg:", len(s), "Zeichen")
