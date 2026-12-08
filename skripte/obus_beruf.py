#!/usr/bin/env python3
"""Obus und Beruf-Gruppe (Logo v07, Plakette v08).

Erzeugt aus den v05-Mastern (Git-Tag v05-vor-obus) das Logo v07 und die Plakette v08
(v08 = v07 mit der neuen Kleinform in der Medaille):

- Piktogramme als eigene SVG-Dateien: Obus, Diagnose, Datenbus, Mechanik und die
  drei weiteren Logo-Piktogramme Kettlebell, Stock und Klinge, Roboterarm
  (unverändert aus dem Logo);
- Logo (Quadrat, Status, Rund): der Bus wird ein Obus mit Fahrtrichtung rechts
  (Türseite zum Betrachter wie im Rechtsverkehr), um OBUS_DX/OBUS_DY nach rechts
  unten verschoben, damit Stange und Fahrdraht über dem Heck Abstand zum
  Code-Streifen halten; sonst unverändert;
- Plakette: großer Bus als Obus (Fahrtrichtung rechts wie im Logo), Szene mit grüßender Figur und rotem Laptop auf dem
  Werkstattwagen (gespiegelt zu v06), Beruf-Gruppe (Diagnose, Datenbus, Mechanik) statt Werkstatt,
  Medaille mit der Kleinform des neuen Logos.

v06 (07.12.2026) hatte den Obus gespiegelt (Fahrtrichtung links); der Stand liegt im
Git-Tag v06-vor-korrektur.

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
DATUM = "08.12.2026"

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


# Lage im Logo gegenüber dem v05-Bus: nach rechts unten, damit Stange und Fahrdraht
# über dem Heck (links) Abstand zum Code-Streifen halten. Gemessen am Render 1080 px:
# 47 px zum Code-Streifen (Regel unten mindestens 22 px), 55 px zum Roboterarm,
# äußerster Punkt r = 442 px (Schutzzone 505 px).
OBUS_DX, OBUS_DY = 75, 30


def obus_logo_gruppe(tx, ty, s=1.008):
    """Obus-Gruppe fürs Logo: Fahrtrichtung rechts, Türseite zum Betrachter, Stange nach links oben.

    (tx, ty) ist die linke obere Ecke des Wagenkastens wie beim bisherigen Bus;
    die Gruppe liegt um OBUS_DX/OBUS_DY daneben.
    """
    return (f'<g transform="translate({f(tx + OBUS_DX)} {f(ty + OBUS_DY)}) scale({s})"><title>Obus</title>'
            + obus_logo_inhalt() + '</g>')


# =============================================================== Berufs-Piktogramme
# Gleicher Strich wie die Piktogramme der Plakette (Linien 10 bis 13 Einheiten,
# dort auf 0,5 verkleinert), Höhe etwa 180 Einheiten.

def rechtecksignal(x0, x1, y_tief, y_hoch, pulse=3):
    """Rechtecksignal als Linienzug: Ruhepegel, pulse Rechteckpulse (Tastgrad 1/2), Ruhepegel."""
    n = 2 * pulse + 1                     # tief, hoch, tief, … , tief
    w = (x1 - x0) / n
    pkt = [(x0, y_tief)]
    for k in range(1, n):
        x = x0 + k * w
        y_vor, y_nach = (y_tief, y_hoch) if k % 2 else (y_hoch, y_tief)
        pkt += [(x, y_vor), (x, y_nach)]
    pkt.append((x1, y_tief))
    return " ".join(f"{f(a)},{f(b)}" for a, b in pkt)


def diagnose_inhalt():
    """Aufgeklappter Laptop in Rot (Gerät der Beruf-Gruppe): Bildschirm mit Rahmen, Unterteil mit Griffmulde.

    Auf dem Bildschirm ein Rechtecksignal wie am Oszilloskop: eine Linie, drei Pulse,
    Cyan wie die übrigen Technik-Linien (Entscheidung Jan, 08.12.2026, statt Code-Grün),
    Strich 6 mit runden Enden (bei 96 px Piktogrammhöhe gut 3 px).
    """
    return (
        f'<rect x="0" y="0" width="200" height="132" rx="10" fill="{ROT}"/>'
        f'<rect x="12" y="12" width="176" height="108" rx="3" fill="{BASIS}"/>'
        f'<polyline points="{rechtecksignal(26, 174, 92, 40)}" fill="none" stroke="{CYAN}" '
        f'stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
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


def datenbus_inhalt(leitung=8, stich=6, punkt=7, luecke=14, beschriftung=True):
    """CAN-Bus: zwei Datenleitungen (CAN-H oben, CAN-L unten), vier Steuergeräte SG1 bis SG4
    abwechselnd oben und unten. Jedes Steuergerät hängt mit zwei Stichleitungen an beiden
    Datenleitungen: die innere endet an der nahen Leitung, die äußere kreuzt sie (mit Lücke,
    ohne Verbindung) und endet an der fernen; Verbindungspunkte nur an den Anschlüssen.

    Vorgaben = einzelnes Piktogramm; die Plakette setzt kräftigere Striche und lässt die
    Beschriftung weg (siehe plakette_beruf).
    """
    y_h, y_l = 82, 112             # CAN-H, CAN-L
    x0, x1 = 8, 324
    sg = ((50, True, "SG1"), (124, False, "SG2"), (198, True, "SG3"), (272, False, "SG4"))
    t = [f'<g stroke="{CYAN}" stroke-width="{f(leitung)}" stroke-linecap="round" fill="none">'
         f'<line x1="{x0}" y1="{y_h}" x2="{x1}" y2="{y_h}"/><line x1="{x0}" y1="{y_l}" x2="{x1}" y2="{y_l}"/></g>']
    for x, oben, name in sg:
        y_rand = 46 if oben else 148                 # Kante des Steuergeräts
        nah, fern = (y_h, y_l) if oben else (y_l, y_h)
        xn, xf = x - 12, x + 12
        h = leitung / 2 + 5                          # halbe Lücke um die nahe Leitung
        t.append(f'<line x1="{xn}" y1="{y_rand}" x2="{xn}" y2="{nah}" stroke="{CYAN}" stroke-width="{f(stich)}"/>')
        t.append(f'<line x1="{xf}" y1="{f(nah - h if oben else nah + h)}" x2="{xf}" y2="{f(nah + h if oben else nah - h)}" '
                 f'stroke="{BASIS}" stroke-width="{f(luecke)}"/>')
        t.append(f'<line x1="{xf}" y1="{y_rand}" x2="{xf}" y2="{fern}" stroke="{CYAN}" stroke-width="{f(stich)}"/>')
        t.append(f'<circle cx="{xn}" cy="{nah}" r="{f(punkt)}" fill="{CYAN}"/><circle cx="{xf}" cy="{fern}" r="{f(punkt)}" fill="{CYAN}"/>')
        y = 2 if oben else 148
        t.append(f'<rect x="{x - 34}" y="{y}" width="68" height="44" rx="6" fill="{CYAN}"/>')
        if beschriftung:
            t.append(schrift(name, x, y + 31.5, 26, BASIS))
    return "".join(t)


# Zahnradpaar: gleicher Modul m; Rad 1 (klein) treibt Rad 2 (groß),
# Übersetzung i = z2/z1 = 12/8 = 1,5 (ins Langsame)
Z1, Z2, MODUL = 8, 12, 12.6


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
    """Großes und kleines Rad im Eingriff; ein Zahn des kleinen sitzt in einer Lücke des großen.

    Hier c1/r1 = großes Rad (Z2, getrieben), c2/r2 = kleines Rad (Z1, treibend).
    """
    m = MODUL
    zg, zk = Z2, Z1                # großes, kleines Rad
    r1, r2 = m * zg / 2, m * zk / 2
    a = r1 + r2                    # Achsabstand = m (z1 + z2) / 2
    winkel = -28.0                 # Lage des kleinen Rads (Grad, oben rechts)
    c1 = (r1 + 0.8 * m, 0)
    c2 = (c1[0] + a * math.cos(math.radians(winkel)), c1[1] + a * math.sin(math.radians(winkel)))
    phase1 = winkel + 180 / zg     # großes Rad: Lücke zur Achslinie
    phase2 = winkel + 180          # kleines Rad: Zahn zur Achslinie
    d1, n1 = zahnrad(*c1, zg, m, phase1)
    d2, n2 = zahnrad(*c2, zk, m, phase2)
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
        f"<desc>Logo v07 ({DATUM}): zwei Seiten einer Medaille. Oben links Sport (Kettlebell mit "
        "Pulslinie für Kraft und Ausdauer, gekreuzte Stock und Klinge für Kali) in Basis auf Rot, "
        "unten rechts Technik (Obus in Seitenansicht, Fahrtrichtung rechts mit der Türseite, Stromabnehmer am Fahrdraht "
        "für den Obus und den Beruf (Kfz-Mechaniker für Obusse und Dieselbusse, Meister im Kraftfahrzeugtechniker-Handwerk); Roboterarm) in Cyan auf Basis. "
        "Diagonale 32,2 Grad durch die Bildmitte. Auf der Diagonale das Wort ROBOTER als Code: "
        "auf der roten Seite je Buchstabe der Hex-Wert (weiß), auf der dunklen der Binärwert in "
        "Terminal-Grün und darunter der Buchstabe in Linienrot #EE4451 (JetBrains Mono Bold), "
        "von 0x52 = 0b0101.0010 = R bis 0x52 = 0b0101.0010 = R.</desc>"), text, flags=re.S)
    return text


# =============================================================== Plakette
ROBOTER_DX, ROBOTER_DY = -848, 48   # Roboter-Gruppe in die Bahnschleife unten links
OBUS_X = 972        # linke Kante des großen Obus (v05: Bus bei 1028, Front rechts)
OBUS_S = 1.3
SZENE_DY = 90          # Szene am Obus nach unten, damit die Fahrleitung Platz hat
# v07: Obus wieder Front rechts; Figur, Wagen, Kabel und Maßstab gegenüber v06 an der
# Mitte des Obus gespiegelt (x -> SPIEGEL - x), damit die Szene zum Obus passt
SPIEGEL = 2 * OBUS_X + 340 * OBUS_S         # 2 × Mitte des Obus (1193)
# v08: Figur und Wagen rechts neben die Front (Obus frei), Kabel zur Diagnosebuchse
# (OBD) am Fahrerarbeitsplatz bei Tür 1; Maßstab und Bahnende wandern mit
FIGUR_DX = 331


def plakette_obus():
    """Großer Obus als Umriss (Strich 2 wie bisher), Stange und Fahrdraht Strich 5 (= 6,5 px)."""
    s = OBUS_S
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
    return (f'<g transform="translate({f(OBUS_X)} {92 + SZENE_DY}) scale({s})" fill="none" stroke="#00E5FF" '
            f'stroke-width="2" stroke-opacity="0.9" stroke-linecap="round">'
            '<title>Obus: Umriss mit Stromabnehmer am Fahrdraht (Seitenansicht)</title>'
            + umriss + "".join(dach) + '</g>')


def plakette_figur():
    """Figur wie bisher (Größe), erhobene Hand zum Gruß wie bei Pioneer, daneben Laptop auf dem Werkstattwagen.

    Gezeichnet in den Koordinaten von v06 (Obus Front links), als Ganzes an der Obus-Mitte
    gespiegelt. Der Laptop am Wagen ist von der Seite zu sehen (Bildschirm als Kante),
    daher ohne Rechtecksignal.
    """
    d = SZENE_DY
    y = lambda v: f(v + d)
    fig = (f'<g><title>Figur grüßt mit erhobener Hand; daneben ein roter Laptop auf dem Werkstattwagen, '
           f'Kabel durch Tür 1 zur Diagnosebuchse am Fahrerarbeitsplatz</title>'
           f'<g transform="translate({f(SPIEGEL + FIGUR_DX)} 0) scale(-1 1)">'
           f'<g fill="none" stroke="#FFFFFF" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round">'
           f'<circle cx="1223.0" cy="{y(178.3)}" r="10.9" fill="#0B131E"/>'
           # Rumpf, Beine; Gruß-Arm (Oberarm zur Seite, Unterarm senkrecht); andere Hand am Wagen
           f'<path d="M1223.0 {y(190.8)}L1223.0 {y(236.0)}M1223.0 {y(236.0)}L1204.3 {y(284.4)}'
           f'M1223.0 {y(236.0)}L1243.3 {y(284.4)}M1223.0 {y(195.5)}L1203.0 {y(199.0)}L1199.0 {y(172.0)}'
           f'M1223.0 {y(195.5)}L1239.0 {y(210.0)}L1250.0 {y(226.0)}"/></g>'
           )
    # Werkstattwagen mit Schubladen (Weiß wie die Figur), darauf der Laptop von der Seite
    # (Rot = Gerät); das Kabel (absolut gezeichnet) läuft über die Front zur Diagnosebuchse
    # unter dem Fahrerfenster, zwischen Tür 1 und Front
    wagen = (f'<g fill="none" stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">'
             f'<rect x="1251" y="{y(238)}" width="34" height="37" rx="2" fill="#0B131E"/>'
             f'<path d="M1251 {y(250.5)}H1285M1251 {y(262.5)}H1285M1264 {y(244.5)}H1272M1264 {y(256.5)}H1272'
             f'M1264 {y(268.5)}H1272M1251 {y(240)}L1247 {y(228)}"/>'
             f'<circle cx="1256" cy="{y(279.5)}" r="3.5" fill="#0B131E"/><circle cx="1280" cy="{y(279.5)}" r="3.5" fill="#0B131E"/></g>'
             f'<g fill="#C1121F"><rect x="1253" y="{y(231.5)}" width="31" height="6.5" rx="2"/>'
             f'<path d="M1277 {y(233)}L1282 {y(207)}L1288.5 {y(208.2)}L1283.5 {y(233.5)}Z"/></g>'
             '</g>')
    lx = SPIEGEL + FIGUR_DX - 1284          # linkes Ende des Laptops (absolut)
    kabel = (f'<path d="M{f(lx)} {y(231)}C{f(lx - 12)} {y(231)} {f(lx - 16)} {y(214)} {f(lx - 30)} {y(210)}'
             f'S{f(lx - 48)} {y(205)} {f(lx - 54)} {y(204)}" '
             f'fill="none" stroke="#00E5FF" stroke-width="2.5" stroke-linecap="round"/>'
             f'<rect x="{f(lx - 62)}" y="{y(199.5)}" width="9" height="9" rx="1.5" fill="#00E5FF"/>')
    return fig + wagen + kabel + '</g>'


def plakette_beruf():
    """Beruf-Gruppe als Dreieck rechts neben der Bahn: Diagnose oben, Datenbus unten links, Mechanik unten rechts."""
    mech, mb, mh = mechanik_inhalt()
    s = 0.5
    # Datenbus (v07): größer (0,6 statt 0,5) und mit kräftigerem Strich (Leitung 7,8 px,
    # Stich 6 px statt 4 und 3 px), damit er so schwer wirkt wie Laptop und Zahnradpaar;
    # ohne SG-Beschriftung, die in Kali-Ziffergröße (19 px) nicht in die Kästen passt
    sb = 0.6
    bus = datenbus_inhalt(leitung=13, stich=10, punkt=10, luecke=20, beschriftung=False)
    return ('<g><title>Beruf: Kfz-Mechaniker für Obusse und Dieselbusse, Meister im Kraftfahrzeugtechniker-Handwerk — Diagnose, Datenbus, Mechanik</title>'
            f'<g transform="translate({f(1250 - 100 * s)} 448) scale({s})"><title>Diagnose</title>{diagnose_inhalt()}</g>'
            f'<g transform="translate({f(1140 - 166 * sb)} {f(695 - 196 * sb)}) scale({sb})"><title>Datenbus</title>{bus}</g>'
            f'<g transform="translate({f(1368 - mb / 2 * s)} {f(695 - mh * s)}) scale({s})"><title>Mechanik</title>{mech}</g>'
            '</g>')


def plakette(text, kleinform):
    """v05-Plakette auf v08 bringen."""
    # großer Bus -> Obus
    alt_bus = re.search(r'<g transform="translate\(1028 92\) scale\(1\.3\)".*?</g>\n', text, re.S)
    assert alt_bus
    text = text.replace(alt_bus.group(0), plakette_obus() + "\n")
    # Bodenlinie und Maßstabsleiste mit der Szene nach unten
    text = text.replace('<line x1="998" y1="284.4" x2="1500" y2="284.4"',
                        f'<line x1="{OBUS_X - 30}" y1="{f(284.4 + SZENE_DY)}" x2="{OBUS_X + 590}" y2="{f(284.4 + SZENE_DY)}"')
    def massstab(m):
        x1, y1, x2, y2 = (float(v) for v in m.groups())
        return (f'<line x1="{f(SPIEGEL + FIGUR_DX - x1)}" y1="{f(y1 + SZENE_DY)}" '
                f'x2="{f(SPIEGEL + FIGUR_DX - x2)}" y2="{f(y2 + SZENE_DY)}"')
    text, n = re.subn(r'<line x1="(11[678]\d\.\d)" y1="([\d.]+)" x2="(11[678]\d\.\d)" y2="([\d.]+)"',
                      massstab, text)
    assert n == 3, n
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
    innen = re.search(r"</desc>\n(<g>.*</g>)</svg>", kleinform, re.S)
    assert innen, "Kleinform nicht erkannt (skripte/kleinform.py)"
    text = text.replace(alt_med.group(0),
                        f'<svg x="72" y="867" width="76" height="76" viewBox="0 0 1080 1080"><title>Logo-Medaille (Kleinform v08)</title>'
                        f'{innen.group(1)}</svg>\n')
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
    # Ende bei der gespiegelten Figur (x 1223 -> 1163), gleiche Endrichtung wie v06
    dx = SPIEGEL - 2 * 1223.0 + FIGUR_DX
    alt_ende = "C996.7 568.3 985.3 519.2 996.0 480.0 C1006.7 440.8 1022.2 414.9 1060.0 385.0 C1097.8 355.1 1195.8 314.5 1223.0 300.4"
    assert alt_ende in text
    text = text.replace(alt_ende,
        f"C996.7 568.3 1005.0 505.0 1040.0 470.0 "
        f"C1110.0 415.0 {f(1223.0 + dx - 54.4)} {f(300.4 + SZENE_DY + 28.2)} {f(1223.0 + dx)} {f(300.4 + SZENE_DY)}")
    alt_pfeil = '<path d="M1228.3 297.6L1212.9 315.8L1204.7 299.8Z"'
    assert alt_pfeil in text
    text = text.replace(alt_pfeil,
                        f'<path d="M{f(1228.3 + dx)} {f(297.6 + SZENE_DY)}L{f(1212.9 + dx)} {f(315.8 + SZENE_DY)}'
                        f'L{f(1204.7 + dx)} {f(299.8 + SZENE_DY)}Z"')
    text = re.sub(r"<desc>.*?</desc>", (
        "<desc>Nach dem Muster der Pioneer-Plakette (1972), Stand v08 (" + DATUM + "). Unten rechts die "
        "Einheit: ein Bit, zwei Kreise mit 0 und 1. Links das Kali Clock System als Karte. Oben rechts "
        "ein Obus und rechts neben seiner Front eine Figur als Maßstab: sie grüßt mit erhobener Hand wie die Figur auf der "
        "Pioneer-Plakette; neben ihr ein roter Laptop auf dem Werkstattwagen, ein Kabel führt durch Tür 1 zur "
        "Diagnosebuchse (OBD) am Fahrerarbeitsplatz. Der Obus "
        "fährt nach rechts und zeigt die Türseite; in der Seitenansicht ein Stromabnehmer am Fahrdraht. "
        "Unten links in der Bahnschleife die Roboter-Gruppe: Roboterarm und das Wort "
        "ROBOTER in Cyan, je Buchstabe links der Hex-Wert und rechts der Binärwert (0x52  R  0b0101.0010). "
        "Rechts unter dem Obus die Beruf-Gruppe (Kfz-Mechaniker für Obusse und Dieselbusse, Meister im Kraftfahrzeugtechniker-Handwerk) als Dreieck: oben Diagnose (Laptop mit "
        "Rechtecksignal), unten links der Datenbus (CAN-Bus mit zwei Datenleitungen, vier Steuergeräte), unten rechts die "
        f"Mechanik (Zahnradpaar, das kleine Rad mit {Z1} Zähnen treibt das große mit {Z2}, gleicher Modul). Eine freihändige Bahn führt vom Logo "
        "unten links zur Figur neben dem Obus, vorbei an Roboter, Kali, Sport und Beruf. Farbregel: Rot markiert je "
        "Gruppe das Gerät (Klinge, Kettlebell, Wand, Rad, Matte, Laptop der Diagnose, Laptop am Wagen), dünne rote Linien in "
        "Linienrot #EE4451; alles andere ist Cyan oder Weiß.</desc>"), text, flags=re.S)
    return text


# =============================================================== Logo-Piktogramme einzeln
# Gruppen des Logos (v05-Master, in v06/v07 unverändert) als eigene Dateien, für die
# Kacheln in Styleguide und Präsentation. Farben wie im Logo: Kettlebell und Stock
# und Klinge in Basis für roten Grund (die roten Teile trennen Flächen), Roboterarm
# in Cyan für Basis. viewBox = Umriss der Form mit 7 Einheiten Rand.
LOGO_PIKTOGRAMME = {
    "kettlebell": ("Kraft &amp; Ausdauer", "Kettlebell", "4 -5 330 202",
                   "Kettlebell mit Pulslinie in Basis, für roten Grund (Kraft und Ausdauer)."),
    "stock-klinge": ("Stock &amp; Klinge", "Stock und Klinge", "1 -1 244 244",
                     "Stock und Klinge gekreuzt in Basis, für roten Grund (Kali); die roten Kanten trennen Stock und Klinge."),
    "roboterarm": ("Roboter", "Roboterarm", "21 10 186 207",
                   "Knickarm mit Greifer in Cyan, für Basis (Robotik, AMR-Projekt)."),
}


def logo_piktogramm(svg, titel_logo):
    """Inhalt der Logo-Gruppe mit dem Titel titel_logo, ohne Lage-Transformation."""
    m = re.search(r'<g transform="translate\([\d.]+ [\d.]+\) scale\(1\.\d+\)"><title>'
                  + re.escape(titel_logo) + r'</title>(.*?)</g>\n', svg, re.S)
    assert m, titel_logo
    return m.group(1)


# =============================================================== Ausgabe
def main():
    ziel = ROOT / (sys.argv[1] if len(sys.argv) > 1 else "entwurf")
    ziel.mkdir(exist_ok=True)

    # Piktogramme
    mech, mb, mh = mechanik_inhalt()
    pik = {
        "obus": ("Obus", "Obus in Seitenansicht, Fahrtrichtung rechts wie im Logo: Türseite (im Rechtsverkehr "
                 "rechts) zum Betrachter, Wagenkasten, Fenster, zwei Türen, zwei Räder; ein Stromabnehmer schräg nach "
                 "hinten oben (links oben), Schleifschuh am Fahrdraht "
                 "(in der Seitenansicht decken sich beide Stangen und beide Drähte). Steht für den Obus und den Beruf.",
                 obus_logo_inhalt(), "-30 -104 384 266"),
        "diagnose": ("Diagnose", "Aufgeklappter Laptop mit Rechtecksignal (drei Pulse, Cyan) wie am "
                     "Oszilloskop: Die Fehlersuche beginnt am Laptop, gemessen wird das Signal.",
                     diagnose_inhalt(), "-28 -4 256 178"),
        "datenbus": ("Datenbus", "CAN-Bus mit zwei Datenleitungen (CAN-H, CAN-L); vier Steuergeräte "
                     "SG1 bis SG4 abwechselnd oben und unten, jedes mit zwei Stichleitungen an "
                     "beiden Datenleitungen.",
                     datenbus_inhalt(), "0 -4 332 200"),
        "mechanik": ("Mechanik", f"Zahnradpaar im Eingriff, gleicher Modul: das kleine Rad (z1 = {Z1}) treibt das "
                     f"große (z2 = {Z2}), Übersetzung i = z2/z1 = {Z2}/{Z1} = " + f"{Z2 / Z1:g}".replace(".", ",")
                     + " (ins Langsame).",
                     mech, f"-4 -4 {f(mb + 8)} {f(mh + 8)}"),
    }
    quadrat = git("master/logo-jan-quadrat.svg")
    for name, (titel_logo, titel, vb, desc) in LOGO_PIKTOGRAMME.items():
        pik[name] = (titel, desc, logo_piktogramm(quadrat, titel_logo), vb)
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
