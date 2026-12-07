# Baut aus jeder Markdown-Notiz in notizen/ ein PDF daneben (pandoc + xelatex).
# Filterreihenfolge, SVG-Regel und Metadaten-Logik entsprechen dem Makefile des
# Ursprungsprojekts von latex/ (projekts/rc-servo-roboterarm); dort liegen die
# Notizen unter docs/<ordner>/, hier unter notizen/. pandoc läuft im Root, Bild-
# und Titelbildpfade in Notizen sind daher Root-relativ (images/…), wie dort.
# Details: latex/BUILD-HINWEISE.md.
SRC := $(wildcard notizen/*.md)
PDF := $(SRC:.md=.pdf)
# Jede SVG in images/ und seinen Unterordnern bekommt ein PDF daneben
# (rsvg-convert, Regel unten). Die Musterregel images/%.pdf passt auch auf
# Unterordner, weil % den Schrägstrich mitnimmt.
SVG := $(wildcard images/*.svg images/*/*.svg)
SVGPDF := $(SVG:.svg=.pdf)

STYLE = latex/amr-notes-style.tex
FILTER = latex/callouts.lua
FILTER_TABLE = latex/tabellenkopf.lua
FILTER_LINKS = latex/linkfussnoten.lua
FILTER_CODE = latex/codeblock.lua
FILTER_TABUMBRUCH = latex/tabellenumbruch.lua
FILTER_MDCODE = latex/mdcode.lua
FILTER_LOESUNG = latex/loesungen.lua
FILTER_QUER = latex/querformat.lua
FILTER_FEIN = latex/feinsatz.lua
THEME = latex/amr-code.theme
FONTCONF = latex/fonts.conf
PREP = latex/prewiki.py
DATEFMT = latex/gdate.py
TAGS = latex/tags.py
SVGREFS = latex/svgrefs.py

# Inline-Mathematik darf auch als \(...\) stehen, nicht nur als $...$;
# tex_math_single_backslash schaltet diese Schreibweise im Reader frei (sonst
# landet \mathrm{...} als roher LaTeX-Text außerhalb des Mathe-Modus).
# Reihenfolge der Filter ist Absicht: codeblock vor mdcode (BUILD-HINWEISE §14),
# tabellenumbruch nach codeblock (§16), feinsatz als letzter (§19).
# Syntaxfarben aus dem Theme latex/amr-code.theme (§8).
# kisymbol.lua (§18) lädt callouts.lua mit, deshalb steht es nur in DEPS.
PANDOC_OPTS = -f markdown+tex_math_single_backslash \
	--pdf-engine=xelatex --toc --toc-depth=2 \
	-H $(STYLE) \
	--lua-filter=$(FILTER) \
	--lua-filter=$(FILTER_TABLE) \
	--lua-filter=$(FILTER_LINKS) \
	--lua-filter=$(FILTER_CODE) \
	--lua-filter=$(FILTER_TABUMBRUCH) \
	--lua-filter=$(FILTER_MDCODE) \
	--lua-filter=$(FILTER_LOESUNG) \
	--lua-filter=$(FILTER_QUER) \
	--lua-filter=$(FILTER_FEIN) \
	--syntax-highlighting=$(THEME) \
	-V lang=de-DE \
	-V papersize=a4 \
	-V geometry:margin=3cm \
	-V fontsize=11pt \
	-V colorlinks=true

# Titelbild-Pfad einer Notiz -- aber nur, wenn die Bilddatei wirklich existiert.
# Fehlt sie (oder der Schlüssel), ist das Ergebnis leer und wird NICHT als
# Prerequisite eingetragen: Make schlägt dann nicht hart fehl ("No rule to make
# target ..."), sondern das Rezept warnt und überspringt das Bild.
titleimg = $(shell p=$$(sed -n -E 's/^(titelbild|titleimage|title-image): *"?([^"]*)"?.*/\2/p' '$(1)' | head -1); [ -n "$$p" ] && [ -f "$$p" ] && printf '%s' "$$p")

# Alle per ![...](images/datei.svg) eingebundenen SVGs einer Notiz. make wandelt
# jede SVG mit rsvg-convert in images/datei.pdf um; der Filter querformat.lua
# setzt dieses PDF (Querformatseite oder im Text, BUILD-HINWEISE §10). svgpdfs
# liefert die PDF-Namen als Prerequisites: Grafik geaendert -> Grafik-PDF und
# Notiz-PDF werden neu gebaut, auch wenn die .md unveraendert blieb. (patsubst
# steht in einer Variable, weil Make ein % in den Prerequisites einer
# Musterregel durch den Stamm ersetzen wuerde.)
svgdeps = $(shell python3 $(SVGREFS) < '$(1)')
svgpdfs = $(patsubst %.svg,%.pdf,$(call svgdeps,$(1)))

all: $(SVGPDF) $(PDF)

# SVG -> PDF. Steht vor der Notiz-Regel %.pdf: %.md, weil GNU Make 3.81 bei
# mehreren passenden Musterregeln die erste nimmt. FONTCONFIG_FILE: rsvg-convert
# findet nur die Schriften aus latex/fonts/ (TeX Gyre Pagella, JetBrains Mono),
# ohne systemweite Installation und ohne Ersatz durch Helvetica (§10).
# PANGOCAIRO_BACKEND=fc: Pango nimmt unter macOS sonst CoreText und übergeht
# fontconfig (dann Menlo statt JetBrains Mono); unter Linux ohne Wirkung.
SVGFONTS = FONTCONFIG_FILE="$(CURDIR)/$(FONTCONF)" PANGOCAIRO_BACKEND=fc
images/%.pdf: images/%.svg $(FONTCONF)
	$(SVGFONTS) rsvg-convert -f pdf -o "$@" "$<"

.SECONDEXPANSION:

# Metadaten aus dem YAML-Frontmatter ziehen. Die Shell-Funktion meta akzeptiert
# den englischen ODER deutschen Schlüssel (title|titel, ...), strippt optionale
# Anführungszeichen und nimmt den ersten Treffer; fehlt ein Schlüssel -> leer.
# Datum: date|datum hat Vorrang, erstellt: ist Rückfallebene (Obsidian-Konvention).
# Bewusst zwei getrennte meta-Aufrufe statt 'date|datum|erstellt': sed liefert den
# ersten Treffer in DATEI-Reihenfolge, die Priorität hinge sonst davon ab, welcher
# Schlüssel im Frontmatter oben steht.
# Titelbild ist optional und wird geprüft: existiert die Datei, ist sie zugleich
# Prerequisite (Rebuild bei Bildänderung); ist der Schlüssel gesetzt, die Datei
# aber nicht vorhanden, wird gewarnt und übersprungen (\AmrTitleImage leer).
# Datei-Argumente ($<, $@) sind gequotet, damit Sonderzeichen nicht umbrechen.
DEPS = $(STYLE) $(FILTER) $(FILTER_TABLE) $(FILTER_LINKS) $(FILTER_CODE) $(FILTER_TABUMBRUCH) \
	$(FILTER_MDCODE) $(FILTER_LOESUNG) $(FILTER_QUER) $(FILTER_FEIN) latex/kisymbol.lua \
	$(THEME) $(PREP) $(DATEFMT) $(TAGS) $(SVGREFS) $(ASSETS)

# Logo-Kleinform und QR-Code aus dem Style (§15): als Prerequisites, damit eine
# neue Logo-Version (skripte/export.sh) die Notizen neu baut. Die leere Regel
# hält sie aus der Musterregel %.pdf: %.md heraus (sonst sucht Make latex/*.md).
ASSETS = latex/logo-jan-rund-klein.pdf latex/qr-github-unger-robotics.pdf
$(ASSETS): ;

# Notiz-Pfad aus dem Ziel ableiten ($$(basename $$@).md), nicht aus $$*
# (BUILD-HINWEISE §10). Nicht $$(@:.pdf=.md) schreiben: Den Doppelpunkt liest
# Make als Regeltrenner ("multiple target patterns").
%.pdf: %.md $(DEPS) $$(call titleimg,$$(basename $$@).md) $$(call svgpdfs,$$(basename $$@).md)
	meta() { sed -n -E 's/^('"$$1"'): *"?([^"]*)"?.*/\2/p' "$<" | head -1; }; \
	img="$$(meta 'titelbild|titleimage|title-image')"; \
	if [ -n "$$img" ] && [ ! -f "$$img" ]; then \
	  echo "WARN: Titelbild '$$img' nicht gefunden -- wird übersprungen" >&2; \
	  img=; \
	fi; \
	dat="$$(meta 'date|datum')"; \
	[ -n "$$dat" ] || dat="$$(meta 'erstellt')"; \
	tags="$$(python3 $(TAGS) < "$<")"; \
	python3 $(PREP) < "$<" | pandoc - -o "$@" $(PANDOC_OPTS) \
	  -M title="$$(meta 'title|titel')" \
	  -M subtitle="$$(meta 'subtitle|untertitel')" \
	  -M author="$$(meta 'author|autor')" \
	  -M date="$$(python3 $(DATEFMT) "$$dat")" \
	  -V header-includes="\def\AmrTitleImage{$$img}" \
	  -V header-includes="\def\AmrTags{$$tags}"

clean:
	rm -f $(PDF) $(SVGPDF)

# Farbdesign-Blatt (latex/AMR-Dashboard-Farbdesign.tex) bauen und die Kopie nach
# dokumente/ legen. latex/Makefile legt sie per Default nach ../ (Root); OUT auf
# der Kommandozeile überschreibt das, ohne latex/ zu ändern.
farbblatt:
	$(MAKE) -C latex OUT=../dokumente/AMR-Dashboard-Farbdesign.pdf

# Welche Notizen make findet, eine je Zeile: make liste
liste:
	@printf '%s\n' $(SRC)

.PHONY: all clean liste farbblatt
