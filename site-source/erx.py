"""The public ERX pilot. All scenarios use fictional records and run in the browser."""
from html import escape

GARTNER = "https://www.gartner.com/en/articles/hype-cycle-for-erp"
MICROSOFT = "https://learn.microsoft.com/en-us/dynamics365/business-central/sales-order-agent-process"


def overview(t, path):
    return f"""<section class="erx-story" id="erx" aria-labelledby="erx-title">
      <div class="wrap">
        <div class="feature-copy">
          <p class="erx-label">Enterprise Resource Execution (ERX)</p>
          <h2 id="erx-title">{t("Which quotes need a follow-up?", "Penawaran mana yang perlu ditindaklanjuti?")}</h2>
          <p>{t("My work brings assigned activities across apps into one view. In the ERX sales pilot, sellers can also check which expiring quotes still need a reminder. Try the simulation to see what changes when a customer accepts a quote.",
                "Pekerjaan saya merangkum aktivitas Anda dari berbagai aplikasi. Dalam uji coba ERX, tim penjualan juga bisa meninjau penawaran yang masih perlu ditindaklanjuti. Coba simulasi untuk melihat apa yang berubah saat pelanggan menerima penawaran.")}</p>
          <a href="{path}erx/" class="subtle">{t("Try the ERX simulation", "Coba simulasi ERX")} <span aria-hidden="true">→</span></a>
        </div>
        <div class="erx-week">
          <h3>{t("12 quotes expire this week", "12 penawaran berakhir pekan ini")}</h3>
          <p>{t("Contoh Niaga sales simulation", "Simulasi penjualan Contoh Niaga")}</p>
          <div class="erx-units" aria-hidden="true"><span></span><span></span><span></span></div>
          <dl>
            <div><dt>{t("Need a follow-up", "Belum ditangani")}</dt><dd>5</dd></div>
            <div><dt>{t("Already have an open task", "Sudah ada tugas terbuka")}</dt><dd>5</dd></div>
            <div><dt>{t("Follow-up completed", "Sudah ditindaklanjuti")}</dt><dd>2</dd></div>
          </dl>
          <p>{t("Start with the five quotes that still need attention. The other seven already have a task or a recorded outcome.",
                "Periksa lima penawaran yang belum ditangani. Tujuh lainnya sudah memiliki tugas atau catatan hasil tindak lanjut.")}</p>
        </div>
      </div>
    </section>"""


def simulator(t):
    rows = [
        ("PN-301", t("Display shelving", "Rak pajang"), 4, 18_500_000),
        ("PN-302", t("Checkout counter", "Meja kasir"), 5, 9_600_000),
        ("PN-303", t("Filing cabinet", "Lemari arsip"), 5, 14_700_000),
        ("PN-304", t("Office chairs", "Kursi kerja"), 7, 8_400_000),
        ("PN-305", t("Conference table", "Meja rapat"), 9, 22_500_000),
    ]
    items = []
    for i, (key, name, day, value) in enumerate(rows):
        amount = f"{value:,}"
        amount = t("IDR "+amount, "Rp"+amount.replace(",", "."))
        items.append(f"""<li>
          <label><input type="checkbox" value="{key}" data-amount="{value}" {"checked" if i < 3 else ""} disabled>
            <span class="x-name"><b>{name}</b><span>{key}</span></span>
            <time datetime="2027-01-{day:02}">{day} Jan</time>
            <span class="x-price">{amount}</span>
            <strong class="x-state" hidden></strong>
          </label>
        </li>""")
    return f"""<section class="x-example wrap" id="simulation" aria-labelledby="x-title">
      <div class="x-intro">
        <div>
          <h2 id="x-title">{t("Review five expiring quotes", "Tinjau lima penawaran yang hampir berakhir")}</h2>
          <p>{t("Of 12 sent quotes, five have open tasks and two have recorded outcomes. Choose from the five that still need attention.",
                "Dari 12 penawaran terkirim, lima sudah memiliki tugas dan dua sudah ditindaklanjuti. Pilih dari lima penawaran yang tersisa.")}</p>
        </div>
        <button type="button" class="x-reset subtle" hidden>
          <svg aria-hidden="true" viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 10a8 8 0 1 1 1 7M4 4v6h6"/></svg>
          {t("Restart simulation", "Ulangi simulasi")}
        </button>
      </div>
      <div class="x-console">
        <div class="x-sheet">
          <div class="x-company"><h3>Contoh Niaga</h3><span>{t("4–10 January 2027", "4–10 Januari 2027")}</span></div>
          <div class="x-columns" aria-hidden="true"><span>{t("Quote", "Penawaran")}</span><span>{t("Expires", "Berakhir")}</span><span>{t("Quoted value", "Nilai penawaran")}</span></div>
          <ul class="x-quotes" aria-label="{t("Choose quotes for follow-up", "Pilih penawaran untuk ditindaklanjuti")}">{"".join(items)}</ul>
          <div class="x-summary" hidden><span>{t("Selection", "Pilihan")}</span><strong id="x-choice"></strong></div>
        </div>
        <div class="x-review">
          <span class="x-mode">{t("Interactive prototype", "Prototipe interaktif")}</span>
          <div role="status" aria-atomic="true">
            <h3>{t("A quote expires today", "Satu penawaran berakhir hari ini")}</h3>
            <p>{t("PN-301 expires on 4 January. Review your selection before scheduling internal follow-ups.",
                  "PN-301 berakhir pada 4 Januari. Periksa pilihan Anda sebelum menjadwalkan tugas internal.")}</p>
          </div>
          <div class="x-value" hidden>
            <span>{t("Selected quote value", "Nilai penawaran terpilih")}</span>
            <strong id="x-value"></strong>
          </div>
          <label class="x-change" hidden><input type="checkbox" checked><span></span></label>
          <div class="x-actions" hidden>
            <button type="button" id="x-next"></button>
            <button type="button" id="x-back" hidden>{t("Change selection", "Ubah pilihan")}</button>
          </div>
          <noscript>{t("Enable JavaScript to test a change in quote status during confirmation.",
                       "Aktifkan JavaScript untuk mencoba perubahan status saat konfirmasi.")}</noscript>
        </div>
      </div>
      <p class="x-disclosure">{t("This browser simulation groups fictional quotes for review. The pilot handles one quote at a time. No request goes to an ERP or AI provider, and no tasks or emails are sent.",
                                "Simulasi di peramban ini memakai data fiktif dan pilihan beberapa penawaran. Addon uji coba menangani satu penawaran per tindakan. Simulasi tidak menghubungi ERP atau penyedia AI, membuat tugas nyata, atau mengirim email.")}</p>
    </section>"""


def feature(t, path, picture):
    title = "Enterprise Resource Execution (ERX)"
    summary = t("Explore ERPForAll’s open-source ERX pilot for expiring sales quotes. Preview tasks, test a last-minute change and check the outcome with fictional data.",
                "Jelajahi uji coba ERX di ERPForAll untuk penawaran penjualan yang hampir kedaluwarsa. Tinjau tugas, uji perubahan status dan periksa hasil dengan data fiktif.")
    image, alt = picture
    content = f"""<main id="main" class="erx">
    <div class="x-hero"><div class="wrap">
      <div class="crumbs"><a href="{path}">ERPForAll</a><span aria-hidden="true">/</span>{t("Pilot in development", "Uji coba dalam pengembangan")}</div>
      <h1>{title}</h1>
      <p>{t('ERX connects business events to the people who can act on them. Explore <a class="subtle" href="#my-work">My work</a> to see how ERP groups assigned activities across apps, or try the sales simulation to see which quotes need a follow-up.',
            'ERX menghubungkan kejadian bisnis dengan orang yang berwenang menanganinya. Lihat cara ERP mengelompokkan aktivitas lintas aplikasi di <a class="subtle" href="#my-work">Pekerjaan saya</a> atau coba simulasi tindak lanjut penawaran.')}</p>
    </div></div>
    {simulator(t)}
    <section class="wrap x-criteria" id="my-work" aria-labelledby="work-title">
      <div>
        <h2 id="work-title">{t("My work across apps", "Pekerjaan saya di berbagai aplikasi")}</h2>
        <h3>{t("What needs attention today?", "Apa yang perlu ditangani hari ini?")}</h3>
        <p>{t("In the optional ERX addon, My work gives internal users a snapshot of recent open activities assigned to them in the active company. ERP calculates the counts by record type and deadline. The main count includes overdue work and work due today. Later deadlines appear separately.",
              "Dengan addon ERX opsional, pengguna internal dapat melihat aktivitas terbuka terbaru yang ditugaskan kepada mereka di perusahaan aktif. ERP menghitung jumlahnya menurut jenis dokumen dan tenggat. Angka utama mencakup pekerjaan yang terlambat dan yang jatuh tempo hari ini. Pekerjaan dengan tenggat setelah hari ini tampil terpisah.")}</p>
      </div>
      <div>
        <h3>{t("The earliest deadline takes priority", "Tenggat terdekat didahulukan")}</h3>
        <p>{t(f'Suppose a <a href="{path}projects/">project task</a> has two reminders for you. One was due yesterday and the other is due tomorrow. The task appears once under <strong>Overdue</strong>. Select the count to open the records you have permission to see.',
              f'Misalnya, Anda mendapat dua pengingat untuk satu <a href="{path}projects/">tugas proyek</a>. Tenggat yang pertama kemarin, yang kedua besok. Tugas itu dihitung sekali di kolom <strong>Terlambat</strong>. Pilih angkanya untuk membuka daftar dokumen sesuai hak akses Anda.')}</p>
        <h3>{t("From warehouse to customer", "Dari gudang ke pelanggan")}</h3>
        <p>{t(f'With the relevant apps installed, use <strong>Due by today</strong> to find a reminder to check a <a href="{path}inventory/">stock transfer</a>. Switch to <strong>Upcoming</strong> to plan a call assigned to you on a customer’s contact record.',
              f'Jika aplikasi terkait terpasang, pilih <strong>Hingga hari ini</strong> untuk mencari pengingat pemeriksaan <a href="{path}inventory/">transfer stok</a>. Gunakan filter <strong>Mendatang</strong> untuk melihat jadwal telepon Anda di catatan kontak pelanggan.')}</p>
        <h3>{t("Decisions waiting for you", "Keputusan yang menunggu Anda")}</h3>
        <p>{t(f'If you have access to the <a href="{path}approvals/">approvals inbox</a>, a separate count shows requests awaiting your decision. Open the inbox to review them under the existing approval rules.',
              f'Jika Anda dapat mengakses <a href="{path}approvals/">kotak masuk persetujuan</a>, angka terpisah menunjukkan jumlah permintaan yang menunggu keputusan Anda. Buka kotak masuk untuk memeriksanya sesuai aturan persetujuan yang berlaku.')}</p>
      </div>
    </section>
    <section class="x-context">
      <div class="wrap">
        <div>
          <h2>{t("Where the pilot fits", "Peran ERX dalam penjualan")}</h2>
          <h3>{t("In ERPForAll today", "Tersedia di ERPForAll")}</h3>
          <p>{t("The sales team tracks opportunities, prepares quotes and schedules activities. With Sales and a configured AI Assistant, a seller can ask how many open quotes expire over the next few days. Access follows the active company and the seller’s permissions.",
                "Tim penjualan dapat memantau peluang, menyusun penawaran, dan menjadwalkan aktivitas. Jika modul Penjualan dan Asisten AI sudah dikonfigurasi, penjual bisa menanyakan jumlah penawaran terbuka yang akan berakhir dalam beberapa hari. Hasil mengikuti perusahaan aktif dan hak akses penjual.")}</p>
          <h3>{t("In development", "Sedang dikembangkan")}</h3>
          <p>{t("The optional ERX addon checks your sent quotes due today or in the next six days. Review a quote, confirm an internal activity and check the receipt. The pilot checks for duplicate follow-ups and leaves customer contact to the salesperson.",
                "Addon ERX bersifat opsional. Periksa penawaran terkirim milik Anda yang berakhir hari ini atau dalam enam hari berikutnya. Tinjau penawaran, konfirmasikan aktivitas internal dan periksa bukti pencatatan. Sistem memeriksa tugas ganda. Penjual tetap memutuskan kapan menghubungi pelanggan.")}</p>
        </div>
        <figure class="guide-shot">
          <a href="/assets/{image}" aria-label="{t("Open the sales pipeline screenshot", "Buka gambar peluang penjualan")}">
            <img src="/assets/{image}" alt="{escape(alt)}" width="1512" height="930" loading="lazy">
          </a>
          <figcaption>{t("ERPForAll CRM demo. Two opportunities worth USD 44,500 in total are still at proposal. The USD 36,000 deal is in negotiation. Check the actual quotes before assigning follow-ups.",
                          "Demo CRM ERPForAll. Dua peluang senilai total USD 44.500 masih di tahap proposal. Satu peluang senilai USD 36.000 masuk negosiasi. Periksa penawaran terkait sebelum membagikan tugas.")}</figcaption>
        </figure>
      </div>
    </section>
    <section class="wrap x-criteria">
      <h2>{t("What to verify before expanding", "Apa yang perlu diuji sebelum diperluas?")}</h2>
      <div>
        <h3>{t("Start with a test database", "Mulai dengan basis data uji")}</h3>
        <p>{t(f'Install the optional ERX addon on a <a href="{path}installation/">test database</a>. Give an internal test user My work (<code>erx.group_work</code>). Open ERX, select My work and check the deadlines against assigned activities. This role does not require Sales access.',
              f'Pasang addon opsional ERX di <a href="{path}installation/">basis data uji</a>. Berikan akses My work (<code>erx.group_work</code>) kepada pengguna internal uji. Buka ERX, pilih Pekerjaan saya, lalu cocokkan tenggat dengan aktivitas pengguna itu. Peran ini tidak memerlukan akses Penjualan.')}</p>
        <h3>{t("Test sales access separately", "Uji akses penjualan secara terpisah")}</h3>
        <p>{t("Quotation follow-ups (<code>erx.group_user</code>) includes My work. The seller also needs Sales permissions. In ERX, open Quotation follow-ups and compare the proposed activity with the original quote.",
              "Peran Quotation follow-ups (<code>erx.group_user</code>) mencakup Pekerjaan saya. Penjual tetap memerlukan hak akses Penjualan. Di ERX, buka Quotation follow-ups dan cocokkan usulan aktivitas dengan penawaran sumber.")}</p>
        <h3>{t("Scope and authority", "Cakupan dan wewenang")}</h3>
        <p>{t("Compare the counts with the original documents. Switch company and role, then confirm that the user cannot act on records outside their scope. An internal reminder gives no authority to change prices, confirm an order or contact a customer.",
              "Cocokkan jumlah dengan dokumen sumber. Ganti perusahaan dan peran, lalu pastikan pengguna hanya bisa bertindak sesuai haknya. Pengingat internal tidak memberikan wewenang untuk mengubah harga, mengonfirmasi pesanan atau menghubungi pelanggan.")}</p>
        <h3>{t("Changes and retries", "Perubahan dan percobaan ulang")}</h3>
        <p>{t("Change one quote between preview and confirmation. Check that the seller can review the revised list. Repeat the confirmation and compare the receipt with the activity list. Count completed follow-ups separately from tasks created.",
              "Ubah satu penawaran sesudah pratinjau dan sebelum konfirmasi. Pastikan penjual bisa meninjau ulang daftar. Ulangi konfirmasi dan cocokkan bukti pencatatan dengan daftar aktivitas. Pisahkan jumlah tugas yang dibuat dari tindak lanjut yang benar-benar selesai.")}</p>
        <h3>{t("Business results", "Hasil bisnis")}</h3>
        <p>{t("Measure time spent reviewing each case and the share of quotes that expire without follow-up. Compare manual work, ERP rules alone and rules with AI explanations. Orders awaiting shipment and discrepancies on vendor bills are possible future trials.",
              "Ukur waktu penanganan dan persentase penawaran yang berakhir tanpa tindak lanjut. Bandingkan cara manual, aturan ERP saja, dan aturan yang dilengkapi penjelasan AI. Pesanan yang tertahan sebelum pengiriman serta selisih tagihan pemasok bisa menjadi uji coba berikutnya.")}</p>
      </div>
    </section>
    <section class="wrap x-background">
      <h2>{t("How the industry uses ERX", "ERX dalam praktik industri")}</h2>
      <p>{t(f'In July 2026, <a href="{GARTNER}">Gartner</a> described ERX as the convergence of connected data, embedded analysis and automation. For a related example, <a href="{MICROSOFT}">Microsoft documents how Sales Order Agent</a> presents quotes and orders for review. The ERPForAll sales pilot focuses on internal work before a quotation expires.',
           f'Pada Juli 2026, <a href="{GARTNER}">Gartner</a> menjelaskan ERX sebagai perpaduan data yang terhubung, analisis di dalam proses kerja, dan otomasi. Sebagai pembanding, <a href="{MICROSOFT}">panduan Sales Order Agent dari Microsoft</a> menunjukkan cara pengguna meninjau usulan penawaran dan pesanan.')}</p>
    </section>
    <section class="wrap related">
      <h2>{t("Explore the underlying applications", "Pelajari aplikasi pendukung")}</h2>
      <div class="guide-list">
        <a href="{path}sales/"><b>{t("CRM and sales", "CRM dan penjualan")}</b><p>{t("Review the sales pipeline and follow a quote into an order.", "Periksa peluang penjualan dan telusuri proses penawaran hingga menjadi pesanan.")}</p></a>
        <a href="{path}ai-assistant/"><b>{t("AI Assistant and Canvas", "Asisten AI dan Canvas")}</b><p>{t("Compare chart and table totals with the sales list.", "Cocokkan angka pada grafik dan tabel dengan daftar penjualan.")}</p></a>
        <a href="{path}approvals/"><b>{t("Approval workflows", "Alur persetujuan")}</b><p>{t("Test a request, a review and the resulting decision.", "Uji pengajuan, pemeriksaan dan hasil keputusan.")}</p></a>
        <a href="{path}access/"><b>{t("Company and role access", "Akses perusahaan dan peran")}</b><p>{t("Check which records each person can see and change.", "Periksa dokumen yang boleh dilihat dan diubah tiap pengguna.")}</p></a>
      </div>
    </section>
  </main>"""
    return title, summary, content
