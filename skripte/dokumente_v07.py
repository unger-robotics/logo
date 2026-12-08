#!/usr/bin/env python3
"""Styleguide und Präsentation v07 als PDF (ReportLab), A4 quer.

Aufruf aus dem Projektordner (braucht reportlab, pillow, rsvg-convert, git):
    skripte/.venv/bin/python skripte/dokumente_v07.py
(Umgebung: python3 -m venv skripte/.venv && skripte/.venv/bin/pip install -r skripte/requirements.txt)
Erzeugt dokumente/logo-jan-styleguide-v07.pdf und
dokumente/logo-jan-praesentation-v07.pdf. Bilder kommen aus master/ und
export/ (vorher skripte/obus_beruf.py master und sh skripte/export.sh),
das v06-Logo für den Vergleich aus Git (Tag v06-vor-korrektur). Werte und Texte folgen notizen/Design-Farben-Cover-Bus-Bot-Berg.md.
Fließtext mindestens 9 pt. v07: Obus fährt nach rechts, Diagnose mit Rechtecksignal,
Übersetzung i = z2/z1, Kacheln aus den Einzel-Piktogrammen (dokumente_v06.py bleibt als Historie).
"""
import io
import subprocess
from pathlib import Path

from PIL import Image
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "latex" / "fonts"
DATUM = "2026-12-08"
VERSION = "v07"
W, H = landscape(A4)
RAND = 40

for name, datei in [("Oswald", "Oswald-Regular.ttf"), ("Oswald-Bold", "Oswald-Bold.ttf"),
                    ("Oswald-SemiBold", "Oswald-SemiBold.ttf"),
                    ("Mono", "JetBrainsMono-Regular.ttf"), ("Mono-Bold", "JetBrainsMono-Bold.ttf")]:
    pdfmetrics.registerFont(TTFont(name, str(FONTS / datei)))
pdfmetrics.registerFontFamily("Mono", normal="Mono", bold="Mono-Bold",
                              italic="Mono", boldItalic="Mono-Bold")

BASIS, ROT, LINIENROT = HexColor("#0B131E"), HexColor("#C1121F"), HexColor("#EE4451")
CYAN, GRUEN, WEISS = HexColor("#00E5FF"), HexColor("#00FF00"), HexColor("#FFFFFF")
TXT, MUT, LINIE, PANEL = HexColor("#1A2430"), HexColor("#5C6E82"), HexColor("#C9D5E2"), HexColor("#F2F6FA")
DUNKELPANEL = HexColor("#111C2B")

TEXT = ParagraphStyle("text", fontName="Mono", fontSize=9.5, leading=13.5, textColor=TXT)
KLEIN = ParagraphStyle("klein", parent=TEXT, fontSize=9, leading=12.5, textColor=MUT)
LABEL = ParagraphStyle("label", fontName="Oswald-Bold", fontSize=12, leading=15, textColor=TXT)
LABELROT = ParagraphStyle("labelrot", parent=LABEL, fontSize=11.5, textColor=ROT)


# --------------------------------------------------------------- Bilder
def rsvg(svg_text_or_path, breite, hoehe=None):
    """SVG (Pfad oder Text) mit rsvg-convert rendern -> PIL-Bild."""
    args = ["rsvg-convert"] + (["-w", str(breite)] if breite else []) + (["-h", str(hoehe)] if hoehe else [])
    if isinstance(svg_text_or_path, Path):
        out = subprocess.run(args + [str(svg_text_or_path)], capture_output=True, check=True).stdout
    else:
        out = subprocess.run(args, input=svg_text_or_path.encode(), capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(out))


def git_datei(commit, pfad):
    return subprocess.run(["git", "-C", str(ROOT), "show", f"{commit}:{pfad}"],
                          capture_output=True, check=True, text=True).stdout


def bild(c, img, x, y, w, h=None):
    """PIL-Bild in Punkten an (x, y) unten links setzen."""
    if h is None:
        h = w * img.height / img.width
    c.drawImage(ImageReader(img), x, y, w, h, mask="auto")
    return h


def klein_px(img, px):
    """Herunterrechnen auf px (Lanczos), wie ein Profilbild in der App."""
    return img.resize((px, px), Image.LANCZOS)


QUADRAT = Image.open(ROOT / "master" / "cover-bus-bot-berg-final-quadrat.png")
STATUS = Image.open(ROOT / "master" / "cover-bus-bot-berg-final-status.png")
RUND = Image.open(ROOT / "export" / "logo-jan-rund-1080.png")
KLEINFORM = rsvg(ROOT / "master" / "logo-jan-rund-klein.svg", 1080)
PLAKETTE = Image.open(ROOT / "export" / "plakette-jan.png")
RUND_V06 = rsvg(git_datei("v06-vor-korrektur", "master/logo-jan-rund.svg"), 1080)
PIKTO_SVG = {n: ROOT / "master" / f"piktogramm-{n}.svg"
             for n in ("obus", "diagnose", "datenbus", "mechanik", "kettlebell", "stock-klinge", "roboterarm")}


def kachel(name, grund, breite=400, hoehe=300, fuellung=0.78):
    """Einzel-Piktogramm vollständig und mittig auf seinem Grund (Rot oder Basis)."""
    img = rsvg(PIKTO_SVG[name], 1200).convert("RGBA")
    k = min(breite * fuellung / img.width, hoehe * fuellung / img.height)
    img = img.resize((round(img.width * k), round(img.height * k)), Image.LANCZOS)
    t = Image.new("RGBA", (breite, hoehe), grund)
    t.alpha_composite(img, ((breite - img.width) // 2, (hoehe - img.height) // 2))
    return t.convert("RGB")


# Kacheln für Bedeutungsebene und Medaille (v07: statt Ausschnitten aus dem Logo)
PIKTO = {
    "kettlebell": kachel("kettlebell", "#C1121F"),
    "stock": kachel("stock-klinge", "#C1121F"),
    "obus": kachel("obus", "#0B131E"),
    "roboter": kachel("roboterarm", "#0B131E"),
}


# --------------------------------------------------------------- Bausteine
def absatz(c, text, x, y_oben, breite, stil=TEXT):
    """Absatz mit Umbruch; y_oben = Oberkante. Gibt die Unterkante zurück."""
    p = Paragraph(text, stil)
    _, h = p.wrapOn(c, breite, 1000)
    p.drawOn(c, x, y_oben - h)
    return y_oben - h


def kopf(c, titel, unterzeile):
    c.setFillColor(TXT)
    c.setFont("Oswald-Bold", 26)
    c.drawString(RAND, H - 62, titel)
    absatz(c, unterzeile, RAND, H - 72, W - 2 * RAND, KLEIN)
    c.setFillColor(ROT)
    c.rect(RAND, H - 100, 64, 2.2, stroke=0, fill=1)


def fuss(c, dokument, seite, mitte=""):
    c.setFont("Mono", 8)
    c.setFillColor(MUT)
    c.drawString(RAND, 24, f"logo-jan — {dokument} {VERSION} — {DATUM}")
    if mitte:
        c.drawCentredString(W / 2, 24, mitte)
    c.drawRightString(W - RAND, 24, str(seite))


def titelseite(c, titel, ersetzt, dokument):
    c.setFillColor(ROT)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    steigung = 0.63  # tan 32,2°
    y0 = 30
    p = c.beginPath()
    p.moveTo(0, 0)
    p.lineTo(0, y0)
    p.lineTo(W, y0 + W * steigung)
    p.lineTo(W, 0)
    p.close()
    c.setFillColor(BASIS)
    c.drawPath(p, stroke=0, fill=1)
    c.setFillColor(white)
    c.setFont("Oswald-Bold", 44)
    c.drawString(RAND + 4, H - 100, titel)
    c.setFont("Mono", 10.5)
    c.drawString(RAND + 4, H - 122, f"Jan — Version {VERSION} — {DATUM}")
    c.drawString(RAND + 4, H - 138, ersetzt)
    c.setFont("Oswald-SemiBold", 17)
    c.drawString(RAND + 4, H - 176, "Bus · Roboter · Kraft & Ausdauer · Stock & Klinge")
    bild(c, RUND, W - 330, 60, 280)
    c.setFont("Mono", 8.5)
    c.drawString(RAND + 4, 30, f"logo-jan — {dokument} {VERSION} — {DATUM}")


def regeltabelle(c, zeilen, x, y, breite_label, breite_text, abstand=7, stil=TEXT):
    """Zeilen (Label, Text) untereinander; gibt die Unterkante zurück."""
    for label, text in zeilen:
        c.setFont("Oswald-Bold", 11)
        c.setFillColor(ROT)
        c.drawString(x, y - 11, label)
        unten = absatz(c, text, x + breite_label, y, breite_text, stil)
        y = unten - abstand
    return y


def panel(c, x, y, w, h, farbe=PANEL):
    c.setFillColor(farbe)
    c.roundRect(x, y, w, h, 4, stroke=0, fill=1)


def kontrastchip(c, x, y, fg, bg, wert, text, unter):
    c.setFillColor(bg)
    c.rect(x, y - 4, 26, 20, stroke=0, fill=1)
    c.setFillColor(fg)
    c.setFont("Oswald-Bold", 11)
    c.drawCentredString(x + 13, y + 2, "Aa")
    c.setFillColor(TXT)
    c.setFont("Mono-Bold", 10)
    c.drawString(x + 36, y + 6, wert)
    c.setFont("Mono", 9.5)
    c.drawString(x + 90, y + 6, text)
    c.setFillColor(MUT)
    c.setFont("Mono", 9)
    c.drawString(x + 90, y - 6, unter)


def cmyk(hexwert):
    r, g, b = (int(hexwert[i:i + 2], 16) / 255 for i in (1, 3, 5))
    k = 1 - max(r, g, b)
    if k >= 1:
        return "0/0/0/100"
    c_, m, y = ((1 - v - k) / (1 - k) for v in (r, g, b))
    return "/".join(str(round(v * 100)) for v in (c_, m, y, k))


def rgb(hexwert):
    return " ".join(str(int(hexwert[i:i + 2], 16)) for i in (1, 3, 5))


# =============================================================== Styleguide
def styleguide(pfad):
    c = canvas.Canvas(str(pfad), pagesize=(W, H), initialFontName="Mono", initialFontSize=9.5)
    c.setTitle("Logo Jan — Styleguide v07")
    c.setAuthor("Jan Unger")
    DOK = "Styleguide"
    seite = 1
    titelseite(c, "Styleguide", "ersetzt logo-jan-styleguide-v06.pdf (Obus mit Fahrtrichtung links)", DOK)
    c.showPage()

    # 2 Aufbau
    seite += 1
    kopf(c, "Aufbau & Konstruktion", "Quadrat 1080 × 1080 px — Maße aus den SVG-Mastern master/logo-jan-*.svg")
    s, x0, y0 = 330, RAND, 95
    bild(c, QUADRAT, x0, y0, s, s)
    k = s / 1080

    def P(u, v):
        return x0 + u * k, y0 + s - v * k
    c.setLineWidth(1)
    c.setDash(4, 3)
    c.setStrokeColor(white)
    cx, cy = P(540, 540)
    c.circle(cx, cy, 540 * k, stroke=1, fill=0)
    c.setStrokeColor(GRUEN)
    c.circle(cx, cy, 505 * k, stroke=1, fill=0)
    c.setDash()
    ax, ay = P(0, 880.5)
    c.setStrokeColor(white)
    c.line(ax, ay, ax + 70, ay)
    c.arc(ax - 46, ay - 46, ax + 46, ay + 46, 0, 32.2)
    c.setFillColor(white)
    c.setFont("Mono-Bold", 10)
    c.drawString(ax + 50, ay + 12, "32,2°")
    c.setFont("Mono", 9)
    c.setFillColor(white)
    c.drawCentredString(cx, y0 + s - 22, "Kreisbeschnitt (Profilbild)")
    c.setFillColor(GRUEN)
    c.drawCentredString(cx, y0 + 30, "Schutzzone r = 505 px")
    regeln = [
        ("Diagonale", "32,2° (Steigung 0,63) durch die Bildmitte; oben links Rot, unten rechts Basis; Trennlinie Weiß, Deckkraft 35&nbsp;%"),
        ("Piktogramme", "oben links Kettlebell mit Puls und Stock &amp; Klinge in Basis auf Rot; unten rechts Obus und Roboterarm in Cyan auf Basis; Kettlebell, Stock &amp; Klinge und Roboterarm punktsymmetrisch zur Bildmitte, der Obus seit v07 davon gelöst"),
        ("Obus", "Seitenansicht, Fahrtrichtung rechts, Türseite zum Betrachter (Rechtsverkehr). Ein Stromabnehmer (Stangen und Drähte decken sich): Fuß zwischen Mitte und hinterem Drittel, Stange nach links oben, Schleifschuh am Fahrdraht; Strich 14 px wie die Pulslinie. Gegenüber dem v05-Bus 75 px nach rechts, 30 px nach unten"),
        ("Code-Streifen", "ROBOTER, je Buchstabe ein Byte, parallel zur Diagonale: Hex weiß über der Linie (0x52), Binär in Terminal-Grün darunter (0b0101.0010), darunter der Buchstabe in Linienrot #EE4451, Bold"),
        ("Schrift", "nur JetBrains Mono, als Vektorpfade: Hex und Binär Regular, Buchstaben Bold (seit v05)"),
        ("Abstände", "Piktogramme oben mindestens 44 px, unten mindestens 22 px vom Code-Streifen entfernt; Obus mit Fahrdraht 47 px vom Streifen, 55 px vom Roboterarm, äußerster Punkt r = 442 px"),
        ("Schutzzone", "alle Piktogramme im Radius 505 px (Reserve zum Kreisbeschnitt 35 px)"),
        ("Kleinform", "gleicher Kreis, gleiche Piktogramme, Diagonale als Linie, ohne Code-Streifen"),
    ]
    y = regeltabelle(c, regeln, 400, H - 115, 92, W - RAND - 400 - 92, abstand=5)
    absatz(c, "Status-Cover 1080 × 1920: gleiche Diagonale durch die Bildmitte, gleiche Piktogramme und gleicher Code-Streifen, mittig im Hochformat.", x0, y0 - 8, s, KLEIN)
    fuss(c, DOK, seite)
    c.showPage()

    # 3 Farben: Palette
    seite += 1
    kopf(c, "Farben", "Werte: notizen/Design-Farben-Cover-Bus-Bot-Berg.md (Stand 08.12.2026) — * CMYK rechnerisch aus RGB, für Druck ungeprüft")
    farben = [
        ("Basis", "#0B131E", "untere Zone; Piktogramme auf Rot", "AMR-Dashboard-Basiston"),
        ("Rot (Fläche)", "#C1121F", "obere Zone, Flächen, alles auf Weiß; Geräte der Plakette", "Sport-Urlaub-PDF Cómpeta [messung: PyMuPDF]"),
        ("Linienrot", "#EE4451", "ROBOTER-Buchstaben; dünne rote Linien der Plakette; Text auf Dunkel", "aus #C1121F aufgehellt, Farbton 355° (v05)"),
        ("Cyan", "#00E5FF", "Piktogramme unten (Obus, Roboterarm); Signal der Diagnose", "AMR-Dashboard-Akzent"),
        ("Terminal-Grün", "#00FF00", "nur Binärwerte, in Logo und Plakette", "Entscheidung 28.07.2026, ersetzt #25D366"),
        ("Weiß", "#FFFFFF", "Hex-Werte, Trennlinie (Deckkraft 35 %)", "Titelfarbe im Sport-Urlaub-PDF"),
    ]
    spaltenbreite = (W - 2 * RAND) / 3
    for i, (name, hx, rolle, herkunft) in enumerate(farben):
        x = RAND + (i % 3) * spaltenbreite
        y = H - 130 - (i // 3) * 210
        c.setFillColor(HexColor(hx))
        c.setStrokeColor(LINIE)
        c.rect(x, y - 70, 70, 70, stroke=1 if hx == "#FFFFFF" else 0, fill=1)
        tx = x + 82
        c.setFillColor(TXT)
        c.setFont("Oswald-Bold", 13)
        c.drawString(tx, y - 12, name)
        c.setFont("Mono", 9.5)
        c.drawString(tx, y - 28, hx)
        c.drawString(tx, y - 41, f"RGB {rgb(hx)}")
        c.drawString(tx, y - 54, f"CMYK {cmyk(hx)} *")
        unten = absatz(c, rolle, tx, y - 62, spaltenbreite - 92)
        absatz(c, herkunft, tx, unten - 3, spaltenbreite - 92, KLEIN)
    fuss(c, DOK, seite, "Herkunfts-Etiketten aus der Farb-Doku")
    c.showPage()

    # 4 Farben: Rollen und Kontraste
    seite += 1
    kopf(c, "Farbrollen & Kontraste", "WCAG 2, eigene Rechnung — Rot und Grün haben je zwei Rollen (Entscheidung 07.12.2026)")
    bx, bw = RAND, 360
    panel(c, bx, 300, bw, 190, BASIS)
    c.setFillColor(white)
    c.setFont("Oswald-Bold", 13)
    c.drawString(bx + 14, 468, "Rot in zwei Rollen")
    c.setFillColor(ROT)
    c.rect(bx + 14, 395, 120, 54, stroke=0, fill=1)
    c.setFillColor(white)
    c.setFont("Mono", 9.5)
    c.drawString(bx + 20, 432, "Flächenrot")
    c.drawString(bx + 20, 418, "#C1121F")
    c.setFillColor(LINIENROT)
    c.setFont("Mono-Bold", 15)
    c.drawString(bx + 154, 428, "R O B O T E R")
    c.setFont("Mono", 9.5)
    c.drawString(bx + 154, 408, "Linienrot #EE4451")
    c.setStrokeColor(LINIENROT)
    c.setLineWidth(2)
    c.line(bx + 154, 400, bx + 330, 400)
    absatz(c, '<font color="#E6EEF5">Flächenrot für Flächen und alles auf Weiß (6,2:1); auf Basis nur 3,0:1. Linienrot für Text und dünne Linien auf Dunkel: 4,96:1 auf #0B131E, 4,56:1 auf #111C2B, 4,74:1 auf #0E1826. Nicht auf Weiß (3,76:1), nicht auf #1D2C40 (3,75:1).</font>',
           bx + 14, 388, bw - 28, ParagraphStyle("d", parent=TEXT, fontSize=9))
    panel(c, bx, 120, bw, 160, BASIS)
    c.setFillColor(white)
    c.setFont("Oswald-Bold", 13)
    c.drawString(bx + 14, 258, "Grün in zwei Rollen")
    c.setFillColor(GRUEN)
    c.setFont("Mono", 12)
    c.drawString(bx + 14, 232, "0b0101.0010")
    c.setFillColor(HexColor("#00FF66"))
    c.drawString(bx + 190, 232, "--green")
    c.setFont("Mono", 9)
    c.setFillColor(GRUEN)
    c.drawString(bx + 14, 218, "Code-Grün #00FF00")
    c.setFillColor(HexColor("#00FF66"))
    c.drawString(bx + 190, 218, "Dashboard #00FF66")
    absatz(c, '<font color="#E6EEF5">#00FF00 steht nur für Binärwerte in Logo und Plakette. #00FF66 bleibt --green im Dashboard (positiv, Praxis). Nicht vereinheitlichen.</font>',
           bx + 14, 204, bw - 28, ParagraphStyle("d2", parent=TEXT, fontSize=9))
    kx = 440
    panel(c, kx - 14, 120, W - RAND - kx + 14, 370)
    c.setFillColor(TXT)
    c.setFont("Oswald-Bold", 13)
    c.drawString(kx, 466, "Kontraste im Logo")
    chips = [
        (GRUEN, BASIS, "13,6:1", "Terminal-Grün auf Basis", "Binär"),
        (CYAN, BASIS, "12,1:1", "Cyan auf Basis", "Piktogramme unten"),
        (WEISS, ROT, "6,2:1", "Weiß auf Rot", "Hex"),
        (LINIENROT, BASIS, "4,96:1", "Linienrot auf Basis", "Buchstaben im Code (v05)"),
        (BASIS, ROT, "3,0:1", "Basis auf Rot", "Piktogramme oben (flächig)"),
        (ROT, BASIS, "3,0:1", "Rot auf Basis", "nur v04: Buchstaben, ersetzt"),
    ]
    for i, ch in enumerate(chips):
        kontrastchip(c, kx, 430 - i * 44, *ch)
    absatz(c, "Basis auf Rot bleibt bei 3,0:1: Die Piktogramme sind große Flächen, keine Schrift.", kx, 160, W - RAND - kx - 10, KLEIN)
    fuss(c, DOK, seite)
    c.showPage()

    # 5 Typografie
    seite += 1
    kopf(c, "Typografie", "Fontpaar gemäß AMR-Dashboard [projektstandard]")
    c.setFillColor(TXT)
    c.setFont("Mono", 30)
    c.drawString(RAND, 420, "JetBrains Mono")
    c.setFont("Mono", 14)
    c.drawString(RAND, 390, "0x52   0b0101.0010")
    c.setFont("Mono-Bold", 14)
    c.setFillColor(LINIENROT)
    c.drawString(RAND + 205, 390, "R")
    c.setFillColor(TXT)
    c.setFont("Mono", 12)
    c.drawString(RAND, 368, "Regular: ROBOTER 0123456789 abcdef")
    c.setFont("Mono-Bold", 12)
    c.drawString(RAND, 350, "Bold:    ROBOTER 0123456789 abcdef")
    absatz(c, "Im Logo die einzige Schrift: Hex und Binär Regular, die ROBOTER-Buchstaben seit v05 Bold. In der Plakette die ROBOTER-Tabelle (Buchstaben Bold), im Datenbus-Piktogramm die Steuergeräte SG1 bis SG4 (Bold). In Dokumenten für Fließtext und Beschriftungen.",
           RAND, 330, 340)
    x2 = 440
    c.setFont("Oswald-Bold", 30)
    c.drawString(x2, 420, "Oswald Bold")
    c.setFont("Oswald-Bold", 14)
    c.drawString(x2, 390, "ABCDEFGHIJKLMNOPQRSTUVWXYZ 0123456789")
    absatz(c, "Nicht im Logo (bis v02.3 die vier Wortzeilen). In der Plakette die Zahlen der Kali-Uhr, in Dokumenten die Überschriften.",
           x2, 370, W - RAND - x2)
    panel(c, RAND, 110, W - 2 * RAND, 90)
    c.setFillColor(TXT)
    c.setFont("Oswald-Bold", 12)
    c.drawString(RAND + 14, 180, "Bezug")
    absatz(c, "Beide Fonts frei über Google Fonts (SIL Open Font License). In den SVG-Mastern stehen alle Zeichen als Vektorpfade (fontTools): Logo und Plakette brauchen keine installierte Schrift. Schriftdateien für Notizen und Dokumente: latex/fonts/ (Oswald, JetBrains Mono).",
           RAND + 14, 172, W - 2 * RAND - 28)
    fuss(c, DOK, seite)
    c.showPage()

    # 6 Formate
    seite += 1
    kopf(c, "Formate & Anwendung", "Mindestgrößen: Render-Simulation (Präsentation S. 4) und Farb-Doku [messung: Render]")
    yb = 250
    bild(c, STATUS, RAND, yb, 118, 210)
    bild(c, QUADRAT, RAND + 135, yb, 210, 210)
    c.setFillColor(HexColor("#EEF2F5"))
    c.rect(RAND + 362, yb, 210, 210, stroke=0, fill=1)
    bild(c, RUND, RAND + 362 + 5, yb + 5, 200, 200)
    c.rect(RAND + 589, yb, 130, 130, stroke=0, fill=1)
    bild(c, KLEINFORM, RAND + 589 + 15, yb + 15, 100, 100)
    c.setFillColor(TXT)
    c.setFont("Mono", 9)
    for x, t in [(RAND, "Status 1080 × 1920"), (RAND + 135, "Quadrat 1080 × 1080"),
                 (RAND + 362, "Rund, transparent"), (RAND + 589, "Kleinform")]:
        c.drawString(x, yb - 14, t)
    regeln = [
        ("Profilbild", "immer das Quadrat verwenden, nie einen Ausschnitt aus dem Hochformat-Cover."),
        ("Lesbarkeit", "ab etwa 360 px auch der Code-Streifen; bei 160 px ist er nur noch Struktur; alle vier Piktogramme bis etwa 64 px unterscheidbar."),
        ("Obus", "Stromabnehmer und Fahrdraht bis 96 px klar, bei 64 px noch als Strich über dem Dach. Stange und Draht nie dünner als die Pulslinie: 14 px bei 1080 px."),
        ("Kleinform", "unter 160 px oder unter 15 mm (Notizkopf, Favicon): ohne Code-Streifen, sonst gleich. Exporte 256, 128, 64 px und PDF."),
        ("Schutzzone", "keine zusätzlichen Elemente; Formate nicht mischen."),
        ("Neu laden", "mit v07 (Obus fährt nach rechts) alle Profilbilder einmal neu hochladen."),
    ]
    regeltabelle(c, regeln, RAND, yb - 34, 90, W - 2 * RAND - 90, abstand=5)
    fuss(c, DOK, seite)
    c.showPage()

    # 7 Dateien
    seite += 1
    kopf(c, "Dateien", "Ein Master je Format — nie neu zuschneiden, nie umfärben, keine Dark-Mode-Variante; nur die Kleinform, sonst keine Varianten")
    dateien = [
        ("Profile", "GitHub, Google-Konto, Handy-Kontaktbild, WhatsApp-Profil = Quadrat 1080 × 1080, identische Kopien: export/logo-jan-{github,google,handy-kontakt,whatsapp-profil}.png"),
        ("Status", "WhatsApp-Status und Story: export/logo-jan-whatsapp-status.png (1080 × 1920)"),
        ("Rund", "ohne Kreisbeschnitt (Website, Signatur, Dokumente): export/logo-jan-rund-{1080,512,256}.png"),
        ("Kleinform", "unter 160 px oder 15 mm: export/logo-jan-rund-klein-{256,128,64}.png und export/logo-jan-rund-klein.pdf; im Notizkopf latex/logo-jan-rund-klein.pdf"),
        ("Master", "Druck und beliebige Größe: master/logo-jan-{quadrat,status,rund,rund-klein}.svg; PNGs daraus mit skripte/export.sh"),
        ("Plakette", "master/plakette-jan.svg, export/plakette-jan.png (1600 × 1000)"),
        ("Piktogramme", "einzeln, Logo: master/piktogramm-{obus,kettlebell,stock-klinge,roboterarm}.svg; Plakette: master/piktogramm-{diagnose,datenbus,mechanik}.svg; erzeugt mit skripte/obus_beruf.py (Obus im Logo, Plakette v07)"),
    ]
    regeltabelle(c, dateien, RAND, H - 125, 90, W - 2 * RAND - 90, abstand=12)
    fuss(c, DOK, seite)
    c.showPage()

    # 8 Bedeutung
    seite += 1
    kopf(c, "Bedeutungsebene", "Inhalt: Design-Farben-Cover-Bus-Bot-Berg.md — zwei Seiten einer Medaille")
    c.setFillColor(TXT)
    c.setFont("Oswald-Bold", 13)
    c.drawString(RAND, H - 128, "Vier Piktogramme, vier Welten")
    eintraege = [
        ("kettlebell", "Kraft & Ausdauer", "Sport", "Kettlebell und Pulslinie: Eisen und Laufen, OCR, Triathlon, Hyrox"),
        ("stock", "Stock & Klinge", "Kampfkunst", "Stock und Klinge gekreuzt: Filipino Martial Arts (Kali)"),
        ("obus", "Obus", "Beruf", "[Ort]er Obus; Beruf: Kfz-Mechatroniker (Meister)"),
        ("roboter", "Roboter", "Technik", "Knickarm mit Greifer: AMR-Projekt, Fahrzeugtechnik"),
    ]
    y = H - 145
    for key, titel, bereich, text in eintraege:
        img = PIKTO[key]
        h = 52
        w = h * img.width / img.height
        bild(c, img, RAND, y - h, w, h)
        c.setFillColor(ROT)
        c.setFont("Oswald-Bold", 12)
        c.drawString(RAND + 115, y - 14, titel)
        c.setFillColor(MUT)
        c.setFont("Mono", 9)
        c.drawString(RAND + 115, y - 27, bereich)
        absatz(c, text, RAND + 225, y - 4, 180)
        y -= 70
    tx = 470
    panel(c, tx, 205, W - RAND - tx, 230, BASIS)
    c.setFont("Oswald-Bold", 12)
    c.setFillColor(white)
    c.drawString(tx + 14, 412, "Code-Streifen: ROBOTER")
    c.setFont("Mono", 9)
    c.setFillColor(HexColor("#8FA3B8"))
    c.drawString(tx + 14, 392, "HEX (auf Rot)")
    c.drawString(tx + 120, 392, "BUCHSTABE")
    c.drawString(tx + 205, 392, "BINÄR")
    for i, (bu, hx, bi) in enumerate([("R", "0x52", "0b0101.0010"), ("O", "0x4F", "0b0100.1111"), ("B", "0x42", "0b0100.0010"),
                                      ("O", "0x4F", "0b0100.1111"), ("T", "0x54", "0b0101.0100"), ("E", "0x45", "0b0100.0101"),
                                      ("R", "0x52", "0b0101.0010")]):
        yy = 372 - i * 22
        c.setFont("Mono", 10.5)
        c.setFillColor(white)
        c.drawString(tx + 14, yy, hx)
        c.setFillColor(LINIENROT)
        c.setFont("Mono-Bold", 10.5)
        c.drawString(tx + 140, yy, bu)
        c.setFillColor(GRUEN)
        c.setFont("Mono", 10.5)
        c.drawString(tx + 205, yy, bi)
    absatz(c, "Je Buchstabe ein Byte (ASCII): Hex auf der roten Seite in Weiß, Binär auf der dunklen in Terminal-Grün, darunter der Buchstabe in Linienrot. Der Punkt in 0b0101.0010 trennt die zwei Halbbytes: 0101 = 5, 0010 = 2, also 0x52.",
           tx, 196, W - RAND - tx, KLEIN)
    absatz(c, "<b>Farb-Codierung im Logo:</b> Rot = Sportseite (oben links), Basis + Cyan = Technikseite (unten rechts), der Code auf der Grenze verbindet beide.",
           RAND, 100, 400)
    fuss(c, DOK, seite)
    c.showPage()

    # 9 Beruf in drei Bildern
    seite += 1
    kopf(c, "Beruf in drei Bildern", "Kfz-Mechatroniker (Meister): drei Ebenen, die am Fahrzeug zusammenwirken — die Beruf-Gruppe der Plakette")
    beruf = [
        ("diagnose", "Diagnose", "Die Fehlersuche beginnt am Laptop. Er hängt am Fahrzeug; die Ursache wird eingegrenzt, bevor ein Teil getauscht wird. Auf dem Bildschirm ein Rechtecksignal wie am Oszilloskop: drei Pulse in Cyan, gemessen statt geraten. Der Laptop ist Rot, weil er in der Plakette das Gerät der Gruppe ist."),
        ("datenbus", "Datenbus", "Die Steuergeräte SG1 bis SG4 sind über einen CAN-Bus vernetzt: zwei Datenleitungen, CAN-H und CAN-L. Jedes Steuergerät hängt mit zwei Stichleitungen an beiden; wo eine Stichleitung die andere Datenleitung kreuzt, bleibt eine Lücke (keine Verbindung). Abschlusswiderstände sind im Bild weggelassen."),
        ("mechanik", "Mechanik", "Motor und Getriebe: ein Zahnradpaar mit gleichem Modul im Eingriff, ein Zahn des kleinen Rads sitzt in einer Lücke des großen. Das kleine Rad treibt: z1 = 8, z2 = 12, Übersetzung i = z2/z1 = 12/8 = 1,5 (ins Langsame)."),
    ]
    bx = RAND
    bw = (W - 2 * RAND - 2 * 16) / 3
    for i, (key, titel, text) in enumerate(beruf):
        x = bx + i * (bw + 16)
        panel(c, x, 250, bw, 210, BASIS)
        img = rsvg(PIKTO_SVG[key], None, 300)
        h = 120
        w = min(bw - 40, h * img.width / img.height)
        h = w * img.height / img.width
        bild(c, img, x + (bw - w) / 2, 270 + (150 - h) / 2, w, h)
        c.setFillColor(white)
        c.setFont("Oswald-Bold", 13)
        c.drawString(x + 14, 440, titel)
        absatz(c, text, x, 238, bw, ParagraphStyle("b9", parent=TEXT, fontSize=9, leading=12.5))
    panel(c, RAND, 70, W - 2 * RAND, 46)
    c.setFillColor(TXT)
    c.setFont("Oswald-Bold", 12)
    c.drawString(RAND + 14, 98, "Kette")
    c.setFont("Mono-Bold", 11)
    c.drawString(RAND + 80, 98, "Laptop  →  Datenbus  →  Steuergeräte  →  Motor und Getriebe")
    c.setFont("Mono", 9)
    c.setFillColor(MUT)
    c.drawString(RAND + 80, 82, "Leitgedanke: vom Signal zum Zahnrad. Die Piktogramme liegen einzeln in master/piktogramm-{diagnose,datenbus,mechanik}.svg.")
    fuss(c, DOK, seite)
    c.showPage()

    # 10 Plakette
    seite += 1
    kopf(c, "Plakette", "master/plakette-jan.svg (1600 × 1000), export/plakette-jan.png — eigenständig, nach dem Muster der Pioneer-Plakette (1972)")
    pw = 470
    bild(c, PLAKETTE, RAND, H - 120 - pw * 1000 / 1600, pw)
    legende = [
        ("Einheit", "unten rechts ein Bit: zwei Kreise mit 0 und 1"),
        ("Karte", "Kali Clock System: Uhr (Zeiger auf 12 = vorn) und Schrittarbeit als Koordinatensystem"),
        ("Maßstab", "Figur vor einem Obus (Fahrtrichtung rechts wie im Logo, ein Stromabnehmer am Fahrdraht), grüßt mit erhobener Hand wie bei Pioneer; links neben ihr ein roter Laptop auf dem Werkstattwagen (von der Seite, ohne Signal), ein Kabel führt zum Obus"),
        ("Beruf", "rechts unter dem Obus als Dreieck: Diagnose (Laptop mit Rechtecksignal) oben, Datenbus (CAN, vier Steuergeräte, hier ohne Beschriftung) unten links, Mechanik (Zahnradpaar, z1 = 8 treibt z2 = 12) unten rechts"),
        ("Code", "in der Bahnschleife unten links: Roboterarm und ROBOTER-Tabelle (Hex weiß, Buchstabe Cyan, Binär grün)"),
        ("Bahn", "vom Logo unten links über Roboter, Kali und Sport zur Beruf-Gruppe und zur Figur am Obus"),
        ("Medaille", "unten links die Kleinform des Logos"),
    ]
    regeltabelle(c, legende, RAND + pw + 20, H - 120, 68, W - RAND - (RAND + pw + 20) - 68, abstand=6, stil=ParagraphStyle("t9", parent=TEXT, fontSize=9, leading=12.5))
    fuss(c, DOK, seite, "Legende und Farbregel: nächste Seite")
    c.showPage()

    # 11 Plakette: Gruppen und Farbregel
    seite += 1
    kopf(c, "Plakette: Gruppen & Farbregel", "Rot markiert je Gruppe das Gerät, alles andere ist Cyan oder Weiß (seit v05 in der Legende)")
    gruppen = [
        ("Kali", "Klinge", "Stock, Uhr, Schrittarbeit (vorderes Dreieck Cyan, hinteres Linienrot)"),
        ("Sport", "Kettlebell, Wand, Rad, Matte", "Pulslinie, Figuren, Wellen, Läufer"),
        ("Beruf", "Laptop (Diagnose)", "Rechtecksignal, Datenbus mit vier Steuergeräten, Zahnradpaar"),
        ("Maßstab", "Laptop auf dem Wagen", "Figur und Wagen Weiß, Obus und Kabel Cyan"),
        ("Roboter", "—", "Roboterarm, Tabelle (Binär grün)"),
    ]
    c.setFont("Mono", 9)
    c.setFillColor(MUT)
    c.drawString(RAND + 90, H - 125, "GERÄT (ROT)")
    c.drawString(RAND + 300, H - 125, "REST (CYAN ODER WEISS)")
    y = H - 140
    for g, rot, rest in gruppen:
        c.setFont("Oswald-Bold", 11.5)
        c.setFillColor(TXT)
        c.drawString(RAND, y - 11, g)
        c.setFillColor(ROT)
        c.rect(RAND + 76, y - 10, 8, 8, stroke=0, fill=1)
        absatz(c, rot, RAND + 90, y, 200)
        u = absatz(c, rest, RAND + 300, y, 230)
        y = min(u, y - 14) - 10
    regel = ("Gefüllte rote Flächen in #C1121F, dünne rote Linien (Rad, hinteres Dreieck) in Linienrot #EE4451. "
             "Die Logo-Regel „Rot = Sport, Cyan = Technik“ gilt in der Plakette nicht: Die ROBOTER-Buchstaben sind dort Cyan wie der Roboterarm.")
    panel(c, RAND, 100, 520, 92)
    absatz(c, "<b>Farbregel.</b> " + regel, RAND + 14, 182, 492)
    werk = PLAKETTE.crop((1030, 435, 1450, 705))
    fig = PLAKETTE.crop((1080, 250, 1240, 385))
    xr = RAND + 560
    c.setFont("Mono", 9)
    c.setFillColor(TXT)
    h1 = bild(c, werk, xr, H - 130 - 129, 200)
    c.drawString(xr, H - 130 - 143, "Beruf-Gruppe (v07: Signal, Datenbus kräftiger)")
    bild(c, fig, xr + 40, 140, 120)
    c.drawString(xr, 126, "Figur mit Laptop am Wagen (v07 gespiegelt)")
    fuss(c, DOK, seite)
    c.showPage()

    # 12 Don'ts und Versionen
    seite += 1
    kopf(c, "Don'ts & Versionen", "Regeln v07 (abgeleitet aus Aufbau S. 2) — Historie: Entscheidungslog der Farb-Doku")
    donts = [
        "Piktogramme nicht umfärben, tauschen, verschieben oder ergänzen",
        "Obus fährt nach rechts und zeigt die Türseite; nicht spiegeln. Nicht ohne Stromabnehmer zeigen; Stange und Fahrdraht nicht dünner als die Pulslinie",
        "Code-Streifen nicht durch Deko-Zeichen ersetzen; Wort, Reihenfolge und Schreibweise (0x52, 0b0101.0010) bleiben",
        "Diagonale nicht begradigen, Seiten nicht tauschen (Rot oben links, Basis unten rechts)",
        "Nicht verzerren; Quadrat nicht aus dem Hochformat-Cover beschneiden",
        "Keine Schlagschatten, Verläufe, Konturen; nur die Kleinform, sonst keine Varianten (auch keine Dark-Mode- oder helle Fassung)",
        "Linienrot nicht auf Weiß und nicht auf #1D2C40; Flächenrot nicht für Schrift auf Dunkel",
    ]
    c.setFont("Oswald-Bold", 13)
    c.setFillColor(TXT)
    c.drawString(RAND, H - 128, "Don'ts")
    y = H - 140
    for d in donts:
        c.setFillColor(ROT)
        c.setFont("Mono-Bold", 10)
        c.drawString(RAND, y - 10, "×")
        y = absatz(c, d, RAND + 14, y, 340) - 8
    vx = 430
    c.setFont("Oswald-Bold", 13)
    c.setFillColor(TXT)
    c.drawString(vx, H - 128, "Versionen")
    versionen = [
        ("v01", "2023: Konzept „Source Code/OCR“ (Illustrator)"),
        ("v02.3", "28.07.2026: vier Wortzeilen mit grünen LED-Quadraten, Diagonale 32°"),
        ("v03", "07.12.2026: Trennlinie 10°, Technik auf Rot, Sport auf Basis"),
        ("v04", "07.12.2026: Piktogramme statt Text, Diagonale 32,2°, Code nur ROBOTER, SVG als Master"),
        ("v05", "07.12.2026: Buchstaben Linienrot #EE4451 Bold; Kleinform; Plakette mit Werkstatt-Gruppe, neuer Figur und Farbregel"),
        ("v06", "07.12.2026: Obus statt Bus (ein Stromabnehmer am Fahrdraht, Fahrtrichtung links); Plakette mit Beruf-Gruppe (Diagnose, Datenbus, Mechanik), Roboter-Gruppe und Beruf-Gruppe getauscht, Figur mit rotem Laptop am Wagen, Medaille mit Kleinform"),
        ("v07", "08.12.2026: Obus fährt wieder nach rechts (Türseite), 75 px nach rechts und 30 px nach unten; Diagnose mit Rechtecksignal; Übersetzung als i = z2/z1; Datenbus der Plakette kräftiger; Kacheln aus Einzel-Piktogrammen"),
    ]
    y = regeltabelle(c, versionen, vx, H - 140, 50, W - RAND - vx - 50, abstand=5)
    c.setFont("Oswald-Bold", 13)
    c.setFillColor(TXT)
    c.drawString(vx, y - 16, "Verworfene Farben")
    y -= 30
    for hx, name in [("#A83028", "Ziegelrot"), ("#111820", "Slate"), ("#F0EDE7", "Off-White"),
                     ("#00FF66", "Lime (fürs Logo; im Dashboard weiter --green)"), ("#25D366", "WhatsApp-Grün"),
                     ("#101E2B", "Panel"), ("#FF8A3D", "Orange")]:
        c.setFillColor(HexColor(hx))
        c.setStrokeColor(LINIE)
        c.rect(vx, y - 9, 18, 10, stroke=1, fill=1)
        c.setFillColor(TXT)
        c.setFont("Mono", 9)
        c.drawString(vx + 26, y - 8, f"{hx}   {name}")
        y -= 15
    fuss(c, DOK, seite)
    c.showPage()
    c.save()


# =============================================================== Präsentation
def praesentation(pfad):
    c = canvas.Canvas(str(pfad), pagesize=(W, H), initialFontName="Mono", initialFontSize=9.5)
    c.setTitle("Logo Jan — Präsentation v07")
    c.setAuthor("Jan Unger")
    DOK = "Präsentation"
    seite = 1
    titelseite(c, "Logo-Präsentation", "ersetzt logo-jan-praesentation-v06.pdf (Obus mit Fahrtrichtung links)", DOK)
    c.showPage()

    # 2 Medaille
    seite += 1
    kopf(c, "Zwei Seiten einer Medaille", "cover-bus-bot-berg-final-status.png — 1080 × 1920 px (WhatsApp-Status, 9:16)")
    bild(c, STATUS, RAND, 60, 216, 384)
    tx = 300
    c.setFillColor(TXT)
    c.setFont("Oswald-Bold", 14)
    c.drawString(tx, H - 130, "Vier Piktogramme statt vier Zeilen")
    absatz(c, "Ein Bild, das in jeder Größe gleich gelesen wird: links oben die rote Sportseite, rechts unten die dunkle Technikseite. Auf der Grenze steht ROBOTER als Code.",
           tx, H - 140, W - RAND - tx)
    y = H - 200
    for key, titel, text in [("kettlebell", "Kraft & Ausdauer", "Kettlebell und Pulslinie: Eisen, Laufen, OCR, Triathlon, Hyrox"),
                             ("stock", "Stock & Klinge", "Filipino Martial Arts (Kali)"),
                             ("obus", "Obus", "[Ort]er Obus; Beruf: Kfz-Mechatroniker (Meister)"),
                             ("roboter", "Roboter", "AMR-Projekt, Fahrzeugtechnik")]:
        img = PIKTO[key]
        h = 44
        bild(c, img, tx, y - h, h * img.width / img.height, h)
        c.setFillColor(ROT)
        c.setFont("Oswald-Bold", 12)
        c.drawString(tx + 100, y - 14, titel)
        absatz(c, text, tx + 100, y - 20, W - RAND - tx - 100)
        y -= 62
    panel(c, tx, 60, W - RAND - tx, 40)
    absatz(c, "<b>Info-Zeile (WhatsApp):</b> „Schrauben. Coden. Stemmen. Laufen. Stock &amp; Klinge. Status: grün.“", tx + 12, 90, W - RAND - tx - 24)
    fuss(c, DOK, seite, "Inhalt: Design-Farben-Cover-Bus-Bot-Berg.md")
    c.showPage()

    # 3 Von v06 zu v07
    seite += 1
    kopf(c, "Von v06 zu v07", "v06 vom 07.12.2026 und v07 vom 08.12.2026 — beide als Kreisbeschnitt, darunter der Obus vergrößert")
    c.setFillColor(HexColor("#EEF2F5"))
    c.rect(RAND, 222, 470, 220, stroke=0, fill=1)
    bild(c, RUND_V06, RAND + 20, 232, 200)
    bild(c, RUND, RAND + 250, 232, 200)
    c.setFillColor(TXT)
    c.setFont("Oswald-Bold", 11)
    c.drawCentredString(RAND + 120, 200, "vorher (v06)")
    c.setFillColor(ROT)
    c.drawCentredString(RAND + 350, 200, "nachher (v07)")
    ausschnitt = (300, 640, 800, 990)
    for i, img in enumerate((RUND_V06, RUND)):
        teil = img.crop(ausschnitt)
        bild(c, teil, RAND + 5 + i * 240, 60, 220, 220 * teil.height / teil.width)
    liste = [
        "Der Obus fährt wieder nach rechts: Im Rechtsverkehr liegen die Fahrgasttüren rechts; v06 zeigte Türen auf der linken Seite",
        "Damit Stange und Fahrdraht über dem Heck Abstand zum Code-Streifen halten: 75 px nach rechts, 30 px nach unten, Größe gleich; 47 px zum Streifen, 55 px zum Roboterarm",
        "unverändert: rote Seite, Roboterarm, Diagonale, Code-Streifen (Bildvergleich: außerhalb des Obus kein Pixel verschieden)",
        "Plakette: Szene am Obus gespiegelt, Diagnose mit Rechtecksignal, Datenbus kräftiger; Übersetzung als i = z2/z1 = 12/8",
    ]
    lx = 540
    c.setFillColor(TXT)
    c.setFont("Oswald-Bold", 13)
    c.drawString(lx, H - 128, "Was geändert wurde")
    y = H - 140
    for t in liste:
        c.setFillColor(ROT)
        c.setFont("Mono-Bold", 10)
        c.drawString(lx, y - 10, "—")
        y = absatz(c, t, lx + 16, y, W - RAND - lx - 16) - 8
    bild(c, KLEINFORM, lx + 16, 60, 90)
    absatz(c, "Kleinform v07", lx + 120, 110, 120, KLEIN)
    fuss(c, DOK, seite)
    c.showPage()

    # 4 Einsatz
    seite += 1
    kopf(c, "Einsatz: WhatsApp & kleine Größen", "Profilbild (Kreisbeschnitt) und Kleinform — Darstellung simuliert, keine Original-UI")
    c.setFillColor(HexColor("#EEF2F5"))
    c.rect(RAND, 250, 560, 230, stroke=0, fill=1)
    x = RAND + 15
    for px, pt in [(360, 200), (160, 90), (96, 54), (48, 27)]:
        bild(c, klein_px(RUND, px), x, 280, pt, pt)
        c.setFillColor(TXT)
        c.setFont("Mono", 9)
        c.drawCentredString(x + pt / 2, 262, f"{px} px")
        x += pt + 30
    c.setFillColor(HexColor("#EEF2F5"))
    c.rect(RAND, 120, 560, 110, stroke=0, fill=1)
    x = RAND + 15
    for px, pt in [(160, 90), (96, 54), (64, 36), (48, 27)]:
        bild(c, klein_px(KLEINFORM, px), x, 140, pt, pt)
        c.setFillColor(TXT)
        c.setFont("Mono", 9)
        c.drawCentredString(x + pt / 2, 126, f"{px} px")
        x += pt + 40
    c.setFont("Oswald-Bold", 11)
    c.drawString(RAND + 400, 200, "Kleinform")
    absatz(c, "unter 160 px oder 15 mm", RAND + 400, 192, 150, KLEIN)
    sx = 640
    c.setFillColor(BASIS)
    c.rect(sx, 250, 160, 230, stroke=0, fill=1)
    bild(c, klein_px(RUND, 140), sx + 10, 320, 140, 140)
    absatz(c, "Dark Mode: Die dunkle Seite verschmilzt mit dem Hintergrund, Rot und Diagonale halten die Form.", sx, 240, 160, KLEIN)
    absatz(c, "Simulation (Lanczos-Verkleinerung): Bei 360 px ist der Code-Streifen lesbar, bei 160 px nur Struktur; die vier Piktogramme bleiben bis etwa 64 px unterscheidbar, bei 48 px tragen Farben und Diagonale. Die Kleinform zeigt dieselben Piktogramme ohne die Code-Textur.",
           RAND, 108, W - 2 * RAND)
    absatz(c, "<b>Empfehlung:</b> Profilbild Quadrat (kreissicher), Status/Story Hochformat-Cover 1080 × 1920; eigene kleine Einsätze (Notizkopf, Favicon) mit der Kleinform. Mit v07 die Profilbilder einmal neu hochladen.",
           RAND, 66, W - 2 * RAND)
    fuss(c, DOK, seite, "Größenangaben: eigene Render-Simulation, keine WhatsApp-Spezifikation")
    c.showPage()

    # 5 Plakette
    seite += 1
    kopf(c, "Plakette", "eigenständig neben dem Logo — erzählt die Geschichte hinter den vier Piktogrammen")
    pw = 500
    bild(c, PLAKETTE, RAND, H - 120 - pw * 1000 / 1600, pw)
    tx = RAND + pw + 24
    y = absatz(c, "Nach dem Muster der Pioneer-Plakette (1972): Maßeinheit, Maßstab und Karte. Mit der Legende im Styleguide lesbar; Kali-Uhr und Schrittarbeit erschließen sich erst mit ihr.",
               tx, H - 125, W - RAND - tx)
    punkte = [
        ("Einheit", "ein Bit (0 und 1) unten rechts"),
        ("Maßstab", "Figur vor dem Obus, grüßt mit erhobener Hand; daneben roter Laptop auf dem Werkstattwagen"),
        ("Karte", "Kali-Uhr und Schrittarbeit"),
        ("Gruppen", "Roboter, Kali, Sport, Beruf (Diagnose mit Rechtecksignal, Datenbus, Mechanik)"),
        ("Bahn", "vom Logo bis zur Figur am Obus"),
        ("Farbregel", "Rot markiert je Gruppe das Gerät, alles andere Cyan oder Weiß"),
    ]
    regeltabelle(c, punkte, tx, y - 14, 70, W - RAND - tx - 70, abstand=5)
    fuss(c, DOK, seite, "Details: Styleguide S. 9 bis 11")
    c.showPage()
    c.save()


if __name__ == "__main__":
    ziel = ROOT / "dokumente"
    styleguide(ziel / "logo-jan-styleguide-v07.pdf")
    praesentation(ziel / "logo-jan-praesentation-v07.pdf")
    print("dokumente/logo-jan-styleguide-v07.pdf, dokumente/logo-jan-praesentation-v07.pdf")
