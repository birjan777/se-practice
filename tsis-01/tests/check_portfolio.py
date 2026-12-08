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
verify("T-07 all six project cards are present", all(
    {"project-oop", "project-snake", "project-cyber", "project-campus", "project-database", "project-ads"} <= set(p.ids())
    for p in all_pages))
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

class SectionInventory(HTMLParser):
    """Collect card, tag and contact information under each section or project."""
    def __init__(self, page):
        super().__init__()
        self.stack = []
        self.items = []
        self.feed(page)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        owners = [identifier for _, identifier in self.stack if identifier]
        self.items.append((owners, tag, attrs))
        if tag not in {"meta", "link", "img", "br", "hr", "input", "source", "wbr"}:
            self.stack.append((tag, attrs.get("id")))

    def handle_endtag(self, tag):
        if self.stack and self.stack[-1][0] == tag:
            self.stack.pop()

    def handle_data(self, text):
        if self.stack and self.stack[-1][0] == "li":
            owners = [identifier for _, identifier in self.stack if identifier]
            self.items.append((owners, "label", {"text": text.strip()}))

    def under(self, identifier, tag):
        return [attrs for owners, name, attrs in self.items if identifier in owners and name == tag]

inventories = [SectionInventory(fetch(page.address).decode("utf-8")) for page in all_pages]
expected_counts = [("projects", "article", 6), ("skills", "li", 12),
                   ("personal", "article", 4), ("plans", "article", 2)]
verify("T-19 current sections contain the expected cards and skills", all(
    len(page.under(section, tag)) == count
    for page in inventories for section, tag, count in expected_counts))
stacks = {"oop": ["Java", "OOP"], "snake": ["Python", "Pygame"], "cyber": ["Cisco"],
          "database": ["Python", "PostgreSQL"], "ads": ["C++", "Algorithms"]}
verify("T-20 each project technology has its own tag", all(
    [a["text"] for a in page.under("project-" + project, "label")] == tags
    for page in inventories for project, tags in stacks.items()))
verify("T-21 GitHub appears first and Telegram second", all(
    [a["href"] for a in page.under("contact", "a")] ==
    ["https://github.com/birjan777", "https://t.me/birrzhann"] for page in inventories))
