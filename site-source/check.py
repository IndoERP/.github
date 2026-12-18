"""Check the generated bilingual site without a server or network access."""
import json
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from xml.etree import ElementTree

from erx import GARTNER, MICROSOFT

SITE = Path(__file__).resolve().parents[1] / "website"
HOME = "https://erfora.org"
REPO = "https://github.com/IndoERP/ERPForAll"
LANGUAGES = ("en", "id")


class Page(HTMLParser):
    def __init__(self, path, source):
        super().__init__()
        self.path = path
        self.fields = defaultdict(list)
        self.ids = set()
        self.links = []
        self.citations = set()
        self.errors = []
        self.region = self.capture = None
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("head", "header", "footer"):
            self.region = tag
        json_ld = tag == "script" and a.get("type") == "application/ld+json"
        if json_ld or tag == "h1" or (tag == "title" and self.region == "head"):
            self.capture = tag
            self.fields[tag].append("")
        if tag == "meta" and a.get("name") == "description":
            self.fields["description"].append(a.get("content") or "")
        if tag == "link" and a.get("rel") == "canonical":
            self.fields["canonical"].append(a.get("href"))
        if tag == "link" and a.get("rel") == "alternate" and "hreflang" in a:
            self.fields[a["hreflang"]].append(a.get("href"))
        if "id" in a:
            self.ids.add(a["id"])
        for attr in ("href", "src"):
            if attr not in a:
                continue
            url = a[attr] or ""
            if tag == "a" and attr == "href":
                if self.path in ("/en/erx/", "/id/erx/") and url in (GARTNER, MICROSOFT):
                    self.citations.add(url)
                    continue
                if url == "https://db-ip.com/":
                    continue
                if url == REPO and self.region in ("header", "footer") and "github" in (a.get("class") or "").split():
                    continue
            self.links.append((self.getpos()[0], url))

    def handle_data(self, data):
        if self.capture:
            self.fields[self.capture][-1] += data

    def handle_endtag(self, tag):
        if tag == self.capture:
            self.capture = None
        if tag == self.region:
            self.region = None

    def check(self, pages):
        for field in ("h1", "title", "description"):
            values = self.fields[field]
            if len(values) != 1 or not values[0].strip():
                self.errors.append(f"expected one non-empty {field}")
        expected = {"canonical": HOME + self.path}
        for lang in LANGUAGES:
            expected[lang] = HOME + "/" + lang + "/" + self.path.split("/", 2)[2]
        expected["x-default"] = HOME + "/" if self.path.count("/") == 2 else expected["en"]
        for field, url in expected.items():
            if self.fields[field] != [url]:
                self.errors.append(f"expected {field} link to {url}")
        if not self.fields["script"]:
            self.errors.append("missing JSON-LD")
        for raw in self.fields["script"]:
            try:
                data = json.loads(raw)
                if not isinstance(data, (dict, list)) or not data:
                    self.errors.append("expected JSON-LD object or array")
            except ValueError as exc:
                self.errors.append(f"invalid JSON-LD: {exc}")
        for line, url in self.links:
            try:
                target = urlsplit(urljoin(HOME + self.path, url))
            except ValueError as exc:
                self.errors.append(f"line {line}: invalid URL {url!r}: {exc}")
                continue
            path = unquote(target.path)
            if not url or target.scheme != "https" or target.netloc != "erfora.org":
                self.errors.append(f"line {line}: unexpected URL {url!r}")
                continue
            if path == "/":  # The language redirect can lead to either home page.
                if target.fragment and any(unquote(target.fragment) not in pages[f"/{lang}/"].ids
                                           for lang in LANGUAGES if f"/{lang}/" in pages):
                    self.errors.append(f"line {line}: missing home page anchor {url}")
                continue
            file = (SITE / path.lstrip("/")).resolve()
            if file.is_dir():
                file /= "index.html"
            if not file.is_relative_to(SITE) or not file.is_file():
                self.errors.append(f"line {line}: missing target {url}")
            elif target.fragment:
                page = pages.get("/" + file.relative_to(SITE).parent.as_posix() + "/")
                if page is None or unquote(target.fragment) not in page.ids:
                    self.errors.append(f"line {line}: missing anchor {url}")


def main():
    pages = {}
    errors = []
    for lang in LANGUAGES:
        for file in (SITE / lang).rglob("index.html"):
            path = "/" + file.parent.relative_to(SITE).as_posix() + "/"
            pages[path] = Page(path, file.read_text(encoding="utf-8"))
        if f"/{lang}/" not in pages:
            errors.append(f"missing {lang}/index.html")
        pilot = f"/{lang}/erx/"
        if pilot not in pages or pages[pilot].citations != {GARTNER, MICROSOFT}:
            errors.append(f"missing {pilot} page or source references")
        for index in (SITE / "llms.txt", SITE / lang / "llms.txt"):
            if f"({HOME}{pilot})" not in index.read_text(encoding="utf-8"):
                errors.append(f"{index.relative_to(SITE)}: missing {pilot}")
        for path in (f"/{lang}/", f"/{lang}/sales/", f"/{lang}/ai-assistant/"):
            if path not in pages or not any(url == pilot for _, url in pages[path].links):
                errors.append(f"{path}: missing link to {pilot}")
    for path, page in pages.items():
        page.check(pages)
        errors.extend(f"{path[1:]}index.html: {error}" for error in page.errors)
    sitemap = ElementTree.parse(SITE / "sitemap.xml")
    listed = {node.text for node in sitemap.findall("{*}url/{*}loc")}
    for missing in sorted({HOME + path for path in pages} - listed):
        errors.append(f"sitemap.xml: missing {missing}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked {len(pages)} pages, local links, language alternates, JSON-LD and sitemap.")


if __name__ == "__main__":
    main()
