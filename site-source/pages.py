"""Render two plain HTML pages. Publish only the website directory."""
from html import escape
from pathlib import Path
from xml.etree import ElementTree

from assistant import assistant

site = Path(__file__).resolve().parents[1] / "website"
org = "https://github.com/IndoERP"
repo = org + "/ERPForAll"
main = repo + "/blob/main/"
docs = main + "docs/"
home = "https://erfora.org/"


def icon(name):
    paths = {
        "out": "M6 18 18 6M6 6h12v12",
        "go": "M3 12h17m-7-7 7 7-7 7",
        "expand": "M4 9V4h5m6 0h5v5M4 15v5h5m6 0h5v-5",
        "close": "M5 5l14 14M19 5 5 19",
        "plus": "M4 12h16M12 4v16",
        "menu": "M2 8h20M2 16h20",
        "search": "M20 20l-5-5m2-6a7 7 0 1 0 0 .1Z",
        "copy": "M7 7h13v14H7V7Zm-3 9V3h12",
        "check": "M4 12l5 5L20 6",
        "buyer": "M5 21h14V4H5ZM9 2h6v4H9ZM8 11h8m-8 4h5",
        "stock": "M2 21V8l10-5 10 5v13h-4V11H6v10H2Zm7-1h6m-6-4h6",
        "ledger": "M3 5h16v16H3zM6 2h15v16M8 5v16m3-11h5m-5 4h4",
        "book": "M2 5q5-3 10 0 5-3 10 0v15q-5-3-10 0-5-3-10 0zm10 0v15",
        "lang": "M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0ZM2 12h20M12 2q-8 10 0 20 8-10 0-20Z",
    }
    return f'<svg aria-hidden="true" class="i-{name}" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="{paths[name]}"/></svg>'


def link(url, label, cls="", symbol=""):
    return f'<a href="{url}" class="{cls}">{label}{icon(symbol) if symbol else ""}</a>'


def build(lang):
    en = lang == "en"
    def t(english, indonesian):
        return english if en else indonesian

    path = f"/{lang}/"
    other = t("/id/?lang=id", "/en/?lang=en")
    base = "https://indoerp.github.io/ERPForAll/" + t("en/", "id/next/user/operations-guide/")
    title = t("ERPForAll | Open-source ERP for your business",
              "ERPForAll | ERP open source untuk perusahaan")
    desc = t("Explore ERPForAll, a self-hosted open-source ERP with AI dashboards, inventory accounting, group consolidation and portals for customers and job applicants.",
             "Jelajahi ERPForAll, ERP open source dengan dasbor AI, akuntansi persediaan, konsolidasi grup, serta portal pelanggan dan rekrutmen di infrastruktur Anda.")
    labels = {
        "assistant": t("AI Assistant", "Asisten AI"),
        "tour": t("Product tour", "Tur produk"),
        "enterprise": "Enterprise",
        "portal": "Portal",
        "applications": t("Applications", "Aplikasi"),
        "platform": t("Platform", "Platform"),
        "evaluate": t("Get started", "Mulai"),
        "community": t("Community", "Komunitas"),
    }
    guide = t("Documentation", "Dokumentasi")
    nav = "".join(link("#"+name, labels[name]) for name in ("assistant","tour","enterprise","applications"))
    nav += link(base, guide, "", "out")
    brand = f'<a class="brand" href="{path}" aria-label="ERPForAll"><img src="/assets/logo.svg" width="1920" height="510" alt="ERPForAll"></a>'
    language = f'<a class="locale" href="{other}" lang="{t("id","en")}" hreflang="{t("id","en")}" title="{t("Bahasa Indonesia","English")}" aria-label="{t("Bahasa Indonesia","English")}">{icon("lang")} {t("ID","EN")}</a>'

    # Each step is also a link to its guide when JavaScript is unavailable.
    areas = [
        ("buyer", t("Purchasing","Pembelian"), t("compares quotations and confirms the order with a delivery date.", "membandingkan penawaran dan mengonfirmasi tanggal penerimaan."), main+"addons/README.md#procurement-and-inventory"),
        ("stock", t("Warehouse","Gudang"), t("records the quantity received and links the receipt to the order.", "mencatat jumlah barang yang tiba dan menautkan bukti penerimaan ke pesanan."), repo+"/tree/main/addons/purchase_stock"),
        ("ledger", t("Finance","Keuangan"), t("checks the bill against the order and receipts before posting it.", "mencocokkan tagihan dengan pesanan dan bukti penerimaan sebelum membukukannya."), repo+"/tree/main/addons/purchase_three_way_match"),
    ]
    markers = ''.join(f'<a href="{url}" class="marker {key}" data-zone="{key}">{icon(key)}{label}</a>' for key,label,_,url in areas)
    actors = t(["The buyer","The receiving team","The accountant"],
               ["Tim pembelian","Tim gudang","Tim keuangan"])
    steps = ''.join(f'<p data-step="{key}"><strong>{actor}</strong> {detail}</p>' for actor,(key,_,detail,_) in zip(actors,areas))
    screens = [
        (t("Purchasing", "Pembelian"),"purchase.jpg",1272,662,
         t("A purchase order with links to its receipt and vendor bill", "Pesanan pembelian dengan tautan ke penerimaan dan tagihan pemasok"),
         t("Start with a vendor order. Open its receipt and bill to see what arrived and what the supplier charged.", "Buka pesanan pembelian. Periksa penerimaan dan tagihan untuk melihat barang yang tiba serta biaya yang ditagihkan pemasok."),
         docs+"purchase-payment-status.md"),
        (t("Sales pipeline","Peluang penjualan"),"pipeline-dark.jpg",1512,930,
         t("Opportunities grouped by sales stage","Peluang menurut tahapan penjualan"),
         t("See which opportunities need follow-up and turn a qualified deal into a quotation.", "Lihat peluang yang perlu ditindaklanjuti dan buat surat penawaran dari peluang yang siap diproses."),
         main+"addons/README.md#sales-and-marketing"),
        (t("Accounting","Akuntansi"),"bill-dimensions.jpg",1272,662,
         t("One expense split across two cost centers in a posted vendor bill", "Satu biaya pada tagihan pemasok yang dibagi ke dua pusat biaya"),
         t("Follow one expense into the journal. This bill splits a single cost between two cost centers.", "Telusuri biaya hingga ke jurnal. Satu biaya dalam tagihan ini dibagi ke dua pusat biaya."),
         docs+"analytic-dimensions.md"),
        (t("Projects","Proyek"),"project-gantt.jpg",1272,662,
         t("Scheduled tasks on a project timeline","Jadwal tugas pada garis waktu proyek"),
         t("Review the quarter, zoom in on a busy week and open the task behind a planned date.", "Tinjau satu kuartal, pilih minggu tersibuk, lalu buka tugas di balik tanggal yang direncanakan."),
         main+"addons/README.md#people-and-projects"),
        (t("Workforce","Penjadwalan"),"shift-calendar.jpg",1272,662,
         t("Shift assignments by employee in a weekly calendar", "Jadwal sif mingguan per karyawan"),
         t("Check the shift calendar and open an assignment to review its hours and the person covering it.", "Periksa kalender sif dan buka detail penugasan untuk melihat jam kerja serta karyawan yang bertugas."),
         docs+"workforce.md"),
        (t("Helpdesk","Helpdesk"),"helpdesk.jpg",1280,665,
         t("Agent board with tickets grouped by support stage","Papan tiket berdasarkan tahap penanganan"),
         t("See which tickets need an agent, which await a customer reply and which have reached a resolution.", "Lihat tiket yang perlu ditangani, menunggu tanggapan pelanggan, atau sudah selesai."),
         docs+"helpdesk.md"),
        (t("AI and reporting","AI dan laporan"),"saved-insight.jpg",1272,662,
         t("Saved monthly sales report with bars for confirmed orders", "Laporan bulanan yang menampilkan jumlah pesanan terkonfirmasi"),
         t("Save a report from the assistant. Reopening it reads current records with the viewer’s access rights.", "Simpan laporan dari asisten. Saat dibuka kembali, laporan membaca data terkini sesuai hak akses pengguna."),
         docs+"workspace.md#work-with-the-assistant"),
    ]
    selectors = ''.join(f'<a href="#screen-{i}" data-screen="{i}">{s[0]}</a>' for i,s in enumerate(screens))
    panels = ""
    for i,(name,img,w,h,alt,caption,url) in enumerate(screens):
        panels += f"""
        <figure id="screen-{i}" class="screen">
          <a href="/assets/{img}" class="preview" aria-label="{t("Enlarge","Perbesar")} · {name}">
            <img alt="{alt}" src="/assets/{img}" width="{w}" height="{h}" loading="lazy">
            <span>{icon("expand")}</span>
          </a>
          <figcaption><strong>{name}</strong><span>{caption}</span>{link(url,t("Read guide","Baca panduan"),"subtle","out")}</figcaption>
        </figure>"""
    apps = applications(t)
    directory = ""
    for title_, intro, features in apps:
        rows = "".join(f'<li>{link(href,name,"","go" if href.startswith("#") else "out")}<p>{text}</p></li>' for name,text,href in features)
        directory += f"""
        <details class="group">
          <summary><span>{title_}</span><span>{intro}</span>{icon("plus")}</summary>
          <ul>{rows}</ul>
        </details>"""
    decisions = [
        (t("Who can see a record?", "Siapa yang bisa melihat data?"),
         t("Assign roles and restrict records by company. Test a buyer and an approver in separate accounts, then repeat the check in a second company.", "Tentukan peran dan batasi akses data berdasarkan perusahaan. Uji akun pembeli dan penyetuju secara terpisah, lalu ulangi untuk perusahaan kedua."),
         docs+"development.md#protecting-addon-records", t("Access rules", "Aturan akses")),
        (t("Where does the data live?", "Di mana data tersimpan?"),
         t("Run the Rust server and PostgreSQL on infrastructure you manage. Plan database and attachment backups together, then rehearse a restore on an isolated copy.", "Jalankan server Rust dan PostgreSQL di infrastruktur yang Anda kelola. Rencanakan pencadangan basis data dan lampiran bersama, lalu uji pemulihan di lingkungan terpisah."),
         docs+"deployment.md#backups-and-rollback", t("Backups and rollback","Pencadangan dan pemulihan")),
        (t("What can our developers change?", "Apa yang bisa tim pengembang ubah?"),
         t("Adjust forms in View Editor and printed layouts in Report Designer. Use addons for business rules and the JSON-2 API to connect other systems.", "Sesuaikan formulir di View Editor dan tata letak cetak di Report Designer. Gunakan addon untuk aturan bisnis dan API JSON-2 untuk menghubungkan sistem lain."),
         docs+"development.md#writing-an-addon", t("Build an addon","Buat addon")),
        (t("How does the assistant fit in?", "Bagaimana cara kerja asisten?"),
         t("Choose a provider and review what data may leave your environment before enabling AI. Explore reports in Canvas Studio and review proposed actions through the usual approval process.", "Pilih penyedia dan tinjau data apa saja yang boleh dikirim ke luar sebelum mengaktifkan AI. Telusuri laporan di Canvas Studio dan periksa usulan tindakan melalui proses persetujuan yang berlaku."),
         docs+"deployment.md#ai-assistant-and-implementation-projects", t("Assistant configuration","Pengaturan asisten")),
    ]
    questions = "".join(f'<article><h3>{q}</h3><p>{answer}</p>{link(url,label,"subtle","out")}</article>' for q,answer,url,label in decisions)
    command = "git clone --depth 1 --branch main https://github.com/IndoERP/ERPForAll.git\ncd ERPForAll\nscripts/install.sh --setup"
    footer = [
        (t("Product","Produk"), [("#"+k, labels[k]) for k in ("assistant","tour","enterprise","portal","applications","platform","evaluate")]),
        (t("Resources","Panduan"), [(base,guide),(repo+"/releases",t("Releases","Rilis")),(docs+"deployment.md",t("Deployment","Penerapan")),(docs+"development.md",t("Developer guide","Panduan pengembang")),(org+"/erpforall-agent-kit",t("Agent toolkit","Perangkat agen"))]),
        (labels["community"], [(repo,"GitHub"),(repo+"/discussions",t("Discussions","Diskusi")),(main+"CONTRIBUTING.md",t("Contribute","Berkontribusi")),(repo+"/issues",t("Issues","Laporan masalah")),(main+"SECURITY.md",t("Security policy","Kebijakan keamanan"))]),
    ]
    github_label = t("ERPForAll on GitHub", "ERPForAll di GitHub")
    github = f'<a class="github" href="{repo}" aria-label="{github_label}" title="{github_label}"><span aria-hidden="true"></span><b>GitHub</b></a>'
    footerlinks = "".join(f'<div><h3>{name}</h3>'+''.join(github if u == repo else link(u,label) for u,label in items)+'</div>' for name,items in footer)
    page = f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{home.rstrip('/')}{path}">
  <link rel="alternate" hreflang="en" href="{home}en/">
  <link rel="alternate" hreflang="id" href="{home}id/">
  <link rel="alternate" hreflang="x-default" href="{home}">
  <meta property="og:title" content="{title}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{home.rstrip('/')}{path}">
  <meta property="og:image" content="{home}assets/purchase.jpg">
  <meta property="og:image:alt" content="{screens[0][4]}">
  <meta property="og:description" content="{desc}">
  <meta name="theme-color" content="#ffffff">
  <link rel="icon" type="image/svg+xml" href="/assets/icon.svg">
  <link rel="preload" href="/assets/jakarta.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/site.css">
  <link rel="stylesheet" href="/assistant.css">
  <script defer src="/site.js"></script>
  <script defer src="/assistant.js"></script>
</head>
<body>
  <a class="skip" href="#main">{t("Skip to content","Langsung ke konten")}</a>
  <header>
    <div class="wrap bar">
      {brand}
      <nav id="navigation" aria-label="{t("Main","Utama")}">{nav}</nav>
      <div class="tools">{github}{language}{link("#evaluate",labels["evaluate"],"cta small")}
        <button hidden class="menu" aria-expanded="false" aria-controls="navigation" aria-label="Menu">{icon("menu")}{icon("close")}</button>
      </div>
    </div>
  </header>
  <main id="main">
    <section class="hero wrap">
      <div class="pitch">
        <h1>{t("One ERP system for your entire business.", "Satu sistem ERP untuk seluruh perusahaan.")}</h1>
        <p>{t("Run sales, procurement, supply chain, finance and HR on one open-source platform you host. Ask the AI assistant for a dashboard built from the data you can access.", "Kelola penjualan, pengadaan, rantai pasok, keuangan, dan SDM dalam satu ERP open source di infrastruktur Anda. Asisten AI menyusun dasbor sesuai hak akses setiap pengguna.")}</p>
        <div class="act">{link("#assistant",t("Try the AI demo","Coba demo AI"),"cta","go")}{link("#tour",labels["tour"],"subtle")}</div>
      </div>
      <div class="district">
        <div class="map">
          <img src="/assets/district.svg" width="780" height="500" alt="{t("A purchase order connects two offices and the warehouse","Pesanan pembelian menghubungkan dua kantor dengan gudang")}">
          <div class="locations" role="group" aria-label="{t("Follow a purchase","Telusuri pembelian")}">{markers}</div>
        </div>
        <div class="steps" aria-live="polite">{steps}</div>
      </div>
    </section>
    {assistant(lang).strip()}
    <section class="screens pad" id="tour">
      <div class="wrap">
        <div class="intro">
          <h2>{t("Inside the workspace","Ruang kerja ERPForAll")}</h2>
          <span>{t("Product screenshots with demo data","Tampilan produk dengan data demo")}</span>
        </div>
        <div class="showcase">
          <div class="selector" role="group" aria-label="{t("Choose a screen","Pilih tampilan")}">{selectors}</div>
          <div class="gallery">{panels}</div>
        </div>
      </div>
    </section>
    <section id="enterprise" class="enterprise wrap pad">
      <div class="feature-copy">
        <h2>{t("Inventory Posting Book","Posting Book untuk persediaan")}</h2>
        <p>{t("Set a costing method, effective dates and posting accounts for each company. Pool costs by product across the company or separately for each warehouse.", "Tentukan metode penilaian, tanggal berlaku, dan akun jurnal untuk setiap perusahaan. Hitung biaya per produk untuk seluruh perusahaan atau pisahkan per gudang.")}</p>
        <p>{t("The primary book posts to the general ledger. A parallel management book values the same stock movements under a different policy without posting a second journal entry.", "Buku utama mencatat transaksi di buku besar. Buku manajemen paralel menilai mutasi stok yang sama dengan kebijakan berbeda tanpa membuat jurnal ganda.")}</p>
        {link(docs+"rencana-jurnal-persediaan.md#menggunakan-inventory-accounting", t("Setup guide in Indonesian","Panduan Posting Book"),"subtle","out")}
      </div>
      <div class="cost-sheet" id="posting-book">
        <h3>{t("Compare inventory costs", "Bandingkan biaya persediaan")}</h3>
        <p>{t("Example in IDR. Receive 100 units at 10,000 each, then 100 at 14,000. Change the quantity sold to see how each method values the stock left.", "Gudang menerima 100 unit seharga Rp10.000 per unit, lalu 100 unit seharga Rp14.000 per unit. Ubah jumlah terjual untuk membandingkan nilai stok akhir dalam rupiah.")}</p>
        <div class="quantity">
          <label for="sold">{t("Units sold","Unit terjual")}</label>
          <span id="quantity">80</span>
        </div>
        <input type="range" id="sold" min="0" max="200" value="80" hidden>
        <table>
          <thead>
            <tr><th scope="col">{t("Method","Metode")}</th><th scope="col">{t("Cost of sales","HPP")}</th><th scope="col">{t("Closing stock","Stok akhir")}</th></tr>
          </thead>
          <tbody aria-live="polite" aria-atomic="true">
            <tr><th scope="row">FIFO</th><td>{t("800,000","800.000")}</td><td>{t("1,600,000","1.600.000")}</td></tr>
            <tr><th scope="row">{t("Moving average","Rata-rata bergerak")}</th><td>{t("960,000","960.000")}</td><td>{t("1,440,000","1.440.000")}</td></tr>
          </tbody>
        </table>
      </div>
    </section>
    <section id="portal" class="portal pad">
      <div class="wrap">
        <div class="feature-copy">
          <h2>{t("Customer and careers portals","Portal pelanggan dan rekrutmen")}</h2>
          <p>{t("Give customers and candidates a separate website connected to your ERP. Deploy the portal alongside Helpdesk, Recruitment or both.", "Pelanggan dan pelamar mengakses situs tersendiri. Hubungkan portal ke modul Helpdesk, Rekrutmen, atau keduanya.")}</p>
          <h3>{link(docs+"helpdesk.md#customer-communication",t("Customer support","Layanan pelanggan"),"subtle","out")}</h3>
          <p>{t("Customers search guides, open tickets and share attachments. Agents keep internal notes separate from public replies.", "Pelanggan bisa mencari panduan, membuka tiket, dan mengirim lampiran. Tim layanan dapat membuat catatan internal yang terpisah dari balasan pelanggan.")}</p>
          <h3>{link(docs+"workforce.md#recruitment-and-onboarding",t("Hiring and onboarding","Rekrutmen dan orientasi"),"subtle","out")}</h3>
          <p>{t("Candidates browse published vacancies and send a CV. Recruiters schedule interviews, record offers and assign onboarding tasks after hiring.", "Pelamar dapat melihat lowongan dan mengirim CV. Tim SDM menjadwalkan wawancara, mencatat penawaran kerja, lalu membagi tugas orientasi bagi karyawan baru.")}</p>
          {link(org+"/erpforall-portal",t("Explore ERPForAll Portal","Jelajahi ERPForAll Portal"),"subtle","out")}
        </div>
        <a href="/assets/customer-portal.jpg" class="preview" aria-label="{t("Enlarge customer portal demo","Perbesar demo portal pelanggan")}">
          <img src="/assets/customer-portal.jpg" width="1440" height="940" alt="{t("Customer portal demo with a search field and support guides","Demo portal pelanggan berisi kolom pencarian dan panduan layanan")}" loading="lazy"><span>{icon("expand")}</span>
        </a>
      </div>
    </section>
    <section class="apps wrap pad" id="applications">
      <div class="intro">
        <h2>{t("Applications by team","Aplikasi untuk setiap tim")}</h2>
        {link(main+"addons/README.md",t("Full addon catalog","Katalog lengkap addon"),"subtle","out")}
      </div>
      <p>{t("Install the apps a team needs. Connect them as the work crosses departments, from a quotation to a delivery or a timesheet to an invoice.", "Pasang aplikasi sesuai kebutuhan tim. Hubungkan antarbagian, mulai dari penawaran hingga pengiriman atau dari catatan waktu kerja hingga faktur.")}</p>
      <div class="filter" hidden>
        <label>{icon("search")}<input type="search" aria-label="{t("Search applications","Cari aplikasi")}" placeholder="{t("Find an app or task","Cari aplikasi atau tugas")}"></label>
        <button type="button" data-open="{t("Expand all","Buka semua")}" data-close="{t("Collapse all","Tutup semua")}">{t("Expand all","Buka semua")}</button>
      </div>
      <div class="groups">{directory}</div>
      <p id="empty" role="status" hidden>{t("No match. Try sales, stock or payroll.","Tidak ada hasil. Coba penjualan, stok, atau penggajian.")}</p>
    </section>
    <section class="platform pad" id="platform">
      <div class="wrap">
        <div class="overview">
          <h2>{t("Planning a pilot","Merencanakan uji coba")}</h2>
          <p>{t("Give IT, operations and finance the same test case. Start with a purchase, check each handoff and document what needs to change.", "Gunakan skenario yang sama untuk tim TI, operasional, dan keuangan. Mulai dari pembelian, periksa setiap perpindahan tanggung jawab, lalu catat penyesuaian yang diperlukan.")}</p>
          {link(docs+"deployment.md",t("Deployment guide","Panduan penerapan"),"subtle","out")}
        </div>
        <div class="decisions">{questions}</div>
      </div>
    </section>
    <section class="wrap pad start" id="evaluate">
      <div class="setup">
        <h2>{t("Try a demo company","Coba perusahaan demo")}</h2>
        <p>{t("ERPForAll is in early development. Select “Include sample data” during setup to evaluate workflows in an isolated workspace before considering a live rollout.", "ERPForAll masih dalam tahap awal pengembangan. Pilih “Include sample data” saat instalasi untuk menguji alur kerja di lingkungan terpisah sebelum mempertimbangkan penerapan.")}</p>
        <p>{t("For guided setup on Linux or macOS, use Git, Bash, Python 3.10+, curl and Docker Compose v2 with linux/amd64 support.", "Untuk instalasi terpandu di Linux atau macOS, gunakan Git, Bash, Python 3.10+, curl, dan Docker Compose v2 dengan dukungan linux/amd64.")}</p>
        <div class="code"><pre><code>{escape(command)}</code></pre><button hidden type="button" aria-label="{t("Copy commands","Salin perintah")}">{icon("copy")}{icon("check")}</button></div>
        <span class="notice" role="status" data-ok="{t("Commands copied","Perintah disalin")}" data-failed="{t("Select the commands and copy manually.","Pilih perintah dan salin secara manual.")}"></span>
        <div class="act">{link(docs+"install.md#guided-setup-and-database-manager",t("Installation guide","Panduan instalasi"),"cta","out")}{link(repo+"/releases",t("View releases","Lihat rilis"),"subtle","out")}</div>
      </div>
      <a href="/assets/guided-setup.png" class="preview" aria-label="{t("Enlarge guided setup","Perbesar panduan instalasi")}">
        <img src="/assets/guided-setup.png" width="1400" height="950" alt="{t("Guided setup showing a professional services workspace","Instalasi terpandu untuk perusahaan jasa profesional")}" loading="lazy"><span>{icon("expand")}</span>
      </a>
    </section>
  </main>
  <footer id="community">
    <div class="wrap">
      <div class="links">
        <div>
          <img src="/assets/logo-dark.svg" width="1920" height="510" alt="ERPForAll" loading="lazy">
          <p>{t("An independent open-source project by","Proyek open source independen oleh")} {link(org,"IndoERP")}.</p>
          <a href="{other}" lang="{t("id","en")}">{icon("lang")}{t("Bahasa Indonesia","English")}</a>
        </div>
        {footerlinks}
      </div>
      <div class="fine">
        <span>{t("ERPForAll contributors","Kontributor ERPForAll")}</span>
        {link("https://db-ip.com/",t("IP geolocation by DB-IP","Geolokasi IP oleh DB-IP"))}
        <span>{link(main+"LICENSE-MIT","MIT")} {t("or","atau")} {link(main+"LICENSE-APACHE","Apache 2.0")} &nbsp; / &nbsp; {link(main+"NOTICE",t("Third-party notices","Pemberitahuan pihak ketiga"))} &nbsp; / &nbsp; {link("/assets/jakarta-LICENSE.txt",t("Font license","Lisensi fon"))}</span>
      </div>
    </div>
  </footer>
  <dialog aria-labelledby="shot-title">
    <div><h2 id="shot-title"></h2><button type="button" aria-label="{t("Close","Tutup")}">{icon("close")}</button></div>
    <div class="zoom"></div>
  </dialog>
</body>
</html>
"""
    (site/lang).mkdir(exist_ok=True)
    (site/lang/"index.html").write_text(page,encoding="utf-8")


def applications(t):
    addon = main + "addons/"
    catalog = addon + "README.md#"
    return [
        (t("Sales and service","Penjualan dan layanan"),
         t("CRM, campaigns, support and surveys","CRM, kampanye, dukungan, dan survei"),[
            (t("CRM and sales","CRM dan penjualan"), t("Qualify leads and follow an order through delivery, invoicing and payment with the sales connectors.","Saring prospek dan pantau pesanan hingga pengiriman, faktur, dan pembayaran melalui addon penghubung penjualan."), catalog+"sales-and-marketing"),
            (t("Email marketing","Pemasaran email"), t("Collect opt-ins, schedule a mailing and compare campaign activity by day.","Catat persetujuan, jadwalkan pengiriman, dan bandingkan aktivitas kampanye per hari."),docs+"email-marketing.md"),
            (t("Helpdesk","Pusat bantuan"), t("Route tickets to a team, track deadlines and publish customer replies through the separate portal.","Teruskan tiket ke tim yang sesuai, pantau tenggat, dan kirim balasan lewat portal pelanggan terpisah."),docs+"helpdesk.md"),
            (t("Customer portal","Portal pelanggan"), t("Customers can track tickets, share files and rate the outcome on the portal.","Pelanggan dapat memantau tiket, mengirim berkas, dan menilai hasil layanan lewat portal."),org+"/erpforall-portal"),
            (t("Surveys","Survei"), t("Collect feedback through a public link or issue single-use invitations.","Kumpulkan masukan melalui tautan publik atau undangan sekali pakai."),addon+"survey/README.md"),
        ]),
        (t("Supply chain","Rantai pasok"),
         t("Procurement, stock, barcodes and manufacturing","Pengadaan, stok, kode batang, dan manufaktur"),[
            (t("Purchasing","Pembelian"),t("Reserve budget for approved requests, compare quotations and match bills against receipts.","Cadangkan anggaran untuk permintaan yang disetujui, bandingkan penawaran, dan cocokkan tagihan dengan penerimaan."),docs+"purchase-budget-reservations.md"),
            (t("Inventory and barcodes","Persediaan dan kode batang"),t("Scan incoming stock, transfer products between locations and trace movements on a stock card.","Pindai stok masuk, pindahkan produk antarlokasi, dan telusuri mutasi melalui kartu stok."),catalog+"procurement-and-inventory"),
            (t("Three-way matching","Pencocokan tiga dokumen"), t("Check billed quantities against the purchase order and goods receipts.","Cocokkan jumlah barang pada tagihan dengan pesanan pembelian dan bukti penerimaan."),repo+"/tree/main/addons/purchase_three_way_match"),
            (t("Manufacturing and quality","Manufaktur dan mutu"),t("Plan capacity, record component use and trace finished lots back to their inputs.","Rencanakan kapasitas, catat pemakaian komponen, dan telusuri lot barang jadi hingga bahan bakunya."),docs+"manufacturing.md"),
        ]),
        (t("Finance and retail","Keuangan dan ritel"),
         t("Accounting, reports, point of sale and restaurants","Akuntansi, laporan, kasir, dan restoran"),[
            (t("Accounting","Akuntansi"),t("Allocate expenses by cost center or project and inspect the journal entries behind each allocation.","Alokasikan biaya menurut pusat biaya atau proyek dan periksa jurnal setiap alokasi."),docs+"analytic-dimensions.md"),
            (t("Financial reports","Laporan keuangan"),t("Review aged receivables and the trial balance, then open the entries behind a figure.","Tinjau umur piutang dan neraca saldo, lalu buka entri di balik setiap angka."),docs+"workspace.md#check-a-financial-report"),
            (t("Inventory Posting Book","Posting Book untuk persediaan"),t("Preview the accounts for a stock movement and trace the posting back to the movement.","Tinjau akun jurnal untuk mutasi stok dan telusuri kembali mutasi yang menjadi sumber jurnal."), "#enterprise"),
            (t("Group consolidation","Konsolidasi grup"),t("Map local accounts to group reporting lines, translate balances and review intercompany eliminations.","Petakan akun tiap entitas ke laporan grup, konversikan mata uang saldo, dan tinjau eliminasi transaksi antarperusahaan."),docs+"user/accounting-consolidation.md"),
            (t("Shareholders and dividends","Pemegang saham dan dividen"),t("Record ownership changes by date and trace dividends through a holding company.","Catat perubahan kepemilikan sesuai tanggal berlaku dan telusuri dividen melalui perusahaan induk."),addon+"account_dividend/README.md"),
            (t("Point of sale","Kasir"),t("Apply promotions, issue a receipt and reconcile the cash drawer when the shift ends.","Terapkan promosi, cetak struk, dan cocokkan uang di laci kas pada akhir sif."),addon+"point_of_sale/README.md"),
            (t("Restaurants","Restoran"),t("Send table orders to the kitchen and split the bill at checkout.","Teruskan pesanan meja ke dapur dan pisahkan tagihan saat pembayaran."),catalog+"retail-and-customer-service"),
        ]),
        (t("People and projects","SDM dan proyek"),
         t("Recruitment, leave, payroll and billable time","Rekrutmen, cuti, penggajian, dan jam kerja"),[
            (t("Recruitment and onboarding","Rekrutmen dan orientasi"), t("Publish a vacancy on the careers portal, review applications and assign onboarding tasks.","Publikasikan lowongan di portal rekrutmen, tinjau lamaran, dan tetapkan penanggung jawab setiap tugas orientasi."),docs+"workforce.md"),
            (t("Expenses","Penggantian biaya"), t("Submit claims with receipts and follow the approval and reimbursement process.","Ajukan klaim dengan bukti transaksi dan pantau persetujuan serta penggantian biaya."),docs+"expenses.md"),
            (t("Attendance and leave","Kehadiran dan cuti"),t("Check overnight shifts and route leave requests for approval.","Periksa jadwal kerja lintas hari dan teruskan permintaan cuti untuk disetujui."),docs+"hr-attendance.md"),
            (t("Payroll","Penggajian"), t("Review payslips in batches. Separate addons provide Indonesian payroll rules and bank exports.","Periksa slip gaji secara berkelompok. Aturan penggajian Indonesia dan ekspor bank tersedia lewat addon terpisah."),docs+"payroll.md"),
            (t("Projects and timesheets","Proyek dan catatan waktu"), t("Review weekly time entries and bill approved service hours with Billable Timesheets.","Tinjau catatan waktu mingguan dan tagihkan jam layanan yang disetujui melalui Billable Timesheets."),docs+"timesheets.md"),
        ]),
        (t("Company operations","Operasional perusahaan"),
         t("Approvals, documents, signatures and AI","Persetujuan, dokumen, tanda tangan, dan AI"),[
            (t("Approvals","Persetujuan"), t("Set review steps and let approvers open the business record from their inbox.","Tetapkan tahap peninjauan agar penyetuju bisa membuka dokumen dari kotak masuk."),docs+"user/approvals-workflows-and-inbox.md"),
            (t("Documents and signing","Dokumen dan tanda tangan"), t("Link files to records, assign PDF fields to signers and retain the completed copy.","Tautkan berkas ke dokumen transaksi, tentukan kolom PDF untuk penanda tangan, dan simpan salinan lengkap."),docs+"documents-and-sign.md"),
            (t("Assistant and Canvas","Asisten dan Canvas"), t("Ask for a report, change the chart and inspect the underlying records your account can open.","Minta laporan, ubah grafik, dan periksa data sumber yang bisa dibuka oleh akun Anda."),docs+"workspace.md#work-with-the-assistant"),
            (t("Report Designer","Desain laporan"), t("Arrange printed documents and receipt layouts, preview them and publish by company.","Atur tata letak dokumen cetak dan struk, tinjau pratinjau, lalu terbitkan untuk masing-masing perusahaan."),addon+"report_designer/README.md"),
        ]),
    ]


def favicon():
    # Preserve the three paths of the official mark, omitting the wordmark on small tabs.
    ElementTree.register_namespace("", "http://www.w3.org/2000/svg")
    root = ElementTree.parse(site/"assets/logo.svg").getroot()
    for i, node in enumerate(list(root)):
        if i not in (0, 1, 8, 9):
            root.remove(node)
    root.attrib.update(viewBox="105 90 535 535",width="64",height="64")
    ElementTree.ElementTree(root).write(site/"assets/icon.svg",encoding="utf-8")


if __name__ == "__main__":
    favicon()
    for language in ("en","id"):
        build(language)
