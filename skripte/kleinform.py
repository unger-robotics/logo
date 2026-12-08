#!/usr/bin/env python3
"""Kleinform des Logos aus der runden Fassung ableiten (Kleinform v08, 08.12.2026).

master/logo-jan-rund.svg -> master/logo-jan-rund-klein.svg: gleicher Kreis, gleiche
Farben, gleiche vier Piktogramme, aber größer und neu angeordnet (LAGE); die
Diagonale bleibt als Linie. Ohne Code-Streifen (Hex-Werte, Binärwerte,
ROBOTER-Buchstaben). Einsatz unter 160 px oder unter 15 mm (Notizkopf); unter 48 px
gilt das Favicon master/logo-jan-favicon.svg (eigene Zeichnung, nicht erzeugt).

Rot und Basis sind zwei Halbkreise statt Rechtecke mit Kreisbeschnitt: sonst scheint
am Rand der dunklen Hälfte ein roter Saum durch.

Aufruf aus dem Projektordner: skripte/.venv/bin/python skripte/kleinform.py [ordner]
(ordner: Vorgabe master/; skripte/obus_beruf.py ruft es für entwurf/ auf)
Danach die Exporte: sh skripte/export.sh
"""
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ORDNER = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "master"
BASIS, ROT = "#0B131E", "#C1121F"
WINKEL = 32.2337

# Titel der Gruppe im Logo -> x, y, Maßstab. Gegenüber v07 (1,064 / 1,064 / 1,008 / 1,12):
# +32 %, +32 %, +30 %, +36 %. Mindestens 35 px Abstand zur Diagonale, äußerster Punkt
# r = 498 px (Schutzzone 505 px). Stange am Obus 14 × 1,311 = 18,4 px, Pulslinie
# 13 × 1,41 = 18,3 px: Die Stange darf nicht dünner sein als die Pulslinie.
LAGE = {
    "Kraft &amp; Ausdauer": (35, 353, 1.41),
    "Stock &amp; Klinge": (384, 53, 1.41),
    "Obus": (370, 810, 1.311),
    "Roboter": (710, 370, 1.518),
}


def rand(grad):
    """Linker und rechter Punkt auf dem Kreis (Radius 540) bei dieser Neigung."""
    a = math.radians(grad)
    return (540 - 540 * math.cos(a), 540 + 540 * math.sin(a)), (540 + 540 * math.cos(a), 540 - 540 * math.sin(a))


rund = (ORDNER / "logo-jan-rund.svg").read_text(encoding="utf-8")
titel = re.search(r"<title>.*?</title>", rund).group(0)

# Basis reicht am Rand 0,4 Grad und innen als Streifen unter das Rot, damit an der
# Diagonale kein heller Spalt bleibt.
links, rechts = rand(WINKEL)
teile = [
    '<path fill="{}" d="M{:.2f} {:.2f}A540 540 0 1 0 {:.2f} {:.2f}Z"/>'.format(
        BASIS, *rand(WINKEL - 0.4)[0], *rand(WINKEL + 0.4)[1]),
    f'<rect x="-515" y="-90" width="1030" height="100" fill="{BASIS}" transform="translate(540 540) rotate(-{WINKEL})"/>',
    '<path fill="{}" d="M{:.2f} {:.2f}A540 540 0 0 1 {:.2f} {:.2f}Z"/>'.format(ROT, *links, *rechts),
]
for name, (x, y, s) in LAGE.items():
    m = re.search(r'<g transform="translate\([\d.]+ [\d.]+\) scale\([\d.]+\)"><title>'
                  + re.escape(name) + r"</title>.*?</g>\n(?=<g|<line)", rund, re.S)
    assert m, f"Gruppe nicht gefunden: {name}"
    teile.append(re.sub(r'^<g transform="[^"]*">', f'<g transform="translate({x} {y}) scale({s})">', m.group(0)).rstrip("\n"))
teile.append(f'<line x1="-540" y1="0" x2="540" y2="0" stroke="#FFFFFF" stroke-opacity="0.353" '
             f'stroke-width="2.9" transform="translate(540 540) rotate(-{WINKEL})"/>')

s = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080" preserveAspectRatio="xMidYMid meet">\n'
     f"{titel}\n"
     "<desc>Logo, Kleinform v08 (08.12.2026): gleicher Kreis wie die runde Fassung, oben links Sport "
     "(Kettlebell mit Pulslinie, Stock und Klinge) in Basis auf Rot, unten rechts Technik (Obus mit "
     "Fahrtrichtung rechts, ein Stromabnehmer am Fahrdraht; Roboterarm) in Cyan auf Basis, Diagonale "
     "32,2 Grad als Linie. Piktogramme 30 bis 36 % größer als in v07, ohne Code-Streifen; für Größen "
     "unter 160 px oder 15 mm.</desc>\n"
     "<g>\n" + "\n".join(teile) + "\n</g></svg>\n")
(ORDNER / "logo-jan-rund-klein.svg").write_text(s, encoding="utf-8")
print(f"{ORDNER.name}/logo-jan-rund-klein.svg:", len(s), "Zeichen")
