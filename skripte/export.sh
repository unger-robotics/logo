#!/bin/sh
# Alle Logo- und Plakette-PNGs (und die PDFs der Kleinform) aus den SVG-Mastern
# rendern. Aufruf aus dem Projektordner: sh skripte/export.sh
# Braucht rsvg-convert und ImageMagick (magick). Die Master-SVGs enthalten alle
# Zeichen als Vektorpfade, Schriften werden nicht gebraucht.
set -eu
cd "$(dirname "$0")/.."
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT

# Quadrat und Status: deckend (RGB), Upload-Kopien sind identische Dateien.
rsvg-convert -w 1080 -h 1080 master/logo-jan-quadrat.svg -o "$T/q.png"
magick "$T/q.png" -alpha off master/cover-bus-bot-berg-final-quadrat.png
rsvg-convert -w 1080 -h 1920 master/logo-jan-status.svg -o "$T/s.png"
magick "$T/s.png" -alpha off master/cover-bus-bot-berg-final-status.png
for z in github google handy-kontakt whatsapp-profil; do
  cp master/cover-bus-bot-berg-final-quadrat.png "export/logo-jan-$z.png"
done
cp master/cover-bus-bot-berg-final-status.png export/logo-jan-whatsapp-status.png

# Rund: transparent, 1080 gerendert, kleinere Größen per Lanczos daraus.
rsvg-convert -w 1080 -h 1080 master/logo-jan-rund.svg -o export/logo-jan-rund-1080.png
for g in 512 256; do
  magick export/logo-jan-rund-1080.png -filter Lanczos -resize ${g}x${g} "export/logo-jan-rund-$g.png"
done

# Kleinform (unter 160 px / 15 mm): PNG 256/128/64 direkt gerendert, PDF als
# Vektor; die PDF-Kopie in latex/ setzt der Notizkopf (\AmrTitelLogo).
for g in 256 128 64; do
  rsvg-convert -w $g -h $g master/logo-jan-rund-klein.svg -o "export/logo-jan-rund-klein-$g.png"
done
rsvg-convert -f pdf master/logo-jan-rund-klein.svg -o export/logo-jan-rund-klein.pdf
cp export/logo-jan-rund-klein.pdf latex/logo-jan-rund-klein.pdf

# Favicon (unter 48 px, Browser-Tab): nur Kettlebell und Obus, direkt gerendert.
for g in 48 32 16; do
  rsvg-convert -w $g -h $g master/logo-jan-favicon.svg -o "export/logo-jan-favicon-$g.png"
done

# Plakette
rsvg-convert -w 1600 -h 1000 master/plakette-jan.svg -o export/plakette-jan.png
echo "Exporte erneuert."
