"""Generate the three locale pages and the Kazakh landing page."""
from html import escape
import json
from pathlib import Path
from string import Template

SOURCE = Path(__file__).resolve().parent
SITE = SOURCE.parent
locales = json.loads((SOURCE / "content.json").read_text(encoding="utf-8"))
template = Template((SOURCE / "page.tmpl").read_text(encoding="utf-8"))
names = {"kk": "Қазақша", "ru": "Русский", "en": "English"}

expected_keys = set(locales["en"])
for code in names:
    differences = set(locales[code]) ^ expected_keys
    if differences:
        raise ValueError(f"{code}: inconsistent translation keys: {sorted(differences)}")

def render(locale, target, base):
    links = []
    alternates = []
    for code, name in names.items():
        path = f"{base}{code}/index.html"
        current = ' aria-current="page"' if code == locale else ""
        links.append(
            f'<a href="{path}" hreflang="{code}" lang="{code}" '
            f'aria-label="{name}"{current}>{code.upper()}</a>'
        )
        alternates.append(f'<link rel="alternate" hreflang="{code}" href="{path}">')
    content = {key: escape(value) for key, value in locales[locale].items()}
    page = template.substitute(content, lang=locale, base=base,
                               alternates="\n".join(alternates), switcher=" ".join(links))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(page, encoding="utf-8")

for locale in names:
    render(locale, SITE / locale / "index.html", "../")
render("kk", SITE / "index.html", "")
