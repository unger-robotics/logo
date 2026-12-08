# Logo v08: Kleinform, Favicon, Titelflächen

Das große Logo bleibt auf Stand v07. Die Plakette bekommt nur eine neue Medaille.

## Dateien

| Ordner | Datei | Einsatz |
|---|---|---|
| formate/beamer | beamer-vorlage.tex | Titelfolie, Inhaltsfolie, Vorstellung mit Plakette (16:9) |
| formate/beamer | hintergrund-titel, hintergrund-inhalt | PNG 1920 x 1080 für PowerPoint oder Keynote |
| formate/github | readme-banner.png | oben in die Profil-README |
| formate/github | social-preview.png | je Repository: Settings, Social preview |
| formate/website | kopfbild, og-bild.png, Favicon-Dateien | Seitenkopf, Link-Vorschau, Browser-Tab |
| formate/deckblatt | deckblatt-a4.tex | Titel oben in der Datei eintragen |
| formate/schild-direktdruck-alu | zwei PDFs, liesmich.md | Schild 320 x 200 mm, Direktdruck auf Aluminium, 3 mm Beschnitt |
| formate/github-profil | README.md, bilder/ | Inhalt für das Repository unger-robotics/unger-robotics |
| formate/vorstellung | vorstellung.pdf, Sprechtext | Plakette in acht Klicks |

Profilbild: weiter das Quadrat `export/logo-jan-github.png`.

## Website, im head

```html
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:image" content="https://DEINE-DOMAIN/og-bild.png">
```

Schriften: Oswald und JetBrains Mono, SIL Open Font License (Text in fonts/).
