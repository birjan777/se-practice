"""Exercise the published-file contract locally or against an explicitly supplied base URL."""
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from urllib.request import urlopen

SITE = Path(__file__).resolve().parents[1] / "site"
base = sys.argv[1].rstrip("/") + "/" if len(sys.argv) > 1 else SITE.as_uri() + "/"
locales = ("kk", "ru", "en")

class Document(HTMLParser):
    def __init__(self, address):
        super().__init__()
        self.address = address
        self.elements = []
        self.words = []
        self.feed(fetch(address).decode("utf-8"))

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))

    def handle_data(self, data):
        self.words.append(data)

    def tags(self, tag):
        return [attrs for name, attrs in self.elements if name == tag]

    def ids(self):
        return [attrs["id"] for _, attrs in self.elements if "id" in attrs]

def fetch(url):
    with urlopen(url, timeout=10) as response:
        return response.read()

def verify(label, result):
    print(("PASS" if result else "FAIL"), label)
    if not result:
        raise AssertionError(label)

pages = {lang: Document(urljoin(base, lang + "/index.html")) for lang in locales}
all_pages = list(pages.values())
verify("T-01 three UTF-8 documents declare their own language", all(
    p.tags("html")[0]["lang"] == lang and any(m.get("charset", "").lower()=="utf-8" for m in p.tags("meta"))
    for lang,p in pages.items()))
verify("T-02 one H1 and one main per document",all(len(p.tags("h1")) == len(p.tags("main")) == 1 for p in all_pages))
verify("T-03 all IDs unique", all(max(Counter(p.ids()).values())==1 for p in all_pages))
verify("T-04 section IDs match across locales", len({frozenset(p.ids()) for p in all_pages})==1)
verify("T-05 all navigation fragments resolve",all(a["href"][1:] in p.ids() for p in all_pages for a in p.tags("a") if a.get("href","").startswith("#")))
verify("T-06 all six translation directions resolve",all(
    {a.get("hreflang") for a in p.tags("a") if a.get("hreflang")}==set(locales)
    and all(urlsplit(urljoin(p.address,a["href"])).path.endswith("/"+a["hreflang"]+"/index.html")
            for a in p.tags("a") if a.get("hreflang")) for p in all_pages))
verify("T-07 both case notes present",all({"equipment-desk","smart-campus"}<=set(p.ids()) for p in all_pages))
verify("T-08 public contact and no third-party embeds",all(
 any(a.get("href")=="https://github.com/birjan777" for a in p.tags("a")) and not p.tags("iframe") for p in all_pages))
verify("T-09 source and stylesheet assets resolve",all(
 fetch(urljoin(p.address,a[key])) for p in all_pages for tag,key in (("link","href"),("script","src"),("img","src"))
 for a in p.tags(tag) if key in a and a.get("rel")!="alternate"))
verify("T-10 images have alternative text attributes",all("alt" in a for p in all_pages for a in p.tags("img")))
verify("T-11 mobile viewport declared",all(any(m.get("name")=="viewport" and "width=device-width" in m.get("content","") for m in p.tags("meta")) for p in all_pages))
verify("T-12 local page and CSS fit 100 KB budget",all(len(fetch(p.address))+sum(len(fetch(urljoin(p.address,l["href"]))) for l in p.tags("link") if l.get("rel")=="stylesheet")<100000 for p in all_pages))
verify("T-13 distinct metadata descriptions",len({next(m["content"] for m in p.tags("meta") if m.get("name")=="description") for p in all_pages})==3)
verify("T-14 personal interests localized",all(any(term in " ".join(p.words).lower() for term in terms) for p,terms in [(pages["kk"],["домбыра"]),(pages["ru"],["домбр","домбыра"]),(pages["en"],["dombyra","dombra"])]))
verify("T-15 no personal-data inputs",all(a.get("type","").lower() not in ("email","tel","password","file") for p in all_pages for a in p.tags("input")))
verify("T-16 learning notes name Python",all("Python" in " ".join(p.words) for p in all_pages))
