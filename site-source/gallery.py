"""Product screenshots and the particular UI element to inspect in each one."""
from html import escape
from pathlib import Path
from struct import unpack


def screenshots(t):
    return {
        "sales": ("tour/sales-light.png", t("Opportunities by stage in CRM", "Peluang per tahap di CRM")),
        "email-marketing": ("tour/email-marketing-light.png", t("Partner newsletter and campaign tracking", "Buletin mitra dan pelacakan kampanye")),
        "helpdesk": ("tour/helpdesk-light.png", t("Replacement request awaiting assignment", "Permintaan penggantian barang yang belum ditugaskan")),
        "portal": ("customer-portal.jpg", t("Customer support portal", "Portal layanan pelanggan")),
        "surveys": ("tour/surveys-light.png", t("Survey setup and questions", "Pengaturan dan pertanyaan survei")),
        "purchasing": ("tour/purchasing-light.png", t("Two lines on a request for quotation", "Dua baris permintaan penawaran harga")),
        "inventory": ("tour/inventory-light.png", t("Receipt, delivery and return transfers", "Transfer penerimaan, pengiriman, dan retur")),
        "matching": ("tour/matching-light.png", t("Confirmed purchase order with a linked receipt", "Pesanan pembelian terkonfirmasi dengan satu penerimaan terkait")),
        "manufacturing": ("tour/manufacturing-light.png", t("Materials and outputs for a display rack", "Komponen dan hasil produksi rak pajang")),
        "accounting": ("tour/accounting-light.png", t("Journal entry for a customer invoice", "Jurnal untuk faktur pelanggan")),
        "financial-reports": ("tour/financial-reports-light.png", t("Income statement", "Laporan laba rugi")),
        "posting-book": ("tour/posting-book-light.png", t("Inventory Posting Book settings", "Pengaturan Posting Book persediaan")),
        "consolidation": ("tour/consolidation-light.png", t("Balance sheet of a single company before consolidation", "Neraca satu perusahaan sebelum konsolidasi")),
        "dividends": ("tour/dividends-light.png", t("Dividend resolution details", "Rincian keputusan dividen")),
        "pos": ("tour/pos-light.png", t("Daily sales and refunds at the Jakarta register", "Penjualan dan pengembalian dana harian di kasir Jakarta")),
        "restaurants": ("tour/restaurants-light.png", t("Tables and seating capacity in the dining room", "Meja dan kapasitas kursi di ruang makan")),
        "recruitment": ("tour/recruitment-light.png", t("Job positions in Recruitment", "Daftar posisi di Rekrutmen")),
        "expenses": ("tour/expenses-light.png", t("Six claims and who paid each bill", "Enam pengajuan biaya beserta pihak yang membayar")),
        "attendance": ("tour/attendance-light.png", t("Team shift calendar", "Kalender sif tim")),
        "payroll": ("tour/payroll-light.png", t("Payroll batch", "Kelompok penggajian")),
        "projects": ("tour/projects-light.png", t("Open tasks across two projects", "Tugas terbuka pada dua proyek")),
        "approvals": ("tour/approvals-light.png", t("Approval workflow rules", "Aturan alur persetujuan")),
        "documents": ("tour/documents-light.png", t("Documents workspace", "Ruang kerja Dokumen")),
        "ai-assistant": ("tour/assistant-chart-1280-light.png", t("Draft and confirmed orders in chat and Canvas", "Pesanan draf dan terkonfirmasi di chat dan Canvas")),
        "report-designer": ("tour/report-designer-light.png", t("Report Designer workspace", "Ruang kerja Desain Laporan")),
        "installation": ("guided-setup.png", t("Industry presets in guided setup", "Pilihan sektor dalam panduan instalasi")),
        "deployment": ("tour/deployment-light.png", t("Global finance settings", "Pengaturan keuangan global")),
        "access": ("tour/access-light.png", t("Purchase order approval settings", "Pengaturan persetujuan pesanan pembelian")),
        "backups": ("tour/backups-light.png", t("Trial balance after a period of activity", "Neraca saldo dan mutasi periode berjalan")),
        "development": ("tour/development-light.png", t("Installed views in View Editor", "Daftar tampilan di View Editor")),
        "ai-configuration": ("tour/ai-configuration-light.png", t("Assistant spending limits and example rates", "Batas anggaran asisten dan contoh tarif")),
        "releases": ("tour/releases-light.png", t("Check the app launcher after an update", "Periksa daftar aplikasi setelah pembaruan")),
        "agent-kit": ("tour/agent-kit-light.png", t("Product settings and variants", "Pengaturan dan varian produk")),
        "community": ("tour/community-light.png", t("Results for incoming goods checks", "Hasil pemeriksaan barang masuk")),
        "contribute": ("tour/contribute-light.png", t("Movement history for a product return", "Riwayat mutasi produk yang dikembalikan")),
        "issues": ("tour/issues-light.png", t("Sales and margin by customer", "Penjualan dan margin per pelanggan")),
        "security": ("tour/security-light.png", t("Traceability and delivery controls", "Pengaturan penelusuran dan pengiriman")),
    }


def mode_switch(t):
    return f"""<div class="shot-mode" role="group" aria-label="{t("Screenshot appearance", "Tema tangkapan layar")}" hidden>
      <button type="button" data-mode="light" aria-pressed="true">
        <svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5"/></svg>
        {t("Light", "Terang")}
      </button>
      <button type="button" data-mode="dark" aria-pressed="false">
        <svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M20.8 14.4A9 9 0 0 1 9.6 3.2a9 9 0 1 0 11.2 11.2Z"/></svg>
        {t("Dark", "Gelap")}
      </button>
    </div>"""


def previews(file, media="", dimensions=""):
    """Let the preload scanner choose a single preview by viewport and theme."""
    light = Path(file).with_suffix(".webp")
    source = ""
    if file.endswith("-light.png"):
        dark = file.removesuffix("-light.png") + "-dark.webp"
        mode = (media + " and " if media else "") + "(prefers-color-scheme: dark)"
        source = f'<source type="image/webp" media="{mode}" srcset="/assets/{dark}"{dimensions}>'
    match = f' media="{media}"' if media else ""
    return source + f'<source type="image/webp"{match} srcset="/assets/{light}"{dimensions}>'


def picture(file, alt, *, lazy=False):
    """Keep the original, full-size screenshots available for zoom and direct links."""
    sources = previews(file)
    if file == "tour/assistant-chart-1280-light.png":
        mobile = "tour/assistant-chart-390-light.png"
        size = ' width="390" height="850"'
        query = "(max-width: 32rem)"
        sources = (previews(mobile, query, size) +
                   f'<source media="{query}"{size} srcset="/assets/{mobile}" data-dark="/assets/tour/assistant-chart-390-dark.png">' +
                   sources)
    dark = f' data-dark="/assets/{file.removesuffix("-light.png")}-dark.png"' if file.endswith("-light.png") else ""
    if file == "customer-portal.jpg":
        width, height = 1440, 940
    else:
        with (Path(__file__).parents[1]/"website"/"assets"/file).open("rb") as stream:
            width, height = unpack(">II", stream.read(24)[16:24])
    priority = 'loading="lazy"' if lazy else 'fetchpriority="high"'
    return (f'<picture>{sources}<img src="/assets/{file}"{dark} width="{width}" height="{height}" '
            f'alt="{escape(alt)}" {priority} decoding="async"></picture>')
