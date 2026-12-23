"""Check the generated bilingual site without a server or network access."""
import json
from collections import defaultdict
from hashlib import sha256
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
        self.source = source
        self.fields = defaultdict(list)
        self.ids = set()
        self.links = []
        self.install_tabs = {}
        self.screens = 0
        self.themed_images = 0
        self.modes = []
        self.pairs = []
        self.previews = []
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
        prompt = tag == "span" and a.get("id") == "prompt-steps"
        if json_ld or prompt or tag == "h1" or (tag == "title" and self.region == "head"):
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
        if tag == "button" and a.get("role") == "tab" and a.get("id") in ("terminal-tab", "agent-tab"):
            self.install_tabs[a["id"]] = a.get("aria-controls")
        if tag == "figure" and a.get("class") == "screen":
            self.screens += 1
        if tag == "img" and not all(a.get(k, "").isdigit() and int(a[k]) > 0 for k in ("width", "height")):
            self.errors.append(f"missing dimensions for {a.get('src')}")
        if tag == "source" and a.get("type") == "image/webp":
            self.previews.append((a.get("srcset"), a.get("media", "")))
        if tag == "img" or (tag == "source" and "data-dark" in a):
            image = a.get("src") or a.get("srcset", "")
            if image.endswith((".jpg", ".png")):
                media = a.get("media", "")
                expected = [(str(Path(image).with_suffix(".webp")), media)]
                if "data-dark" in a:
                    dark = (media + " and " if media else "") + "(prefers-color-scheme: dark)"
                    expected.insert(0, (str(Path(a["data-dark"]).with_suffix(".webp")), dark))
                if self.previews != expected:
                    self.errors.append(f"incorrect preview sources for {image}")
                self.previews.clear()
        if tag == "img" and a.get("src", "").startswith("/assets/tour/"):
            if not a.get("data-dark"):
                self.errors.append("missing dark screenshot")
            self.themed_images += 1
        if tag == "button" and "data-mode" in a:
            self.modes.append(a["data-mode"])
        if tag in ("source", "img") and "data-dark" in a:
            self.pairs.append((a.get("srcset" if tag == "source" else "src", ""), a["data-dark"]))
        for attr in ("href", "src", "srcset", "data-dark"):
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
        if self.path in ("/en/", "/id/"):
            label = "Install Now" if self.path == "/en/" else "Instal Sekarang"
            if f'<a href="#install" class="cta">{label}' not in self.source:
                self.errors.append("missing installation call to action")
            tabs = {"terminal-tab": "install-terminal", "agent-tab": "install-agent"}
            if self.install_tabs != tabs or not set(tabs.values()) <= self.ids:
                self.errors.append("missing installation tab or panel")
            prompt_label = "Copy this prompt to your agent" if self.path == "/en/" else "Salin prompt ini untuk agen AI"
            if prompt_label not in self.source:
                self.errors.append("missing localized agent prompt label")
            steps = "".join(self.fields["span"])
            for text in (REPO + ".git", "https://github.com/IndoERP/erpforall-agent-kit.git",
                         "../erpforall-agent-kit/install.sh --agent AGENT --scope project --project-dir .",
                         "python3 -I -B ../erpforall-agent-kit/tools/addon-graph.py addon contacts",
                         "scripts/install.sh --setup", "/erp/health/ready"):
                if text not in steps:
                    self.errors.append(f"missing installation instruction {text}")
            if 'src="/assets/district.svg" fetchpriority="high"' not in self.source:
                self.errors.append("missing hero image priority")
            if not self.screens or self.screens != self.themed_images:
                self.errors.append("each tour screen needs two captures")
        elif self.path not in ("/en/portal/", "/id/portal/", "/en/installation/", "/id/installation/"):
            if 'class="guide-shot"' in self.source and not self.pairs:
                self.errors.append("missing workspace theme variants")
        if self.pairs:
            if self.modes != ["light", "dark"] * 2 or 'src="/screenshots.js?v=' not in self.source:
                self.errors.append("missing inline or enlarged theme controls")
            for light, dark in self.pairs:
                if not light.endswith("-light.png") or light.removesuffix("-light.png") + "-dark.png" != dark:
                    self.errors.append(f"invalid capture pair {light} and {dark}")
                    continue
                paths = [SITE / name.lstrip("/") for name in (light, dark)]
                if all(p.is_file() and p.resolve().is_relative_to(SITE) for p in paths):
                    a, b = [p.read_bytes() for p in paths]
                    if a == b or a[:8] != b"\x89PNG\r\n\x1a\n" or a[:24] != b[:24]:
                        self.errors.append(f"expected distinct PNGs of equal size for {light}")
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
            elif file.suffix in (".css", ".js"):
                if target.query != "v=" + sha256(file.read_bytes()).hexdigest()[:12]:
                    self.errors.append(f"line {line}: stale asset version {url}")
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
    print(f"Checked {len(pages)} pages, screenshot pairs, local links, language alternates, JSON-LD and sitemap.")


if __name__ == "__main__":
    main()
