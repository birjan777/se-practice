# Birzhan’s coursework portfolio

The root landing page is Kazakh. The three locale directories contain complete static pages. Project links use the same fragments in each language.

## Edit and preview

Edit the translations in `source/content.json` and the shared layout in `source/page.tmpl`. From this directory, run the following commands with Python 3.

```sh
python3 source/build.py
python3 -m http.server 8000 --bind 127.0.0.1
```

Open http://127.0.0.1:8000/. Shared styles, the original square photo supplied by Birzhan, local kit checker and language navigation script live in `assets/`. Each language page works without JavaScript. The script adds the current section fragment to language links.

## Deployment

Upload `index.html`, `kk/`, `ru/`, `en/` and `assets/` into the domain's document root. Python is needed only when editing the site locally.
