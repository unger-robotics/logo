#!/usr/bin/env python3
"""Obus und Beruf-Gruppe (Logo und Plakette v06).

Erzeugt aus den v05-Mastern (Git-Tag v05-vor-obus) die v06-Fassungen:

- Piktogramme als eigene SVG-Dateien: Obus, Diagnose, Datenbus, Mechanik;
- Logo (Quadrat, Status, Rund): der Bus wird ein Obus, gespiegelt (Fahrtrichtung
  links), damit Stangen und Fahrleitung über dem Heck nicht an den Code-Streifen
  stoßen; sonst unverändert;
- Plakette: großer Bus als Obus (Fahrtrichtung links wie im Logo), Szene mit grüßender Figur und rotem Laptop auf dem
  Werkstattwagen, Beruf-Gruppe (Diagnose, Datenbus, Mechanik) statt Werkstatt,
  Medaille mit der Kleinform des neuen Logos.

Aufruf aus dem Projektordner:
    skripte/.venv/bin/python skripte/obus_beruf.py [ziel]
ziel: Ordner für die Ergebnisse, Vorgabe entwurf/ (Stufe 1); master/ für die
Reinzeichnung. Danach für master/: kleinform.py und sh skripte/export.sh.
"""
import math
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUELLE = "v05-vor-obus"          # Git-Stand der v05-Master
DATUM = "07.12.2026"

BASIS, ROT, LINIENROT = "#0B131E", "#C1121F", "#EE4451"
CYAN, WEISS = "#00E5FF", "#FFFFFF"


def git(pfad):
    return subprocess.run(["git", "-C", str(ROOT), "show", f"{QUELLE}:{pfad}"],
                          capture_output=True, check=True, text=True).stdout


def f(x):
    """Zahl knapp formatieren."""
    s = f"{x:.1f}"
    return s[:-2] if s.endswith(".0") else s


# =============================================================== Obus
# Ortskoordinaten des bisherigen Bus-Piktogramms (340 × 154, Front rechts).
# Seitenansicht: die zwei Stangen und die zwei Fahrdrähte liegen hintereinander und
# decken sich, sichtbar ist je eins. Stangenfuß zwischen Fahrzeugmitte (x 170) und
# hinterem Drittel (x 113), Stange schräg nach hinten oben, Schleifschuh am Fahrdraht.
DRAHT_Y = -74                         # Mitte des Fahrdrahts
DRAHT_X = (-16, 112)                  # Länge des Fahrleitungsstücks
STANGE = ((150, -8), (36, -64))       # Fuß -> Schleifschuh


BUS_KOERPER = (
    '<path fill="#00E5FF" d="M22 0H300Q340 0 340 44V98Q340 120 318 120H22Q0 120 0 98V22Q0 0 22 0Z"/>'
    '<rect x="20" y="20" width="46" height="40" rx="5" fill="#0B131E"/>'
    '<rect x="78" y="20" width="46" height="40" rx="5" fill="#0B131E"/>'
    '<rect x="136" y="20" width="46" height="40" rx="5" fill="#0B131E"/>'
    '<rect x="194" y="20" width="46" height="40" rx="5" fill="#0B131E"/>'
    '<rect x="254" y="20" width="18" height="78" rx="4" fill="#0B131E"/>'
    '<rect x="278" y="20" width="18" height="78" rx="4" fill="#0B131E"/>'
    '<path fill="#0B131E" d="M306 20H314Q326 22 326 46V60H306Z"/>'
    '<rect x="0" y="72" width="246" height="8" fill="#0B131E"/>'
    '<circle cx="72" cy="120" r="34" fill="#0B131E"/><circle cx="72" cy="122" r="26" fill="#00E5FF"/>'
    '<circle cx="72" cy="122" r="9" fill="#0B131E"/>'
    '<circle cx="222" cy="120" r="34" fill="#0B131E"/><circle cx="222" cy="122" r="26" fill="#00E5FF"/>'
    '<circle cx="222" cy="122" r="9" fill="#0B131E"/>'
)


def obus_dach(strich, schuh_b, schuh_h, fuss=True):
    """Stromabnehmer (Stangenfuß, Stange, Schleifschuh) und Fahrdraht in Ortskoordinaten (Cyan).

    strich: Strichstärke von Stange und Fahrdraht; schuh_b/h: Schleifschuh unter dem Draht.
    """
    (a, b), x0, x1 = STANGE, *DRAHT_X
    teile = []
    if fuss:
        teile.append(f'<rect x="126" y="-10" width="48" height="14" rx="5" fill="{CYAN}"/>')
    teile.append(f'<line x1="{f(a[0])}" y1="{f(a[1])}" x2="{f(b[0])}" y2="{f(b[1])}" '
                 f'stroke="{CYAN}" stroke-width="{f(strich)}" stroke-linecap="round"/>')
    teile.append(f'<rect x="{f(b[0] - schuh_b / 2)}" y="{DRAHT_Y}" width="{f(schuh_b)}" '
                 f'height="{f(strich / 2 + schuh_h)}" rx="{f(min(schuh_h, 4))}" fill="{CYAN}"/>')
    teile.append(f'<line x1="{x0}" y1="{DRAHT_Y}" x2="{x1}" y2="{DRAHT_Y}" stroke="{CYAN}" '
                 f'stroke-width="{f(strich)}" stroke-linecap="round"/>')
    return "".join(teile)


def obus_logo_inhalt():
    """Obus wie im Logo: Körper wie bisher, Stange und Fahrdraht 14 (= Pulslinie 13 × 1,064)."""
    return obus_dach(14, 30, 7) + BUS_KOERPER


def obus_logo_gruppe(tx, ty, s=1.008):
    """Obus-Gruppe fürs Logo, gespiegelt: Fahrtrichtung links, Stange nach rechts oben.

    (tx, ty) ist die linke obere Ecke des Wagenkastens wie beim bisherigen Bus.
    """
    return (f'<g transform="translate({f(tx + 340 * s)} {f(ty)}) scale({-s} {s})"><title>Obus</title>'
            + obus_logo_inhalt() + '</g>')


# =============================================================== Berufs-Piktogramme
# Gleicher Strich wie die Piktogramme der Plakette (Linien 10 bis 13 Einheiten,
# dort auf 0,5 verkleinert), Höhe etwa 180 Einheiten.

def diagnose_inhalt():
    """Aufgeklappter Laptop in Rot (Gerät der Beruf-Gruppe): Bildschirm mit Rahmen, Unterteil mit Griffmulde."""
    return (
        f'<rect x="0" y="0" width="200" height="132" rx="10" fill="{ROT}"/>'
        f'<rect x="12" y="12" width="176" height="108" rx="3" fill="{BASIS}"/>'
        f'<path d="M-6 140H206L224 162Q226 170 218 170H-18Q-26 170 -24 162Z" fill="{ROT}"/>'
        f'<rect x="80" y="140" width="40" height="6" rx="2" fill="{BASIS}"/>'
    )


def schrift(text, x_mitte, grundlinie, groesse, farbe):
    """Text in JetBrains Mono Bold als Vektorpfade, mittig um x_mitte (keine Schrift nötig)."""
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.ttLib import TTFont
    font = TTFont(ROOT / "latex" / "fonts" / "JetBrainsMono-Bold.ttf")
    glyphen, cmap = font.getGlyphSet(), font.getBestCmap()
    k = groesse / font["head"].unitsPerEm
    breite = sum(font["hmtx"][cmap[ord(z)]][0] for z in text) * k
    x = x_mitte - breite / 2
    teile = []
    for z in text:
        name = cmap[ord(z)]
        stift = SVGPathPen(glyphen)
        glyphen[name].draw(stift)
        teile.append(f'<path transform="translate({x:.2f} {grundlinie}) scale({k:.4f} {-k:.4f})" d="{stift.getCommands()}"/>')
        x += font["hmtx"][name][0] * k
    return f'<g fill="{farbe}">' + "".join(teile) + "</g>"


def datenbus_inhalt():
    """CAN-Bus: zwei Datenleitungen (CAN-H oben, CAN-L unten), vier Steuergeräte SG1 bis SG4
    abwechselnd oben und unten. Jedes Steuergerät hängt mit zwei Stichleitungen an beiden
    Datenleitungen: die innere endet an der nahen Leitung, die äußere kreuzt sie (mit Lücke,
    ohne Verbindung) und endet an der fernen; Verbindungspunkte nur an den Anschlüssen.
    """
    y_h, y_l = 82, 112             # CAN-H, CAN-L
    x0, x1 = 8, 324
    sg = ((50, True, "SG1"), (124, False, "SG2"), (198, True, "SG3"), (272, False, "SG4"))
    t = [f'<g stroke="{CYAN}" stroke-width="8" stroke-linecap="round" fill="none">'
         f'<line x1="{x0}" y1="{y_h}" x2="{x1}" y2="{y_h}"/><line x1="{x0}" y1="{y_l}" x2="{x1}" y2="{y_l}"/></g>']
    for x, oben, name in sg:
        y_rand = 46 if oben else 148                 # Kante des Steuergeräts
        nah, fern = (y_h, y_l) if oben else (y_l, y_h)
        xn, xf = x - 12, x + 12
        t.append(f'<line x1="{xn}" y1="{y_rand}" x2="{xn}" y2="{nah}" stroke="{CYAN}" stroke-width="6"/>')
        t.append(f'<line x1="{xf}" y1="{nah - 9 if oben else nah + 9}" x2="{xf}" y2="{nah + 9 if oben else nah - 9}" '
                 f'stroke="{BASIS}" stroke-width="14"/>')
        t.append(f'<line x1="{xf}" y1="{y_rand}" x2="{xf}" y2="{fern}" stroke="{CYAN}" stroke-width="6"/>')
        t.append(f'<circle cx="{xn}" cy="{nah}" r="7" fill="{CYAN}"/><circle cx="{xf}" cy="{fern}" r="7" fill="{CYAN}"/>')
        y = 2 if oben else 148
        t.append(f'<rect x="{x - 34}" y="{y}" width="68" height="44" rx="6" fill="{CYAN}"/>')
        t.append(schrift(name, x, y + 31.5, 26, BASIS))
    return "".join(t)


# Zahnradpaar: gleicher Modul m, z1 groß, z2 klein, Übersetzung i = z1/z2
Z1, Z2, MODUL = 12, 8, 12.6


def zahnrad(cx, cy, z, m, phase):
    """Zahnrad als Pfad: Zähne als Trapez mit Flankenspiel, Zahnmitte bei phase (Grad).

    Für das Piktogramm gekürzte Zähne: Kopfkreis r + 0,8 m, Fußkreis r - m; Zahndicke
    am Kopf 1,0 m, am Fuß 1,6 m (Flanken etwa 10 Grad), am Teilkreis also 1,27 m statt
    1,57 m. Das Spiel (0,3 m je Seite) lässt um den Zahn im Eingriff eine Lücke frei.
    """
    r = m * z / 2
    ra, rf = r + 0.8 * m, r - m
    p = 2 * math.pi / z
    s_fuss = min(1.6 * m, 0.8 * p * rf)
    s_kopf = 1.0 * m
    pkt = []
    for k in range(z):
        mitte = math.radians(phase) + k * p
        for rad, s, seite in ((rf, s_fuss, -1), (ra, s_kopf, -1), (ra, s_kopf, 1), (rf, s_fuss, 1)):
            w = mitte + seite * s / 2 / rad
            pkt.append((cx + rad * math.cos(w), cy + rad * math.sin(w)))
    d = "M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in pkt) + "Z"
    return d, 0.3 * r


def mechanik_inhalt(farbe=CYAN):
    """Großes und kleines Rad im Eingriff; ein Zahn des kleinen sitzt in einer Lücke des großen."""
    m = MODUL
    r1, r2 = m * Z1 / 2, m * Z2 / 2
    a = r1 + r2                    # Achsabstand = m (z1 + z2) / 2
    winkel = -28.0                 # Lage des kleinen Rads (Grad, oben rechts)
    c1 = (r1 + 0.8 * m, 0)
    c2 = (c1[0] + a * math.cos(math.radians(winkel)), c1[1] + a * math.sin(math.radians(winkel)))
    phase1 = winkel + 180 / Z1     # großes Rad: Lücke zur Achslinie
    phase2 = winkel + 180          # kleines Rad: Zahn zur Achslinie
    d1, n1 = zahnrad(*c1, Z1, m, phase1)
    d2, n2 = zahnrad(*c2, Z2, m, phase2)
    dy = -(c2[1] - r2 - 0.8 * m)
    t = [f'<g transform="translate(0 {f(dy)})">',
         f'<path d="{d1}" fill="{farbe}"/><path d="{d2}" fill="{farbe}"/>',
         f'<circle cx="{c1[0]:.1f}" cy="{c1[1]:.1f}" r="{n1:.1f}" fill="{BASIS}"/>',
         f'<circle cx="{c2[0]:.1f}" cy="{c2[1]:.1f}" r="{n2:.1f}" fill="{BASIS}"/>',
         '</g>']
    return "".join(t), c2[0] + r2 + 0.8 * m, c1[1] + r1 + 0.8 * m + dy


def piktogramm_svg(titel, desc, inhalt, viewbox):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}">\n'
            f'<title>{titel}</title>\n<desc>{desc}</desc>\n{inhalt}\n</svg>\n')


# =============================================================== Logo
def logo(text, dy):
    """Bus-Gruppe im Logo-Master durch den Obus ersetzen; dy = Versatz des Formats (Status 420)."""
    alt = re.search(r'<g transform="translate\(339\.7 ([\d.]+)\) scale\(1\.008\)"><title>Bus</title>.*?</g>\n', text, re.S)
    assert alt, "Bus-Gruppe nicht gefunden"
    ty = float(alt.group(1))
    text = text.replace(alt.group(0), obus_logo_gruppe(339.7, ty) + "\n")
    text = re.sub(r"<desc>.*?</desc>", (
        f"<desc>Logo v06 ({DATUM}): zwei Seiten einer Medaille. Oben links Sport (Kettlebell mit "
        "Pulslinie für Kraft und Ausdauer, gekreuzte Stock und Klinge für Kali) in Basis auf Rot, "
        "unten rechts Technik (Obus in Seitenansicht mit Stromabnehmer am Fahrdraht "
        "für den [Ort]er Obus und den Beruf Kfz-Mechatroniker, Roboterarm) in Cyan auf Basis. "
        "Diagonale 32,2 Grad durch die Bildmitte. Auf der Diagonale das Wort ROBOTER als Code: "
        "auf der roten Seite je Buchstabe der Hex-Wert (weiß), auf der dunklen der Binärwert in "
        "Terminal-Grün und darunter der Buchstabe in Linienrot #EE4451 (JetBrains Mono Bold), "
        "von 0x52 = 0b0101.0010 = R bis 0x52 = 0b0101.0010 = R.</desc>"), text, flags=re.S)
    return text


# =============================================================== Plakette
ROBOTER_DX, ROBOTER_DY = -848, 48   # Roboter-Gruppe in die Bahnschleife unten links
OBUS_X = 972        # linke Kante des großen Obus (v05: Bus bei 1028, Front rechts)
SZENE_DY = 90          # Szene am Obus nach unten, damit die Fahrleitung Platz hat


def plakette_obus():
    """Großer Obus als Umriss (Strich 2 wie bisher), Stange und Fahrdraht Strich 5 (= 6,5 px)."""
    s = 1.3
    umriss = ('<path d="M22 0H300Q340 0 340 44V98Q340 120 318 120H22Q0 120 0 98V22Q0 0 22 0Z"/>'
              '<rect x="20" y="20" width="46" height="40" rx="5"/><rect x="78" y="20" width="46" height="40" rx="5"/>'
              '<rect x="136" y="20" width="46" height="40" rx="5"/><rect x="194" y="20" width="46" height="40" rx="5"/>'
              '<rect x="254" y="20" width="18" height="78" rx="4"/><rect x="278" y="20" width="18" height="78" rx="4"/>'
              '<path d="M306 20H314Q326 22 326 46V60H306Z"/>'
              '<circle cx="72" cy="122" r="26" fill="#0B131E"/><circle cx="72" cy="122" r="9"/>'
              '<circle cx="222" cy="122" r="26" fill="#0B131E"/><circle cx="222" cy="122" r="9"/>')
    (a, b), x0, x1 = STANGE, *DRAHT_X
    st = 5
    dach = ['<rect x="128" y="-7" width="44" height="7" rx="3" fill="#0B131E"/>',  # Stangenfuß als Umriss
            f'<line x1="{f(a[0])}" y1="{f(a[1])}" x2="{f(b[0])}" y2="{f(b[1])}" stroke-width="{st}"/>',
            f'<rect x="{f(b[0] - 12)}" y="{DRAHT_Y}" width="24" height="{f(st / 2 + 5)}" rx="2" fill="{CYAN}" stroke="none"/>',
            f'<line x1="{x0}" y1="{DRAHT_Y}" x2="{x1}" y2="{DRAHT_Y}" stroke-width="{st}"/>']
    return (f'<g transform="translate({f(OBUS_X + 340 * s)} {92 + SZENE_DY}) scale({-s} {s})" fill="none" stroke="#00E5FF" '
            f'stroke-width="2" stroke-opacity="0.9" stroke-linecap="round">'
            '<title>Obus: Umriss mit Stromabnehmer am Fahrdraht (Seitenansicht)</title>'
            + umriss + "".join(dach) + '</g>')


def plakette_figur():
    """Figur wie bisher (Ort, Größe), erhobene Hand zum Gruß wie bei Pioneer, daneben Laptop auf dem Werkstattwagen."""
    d = SZENE_DY
    y = lambda v: f(v + d)
    fig = (f'<g><title>Figur grüßt mit erhobener Hand; daneben ein roter Laptop auf dem Werkstattwagen, Kabel zum Obus</title>'
           f'<g fill="none" stroke="#FFFFFF" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round">'
           f'<circle cx="1223.0" cy="{y(178.3)}" r="10.9" fill="#0B131E"/>'
           # Rumpf, Beine; Gruß-Arm (Oberarm zur Seite, Unterarm senkrecht); andere Hand am Wagen
           f'<path d="M1223.0 {y(190.8)}L1223.0 {y(236.0)}M1223.0 {y(236.0)}L1204.3 {y(284.4)}'
           f'M1223.0 {y(236.0)}L1243.3 {y(284.4)}M1223.0 {y(195.5)}L1203.0 {y(199.0)}L1199.0 {y(172.0)}'
           f'M1223.0 {y(195.5)}L1239.0 {y(210.0)}L1250.0 {y(226.0)}"/></g>'
           )
    # Werkstattwagen mit Schubladen (Weiß wie die Figur, deckt den Obus-Umriss ab),
    # darauf der Laptop von der Seite (Rot = Gerät); das Kabel läuft über das Hinterrad zur Flanke
    wagen = (f'<g fill="none" stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">'
             f'<rect x="1251" y="{y(238)}" width="34" height="37" rx="2" fill="#0B131E"/>'
             f'<path d="M1251 {y(250.5)}H1285M1251 {y(262.5)}H1285M1264 {y(244.5)}H1272M1264 {y(256.5)}H1272'
             f'M1264 {y(268.5)}H1272M1251 {y(240)}L1247 {y(228)}"/>'
             f'<circle cx="1256" cy="{y(279.5)}" r="3.5" fill="#0B131E"/><circle cx="1280" cy="{y(279.5)}" r="3.5" fill="#0B131E"/></g>'
             f'<g fill="#C1121F"><rect x="1253" y="{y(231.5)}" width="31" height="6.5" rx="2"/>'
             f'<path d="M1277 {y(233)}L1282 {y(207)}L1288.5 {y(208.2)}L1283.5 {y(233.5)}Z"/></g>'
             f'<path d="M1284 {y(231)}C1298 {y(231)} 1300 {y(206)} 1318 {y(204)}S1350 {y(208)} 1362 {y(206)}" '
             f'fill="none" stroke="#00E5FF" stroke-width="2.5" stroke-linecap="round"/>'
             f'<rect x="1361" y="{y(201.5)}" width="9" height="9" rx="1.5" fill="#00E5FF"/>'
             '</g>')
    return fig + wagen


def plakette_beruf():
    """Beruf-Gruppe als Dreieck rechts neben der Bahn: Diagnose oben, Datenbus unten links, Mechanik unten rechts."""
    mech, mb, mh = mechanik_inhalt()
    s = 0.5
    return ('<g><title>Beruf: Kfz-Mechatroniker (Meister) — Diagnose, Datenbus, Mechanik</title>'
            f'<g transform="translate({f(1250 - 100 * s)} 448) scale({s})"><title>Diagnose</title>{diagnose_inhalt()}</g>'
            f'<g transform="translate({f(1130 - 166 * s)} 595) scale({s})"><title>Datenbus</title>{datenbus_inhalt()}</g>'
            f'<g transform="translate({f(1368 - mb / 2 * s)} {f(695 - mh * s)}) scale({s})"><title>Mechanik</title>{mech}</g>'
            '</g>')


def plakette(text, kleinform):
    """v05-Plakette auf v06 bringen."""
    # großer Bus -> Obus
    alt_bus = re.search(r'<g transform="translate\(1028 92\) scale\(1\.3\)".*?</g>\n', text, re.S)
    assert alt_bus
    text = text.replace(alt_bus.group(0), plakette_obus() + "\n")
    # Bodenlinie und Maßstabsleiste mit der Szene nach unten
    text = text.replace('<line x1="998" y1="284.4" x2="1500" y2="284.4"',
                        f'<line x1="{OBUS_X - 30}" y1="{f(284.4 + SZENE_DY)}" x2="{OBUS_X + 472}" y2="{f(284.4 + SZENE_DY)}"')
    text = re.sub(r'(<line x1="11[678]\d\.\d" y1=")([\d.]+)(" x2="11[678]\d\.\d" y2=")([\d.]+)"',
                  lambda m: f'{m.group(1)}{f(float(m.group(2)) + SZENE_DY)}{m.group(3)}{f(float(m.group(4)) + SZENE_DY)}"',
                  text)
    # Figur mit Stock und Schraubenschlüssel -> Figur mit Gruß, Laptop auf dem Wagen
    alt_fig = re.search(r'^<g><title>Figur in Grundstellung[^\n]*\n', text, re.M)
    assert alt_fig
    text = text.replace(alt_fig.group(0), plakette_figur() + "\n")
    # Werkstatt -> Beruf-Gruppe
    alt_werk = re.search(r'^<g><title>Werkstatt:[^\n]*\n', text, re.M)
    assert alt_werk
    text = text.replace(alt_werk.group(0), plakette_beruf() + "\n")
    # Medaille: Kleinform des neuen Logos statt nur Rot und Basis
    alt_med = re.search(r'^<g clip-path="url\(#med\)">[^\n]*\n', text, re.M)
    assert alt_med
    innen = re.search(r"<defs>(.*?)</defs>\n(<g clip-path.*</g>)</svg>", kleinform, re.S)
    defs, inhalt = innen.group(1).replace('id="kreis"', 'id="kreis-med"'), innen.group(2).replace("#kreis", "#kreis-med")
    text = text.replace(alt_med.group(0),
                        f'<svg x="72" y="867" width="76" height="76" viewBox="0 0 1080 1080"><title>Logo-Medaille (Kleinform)</title>'
                        f'<defs>{defs}</defs>{inhalt}</svg>\n')
    # Roboter-Gruppe (Arm und ROBOTER-Tabelle) unverändert in die Bahnschleife unten links
    zeilen = re.findall(r'^(?:<path [^\n]*transform="translate\((?:1170\.0|1248\.0|1288\.8) [^\n]*'
                        r'|<g transform="translate\(1025\.0 587\.0\) scale\(0\.6\)">[^\n]*)\n', text, re.M)
    assert len(zeilen) == 22, len(zeilen)
    for z in zeilen:
        text = text.replace(z, "", 1)
    roboter = (f'<g transform="translate({ROBOTER_DX} {ROBOTER_DY})"><title>Roboter: Roboterarm und ROBOTER-Tabelle</title>\n'
               + "".join(zeilen) + '</g>\n')
    text = text.replace('<path d="M152 900 ', roboter + '<path d="M152 900 ', 1)
    alt_schleife = ("C157.5 873.3 168.7 791.7 185.0 740.0 C201.3 688.3 215.8 620.8 250.0 590.0 "
                    "C284.2 559.2 343.3 556.7 390.0 555.0 C436.7 553.3 495.8 564.2 530.0 580.0 "
                    "C564.2 595.8 583.3 618.3 595.0 650.0 C606.7 681.7 590.8 731.7 600.0 770.0 "
                    "C609.2 808.3 616.7 855.8 650.0 880.0 C683.3 904.2 751.7 914.2 800.0 915.0")
    assert alt_schleife in text
    text = text.replace(alt_schleife,
                        "C150.0 860.0 148.0 790.0 158.0 730.0 C168.0 670.0 185.0 600.0 230.0 565.0 "
                        "C270.0 535.0 340.0 528.0 400.0 528.0 C470.0 528.0 560.0 538.0 600.0 565.0 "
                        "C640.0 592.0 640.0 640.0 635.0 690.0 C630.0 740.0 618.0 790.0 628.0 830.0 "
                        "C638.0 870.0 660.0 895.0 700.0 905.0 C740.0 915.0 770.0 915.0 800.0 915.0")
    # Bahn: letztes Stück zur Figur, die jetzt tiefer steht
    text = text.replace(
        "C996.7 568.3 985.3 519.2 996.0 480.0 C1006.7 440.8 1022.2 414.9 1060.0 385.0 C1097.8 355.1 1195.8 314.5 1223.0 300.4",
        f"C996.7 568.3 1005.0 505.0 1040.0 470.0 "
        f"C1075.0 435.0 1195.8 {f(314.5 + SZENE_DY)} 1223.0 {f(300.4 + SZENE_DY)}")
    text = text.replace('<path d="M1228.3 297.6L1212.9 315.8L1204.7 299.8Z"',
                        f'<path d="M1228.3 {f(297.6 + SZENE_DY)}L1212.9 {f(315.8 + SZENE_DY)}L1204.7 {f(299.8 + SZENE_DY)}Z"')
    text = re.sub(r"<desc>.*?</desc>", (
        "<desc>Nach dem Muster der Pioneer-Plakette (1972), Stand v06 (" + DATUM + "). Unten rechts die "
        "Einheit: ein Bit, zwei Kreise mit 0 und 1. Links das Kali Clock System als Karte. Oben rechts "
        "eine Figur vor einem Obus als Maßstab: sie grüßt mit erhobener Hand wie die Figur auf der "
        "Pioneer-Plakette; neben ihr ein roter Laptop auf dem Werkstattwagen, ein Kabel führt zum Obus. Der Obus "
        "zeigt in der Seitenansicht einen Stromabnehmer am Fahrdraht. "
        "Unten links in der Bahnschleife die Roboter-Gruppe: Roboterarm und das Wort "
        "ROBOTER in Cyan, je Buchstabe links der Hex-Wert und rechts der Binärwert (0x52  R  0b0101.0010). "
        "Rechts unter dem Obus die Beruf-Gruppe (Kfz-Mechatroniker, Meister) als Dreieck: oben Diagnose (Laptop), unten links der "
        "Datenbus (CAN-Bus mit zwei Datenleitungen, Steuergeräte SG1 bis SG4), unten rechts die "
        f"Mechanik (Zahnradpaar {Z1} und {Z2} Zähne, gleicher Modul). Eine freihändige Bahn führt vom Logo "
        "unten links zur Figur am Obus, vorbei an Roboter, Kali, Sport und Beruf. Farbregel: Rot markiert je "
        "Gruppe das Gerät (Klinge, Kettlebell, Wand, Rad, Matte, Laptop der Diagnose, Laptop am Wagen), dünne rote Linien in "
        "Linienrot #EE4451; alles andere ist Cyan oder Weiß.</desc>"), text, flags=re.S)
    return text


# =============================================================== Ausgabe
def main():
    ziel = ROOT / (sys.argv[1] if len(sys.argv) > 1 else "entwurf")
    ziel.mkdir(exist_ok=True)

    # Piktogramme
    mech, mb, mh = mechanik_inhalt()
    pik = {
        "obus": ("Obus", "Obus in Seitenansicht, Fahrtrichtung links wie im Logo: Wagenkasten, Fenster, "
                 "Tür, zwei Räder; ein Stromabnehmer schräg nach hinten oben, Schleifschuh am Fahrdraht "
                 "(in der Seitenansicht decken sich beide Stangen und beide Drähte). Steht für den [Ort]er Obus und den Beruf.",
                 f'<g transform="translate(340 0) scale(-1 1)">{obus_logo_inhalt()}</g>',
                 "-14 -104 384 266"),
        "diagnose": ("Diagnose", "Aufgeklappter Laptop: Die Fehlersuche beginnt am Laptop.",
                     diagnose_inhalt(), "-28 -4 256 178"),
        "datenbus": ("Datenbus", "CAN-Bus mit zwei Datenleitungen (CAN-H, CAN-L); vier Steuergeräte "
                     "SG1 bis SG4 abwechselnd oben und unten, jedes mit zwei Stichleitungen an "
                     "beiden Datenleitungen.",
                     datenbus_inhalt(), "0 -4 332 200"),
        "mechanik": ("Mechanik", f"Zahnradpaar im Eingriff, gleicher Modul: {Z1} und {Z2} Zähne, "
                     f"Übersetzung i = {Z1}/{Z2} = {Z1 / Z2:.2f}".replace(".", ",") + ".",
                     mech, f"-4 -4 {f(mb + 8)} {f(mh + 8)}"),
    }
    for name, (titel, desc, inhalt, vb) in pik.items():
        (ziel / f"piktogramm-{name}.svg").write_text(piktogramm_svg(titel, desc, inhalt, vb), encoding="utf-8")

    # Logo
    for fmt, dy in (("quadrat", 0), ("status", 420), ("rund", 0)):
        (ziel / f"logo-jan-{fmt}.svg").write_text(logo(git(f"master/logo-jan-{fmt}.svg"), dy), encoding="utf-8")
    subprocess.run([sys.executable, str(ROOT / "skripte" / "kleinform.py"), str(ziel)], check=True)
    kleinform = (ziel / "logo-jan-rund-klein.svg").read_text(encoding="utf-8")

    # Plakette
    (ziel / "plakette-jan.svg").write_text(plakette(git("master/plakette-jan.svg"), kleinform), encoding="utf-8")
    print("geschrieben nach", ziel.relative_to(ROOT))


if __name__ == "__main__":
    main()
