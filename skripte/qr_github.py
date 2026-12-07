#!/usr/bin/env python3
"""QR-Code für Seite 1 der Notizen (BUILD-HINWEISE §15) als Vektor-PDF und SVG.

Inhalt in Großbuchstaben, damit der alphanumerische Modus greift: Version 2
(25 × 25 Module) bei Fehlerkorrektur M statt Version 3 (29 × 29) für die
kleingeschriebene Adresse. GitHub leitet die Großschreibung auf dasselbe Profil
(geprüft mit curl -sIL am 07.12.2026). Die Link-Annotation im PDF setzt der
Style (\\AmrBrandURL) weiter auf https://github.com/unger-robotics.

Ruhezone 4 Module im Bild. Ein Modul = 1 Einheit; die Größe (0,40 mm je Modul)
bestimmt der Style.

Aufruf (aus dem Projektordner, braucht segno und rsvg-convert):  skripte/.venv/bin/python skripte/qr_github.py
"""
from pathlib import Path
import subprocess
import segno

INHALT = "HTTPS://GITHUB.COM/UNGER-ROBOTICS"
ZIEL = Path(__file__).resolve().parent.parent / "latex"

qr = segno.make(INHALT, error="m", boost_error=False, micro=False)
assert qr.version == 2 and qr.mode == "alphanumeric" and qr.error == "M", \
    (qr.version, qr.mode, qr.error)
svg = ZIEL / "qr-github-unger-robotics.svg"
qr.save(svg, border=4, scale=1, dark="#000000", light="#FFFFFF")
# Das PDF von segno nimmt xdvipdfmx nicht an („Image inclusion failed“); das
# PDF von rsvg-convert (cairo) schon.
subprocess.run(["rsvg-convert", "-f", "pdf", "-o", str(svg.with_suffix(".pdf")),
                str(svg)], check=True)
print(f"Version {qr.version}, {qr.symbol_size(border=0)[0]} Module, "
      f"Fehlerkorrektur {qr.error}, Modus {qr.mode}")
