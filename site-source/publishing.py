"""Static, language-specific URLs with full content in the initial HTML."""
from hashlib import sha256
from html import escape
import json
from xml.etree import ElementTree as ET

import erx
from guides import guides
from operations import guides as operations
from platform_guides import guides as platform
from gallery import mode_switch, picture, screenshots
from observations import observations


HOME = "https://erfora.org/"
LANGUAGES = ("en", "id")


def alternates(slug):
    return {"en": HOME+"en/"+slug, "id": HOME+"id/"+slug,
            "x-default": HOME+"en/"+slug if slug else HOME}


def write_sitemap(site):
    ns = "http://www.sitemaps.org/schemas/sitemap/0.9"
    ET.register_namespace("", ns)
    ET.register_namespace("xhtml", "http://www.w3.org/1999/xhtml")
    root = ET.Element(f"{{{ns}}}urlset")
    for lang in LANGUAGES:
        for page in sorted((site/lang).rglob("index.html")):
            path = page.relative_to(site).as_posix().removesuffix("index.html")
            url = ET.SubElement(root, "url")
            ET.SubElement(url, "loc").text = HOME+path
            for other, href in alternates(path[3:]).items():
                ET.SubElement(url, "{http://www.w3.org/1999/xhtml}link",
                              rel="alternate", hreflang=other, href=href)
    ET.indent(root)
    ET.ElementTree(root).write(site/"sitemap.xml", encoding="utf-8", xml_declaration=True)


def metadata(lang, slug, title, desc, asset, alt):
    urls = alternates(slug)
    canonical = urls[lang]
    image = HOME+"assets/"+asset
    org = {"@type": "Organization", "@id": HOME+"#publisher", "name": "IndoERP",
           "url": HOME, "sameAs": "https://github.com/IndoERP"}
    website = {"@type": "WebSite", "@id": HOME+"#website", "url": HOME, "name": "ERPForAll",
               "inLanguage": list(LANGUAGES), "publisher": {"@id": org["@id"]}}
    app = {"@type": "SoftwareApplication", "@id": HOME+"#software", "name": "ERPForAll",
           "applicationCategory": "BusinessApplication", "operatingSystem": "Linux, macOS",
           "url": HOME, "sameAs": "https://github.com/IndoERP/ERPForAll", "publisher": {"@id": org["@id"]}}
    page = {"@type": "WebPage", "@id": canonical+"#page", "url": canonical,
            "name": title, "description": desc, "inLanguage": lang, "image": image,
            "isPartOf": {"@id": website["@id"]}, "about": {"@id": app["@id"]}}
    if slug:
        page["breadcrumb"] = {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "ERPForAll", "item": HOME+lang+"/"},
            {"@type": "ListItem", "position": 2, "name": title, "item": canonical}]}
    else:
        app.update(description=desc, screenshot=image)
    if slug == "erx/":
        page["mentions"] = {"@type": "DefinedTerm", "name": "Enterprise Resource Execution", "alternateName": "ERX"}
        page["citation"] = [erx.GARTNER, erx.MICROSOFT]
    graph = json.dumps({"@context": "https://schema.org", "@graph": [org, website, app, page]},
                       ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    variants = "\n  ".join(f'<link rel="alternate" hreflang="{k}" href="{v}">' for k, v in urls.items())
    title = escape(title + " | ERPForAll" if slug else title)
    desc = escape(desc)
    return f"""<title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="robots" content="index,follow,max-image-preview:large">
  <link rel="canonical" href="{canonical}">
  {variants}
  <link rel="describedby" type="text/plain" href="/{lang}/llms.txt">
  <meta property="og:site_name" content="ERPForAll">
  <meta property="og:title" content="{title}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="{"en_US" if lang == "en" else "id_ID"}">
  <meta property="og:locale:alternate" content="{"id_ID" if lang == "en" else "en_US"}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{image}">
  <meta property="og:image:alt" content="{escape(alt)}">
  <meta property="og:description" content="{desc}">
  <meta name="twitter:card" content="summary_large_image">
  <script type="application/ld+json">{graph}</script>"""


def publish(site, lang, title, desc, header, footer, body, apps, other, t):
    base = "/"+lang+"/"
    target = "id" if lang == "en" else "en"
    gallery = screenshots(t)
    takeaways = observations(t)
    copy = guides(lang) | operations(lang) | platform(lang)
    docs = t("Documentation", "Dokumentasi")
    catalog = t("Business applications", "Aplikasi bisnis")
    home_img = ("purchase.jpg", t("Purchase order linked to a receipt and vendor bill",
                                  "Pesanan pembelian yang terhubung ke penerimaan dan tagihan pemasok"))

    versions = {p.name: sha256(p.read_bytes()).hexdigest()[:12]
                for p in site.iterdir() if p.suffix in (".js", ".css")}

    def styles(name):
        return f'<link rel="stylesheet" href="/{name}?v={versions[name]}">'

    def script(name):
        return f'<script defer src="/{name}?v={versions[name]}"></script>'

    def save(slug, heading, summary, content, picture=home_img):
        rel = slug+"/" if slug else ""
        destination = site/lang/slug
        destination.mkdir(parents=True, exist_ok=True)

        def shared(html):
            if not slug:
                return html
            if slug == "erx":
                html = html.replace(f'href="{base}erx/"', f'aria-current="page" href="{base}erx/"')
            return html.replace(other, f"/{target}/{rel}?lang={target}").replace('href="#', f'href="{base}#')

        resources = [styles("site.css"), styles("guides.css" if slug else "assistant.css")]
        if slug == "erx":
            resources.append(styles("erx.css"))
        resources.append(script("navigation.js"))
        if not slug:
            resources.extend([script("site.js"), script("assistant.js")])
        if slug == "erx":
            resources.append(script("erx.js"))
        viewer = ""
        if "<picture>" in content:
            resources.append(script("screenshots.js"))
            viewer = f"""
  <dialog aria-labelledby="shot-title">
    <div>
      <h2 id="shot-title"></h2>
      {mode_switch(t)}
      <button type="button" class="close-shot" aria-label="{t("Close","Tutup")}">
        <svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M5 5l14 14M19 5 5 19"/></svg>
      </button>
    </div>
    <div class="zoom"></div>
  </dialog>"""
        extras = "\n  ".join(resources)
        html = f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  {metadata(lang, rel, heading, summary, *picture)}
  <meta name="theme-color" content="#ffffff">
  <link rel="icon" type="image/svg+xml" href="/assets/icon.svg">
  <link rel="preload" href="/assets/jakarta.woff2" as="font" type="font/woff2" crossorigin>
  {extras}
</head>
<body>
  <a class="skip" href="#main">{t("Skip to content","Langsung ke konten")}</a>
{shared(header)}
{content}
{shared(footer)}{viewer}
</body>
</html>
"""
        (destination/"index.html").write_text(html, encoding="utf-8")

    save("", title, desc, body)
    erx_title, erx_summary, erx_content = erx.feature(t, base, gallery["sales"])
    save("erx", erx_title, erx_summary, erx_content, gallery["sales"])
    erx_link = f'<a class="subtle" href="{base}erx/">{t("Explore the ERX sales pilot","Jelajahi uji coba ERX untuk penjualan")} →</a>'
    app_groups = [(name, [s for _, _, s in items]) for name, _, items in apps]
    tech = [(t("Installation and operations", "Instalasi dan operasional"),
             ["installation", "deployment", "backups", "access", "ai-configuration", "releases"]),
            (t("Development and community", "Pengembangan dan komunitas"),
             ["development", "agent-kit", "community", "contribute", "issues", "security"])]
    groups = app_groups+tech
    all_slugs = [s for _, slugs in groups for s in slugs]
    assert len(all_slugs) == len(set(all_slugs)) and set(all_slugs) == set(copy) == set(gallery)
    assert set(takeaways) == set(copy)

    index = ["# ERPForAll", "", "> " + desc, "",
             t("Early development. The public product tour uses demo data. Features depend on installed apps, company settings and permissions.",
               "Masih dalam pengembangan awal. Tur produk menggunakan data demo. Fitur mengikuti aplikasi yang dipasang, pengaturan perusahaan dan hak akses."),
             "", f"- [ERPForAll]({HOME}{lang}/)", f"- [{docs}]({HOME}{lang}/docs/)",
             f"- [{catalog}]({HOME}{lang}/applications/)",
             f"- [{erx_title}]({HOME}{lang}/erx/) — {erx_summary}"]
    for category, keys in groups:
        index += ["", "## "+category, ""]
        index += [f"- [{copy[key]['title']}]({HOME}{lang}/{key}/)" for key in keys]
    (site/lang/"llms.txt").write_text("\n".join(index)+"\n", encoding="utf-8")

    def head(h, summary, crumb="", path="docs"):
        trail = f'<span aria-hidden="true">/</span><a href="{base}{path}/">{escape(crumb)}</a>' if crumb else ""
        return f"""<main id="main" class="guide"><div class="guide-head"><div class="wrap">
          <div class="crumbs"><a href="{base}">ERPForAll</a>{trail}</div>
          <h1>{escape(h)}</h1><p>{escape(summary)}</p>
        </div></div>"""

    def entry(slug):
        info = copy[slug]
        return f'<a href="{base}{slug}/"><b>{escape(info["title"])}</b><p>{escape(info["summary"])}</p></a>'

    for slug, name, intro, rows in [
            ("docs", docs, t("Find a workflow, plan a deployment or learn how to extend ERPForAll.",
                             "Pelajari alur bisnis, rencanakan penerapan, atau kembangkan fitur baru untuk ERPForAll."), tech+app_groups),
            ("applications", catalog, t("Follow a transaction across teams and explore each app with ERPForAll demo screens.",
                                         "Ikuti alur transaksi lintas tim dan pelajari cara kerja tiap aplikasi melalui tampilan demo ERPForAll."), app_groups)]:
        sections = "".join(f'<section><h2>{escape(order)}</h2><div class="guide-list">{"".join(map(entry, keys))}</div></section>' for order, keys in rows)
        save(slug, name, intro, head(name, intro) + f'<div class="wrap guide-index">{erx_link}{sections}</div></main>')

    for group, slugs in groups:
        business = (group, slugs) in app_groups
        directory, label = ("applications", catalog) if business else ("docs", docs)
        for index, slug in enumerate(slugs):
            info = copy[slug]
            h, intro = info["title"], info["summary"]
            links, sections = [], []
            for i, (name, paragraphs) in enumerate(info["sections"], 1):
                links.append(f'<a href="#part-{i}">{escape(name)}</a>')
                contents = "".join(f"<p>{escape(p)}</p>" for p in paragraphs)
                sections.append(f'<section id="part-{i}"><h2>{escape(name)}</h2>{contents}</section>')
            file, alt = gallery[slug]
            if not (site/"assets"/file).is_file():
                raise FileNotFoundError(file)
            modes = mode_switch(t) if file.endswith("-light.png") else ""
            shot = f"""<figure class="guide-shot">{modes}
              <a href="/assets/{file}" aria-label="{t("Open full screenshot", "Buka tampilan penuh")} · {escape(alt)}">
              {picture(file, alt)}</a>
              <figcaption>{escape(alt)} · {t("Demo workspace", "Ruang kerja demo")}</figcaption>
            </figure>"""
            demo_id = {"ai-assistant": "assistant", "posting-book": "enterprise", "portal": "portal",
                       "installation": "evaluate"}.get(slug)
            demo = f'<a class="cta" href="{base}#{demo_id}">{t("See the example","Lihat contoh")} →</a>' if demo_id else ""
            reference = {
                "matching": ("vendor-bill-3way-match.png", t("View a matched vendor bill", "Lihat contoh pencocokan tagihan")),
                "consolidation": ("consolidated-pnl.png", t("View a consolidated income statement", "Lihat laporan laba rugi konsolidasi")),
                "contribute": ("landed-cost-valuation.png", t("View the landed cost example", "Lihat contoh biaya perolehan")),
            }.get(slug)
            example = (f'<a href="/assets/{reference[0]}">{reference[1]}</a>' if reference else "")
            pilot = erx_link if slug in ("sales", "ai-assistant", "approvals") else ""
            related = [slugs[(index+i) % len(slugs)] for i in (1, 2)]
            content = head(h, intro, label, directory) + f"""
            <div class="wrap guide-body">
              <aside>
                <div class="takeaway"><strong>{t("What to look for","Yang perlu diperhatikan")}</strong>
                  <p>{escape(takeaways[slug])}</p></div>
                <div class="guide-links"><strong>{escape(group)}</strong>{"".join(links)}{example}{demo}{pilot}</div>
              </aside>
              <article>{shot}{"".join(sections)}</article>
            </div>
            <section class="wrap related"><h2>{t("Related guides","Panduan terkait")}</h2>
              <div class="guide-list">{"".join(map(entry, related))}</div></section>
            </main>"""
            save(slug, h, intro, content, (file, alt))

    for key, filename, name in [
            ("mit", "LICENSE-MIT.txt", "MIT License"), ("apache", "LICENSE-APACHE.txt", "Apache License 2.0"),
            ("notices", "NOTICE.txt", t("Third-party notices","Pemberitahuan pihak ketiga")),
            ("fonts", "jakarta-LICENSE.txt", "Plus Jakarta Sans · SIL Open Font License")]:
        summary = t("Original text distributed with", "Teks asli yang disertakan bersama") + " ERPForAll · " + name
        source = escape((site/"assets"/filename).read_text())
        extra = ""
        if key == "notices":
            octicons = escape((site/"assets/octicons-LICENSE.txt").read_text())
            extra = f"<h2>Primer Octicons</h2><pre>{octicons}</pre>"
        save("licenses/"+key, name, summary, head(name, summary, docs)+
             f'<article class="wrap legal"><pre>{source}</pre>{extra}</article></main>')
