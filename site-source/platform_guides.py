"""Platform, operations and contributor guides for erfora.org."""


def guides(lang):
    if lang == "en":
        return _EN
    if lang == "id":
        return _ID
    raise ValueError(f"Unsupported guide language: {lang!r}")


def _guide(title, summary, *sections):
    return {"title": title, "summary": summary, "sections": list(sections), "links": []}


_EN = {
    "deployment": _guide(
        "Deploy ERPForAll on a Linux server",
        "Plan a single-node ERPForAll installation with PostgreSQL, a reverse proxy and a readiness check. Rehearse a module upgrade on a copy.",
        ("Prepare a matched release", [
            "A shared evaluation server needs the ERP executable, the addon directory and the browser assets from the "
            "same build. Prepare them on a separate build machine. Record the revision and keep a copy of the previous "
            "release so the team can reproduce either environment.",
            "Point the server configuration to the addon directory and the client asset manifest. Check that all "
            "relative paths resolve from the configuration file’s directory.",
        ]),
        ("Separate database responsibilities", [
            "ERPForAll uses PostgreSQL 18 or later. Configure separate connections for the database owner, application "
            "requests and node operations. All three must reach the same database. Include the maintenance role when "
            "provisioning the database. If you use a connection pooler, select session pooling.",
        ]),
        ("Decide when to admit traffic", [
            "Run the application under a service supervisor. Configure the public origin and place an authenticated "
            "reverse proxy in front of the local listener. On restart, wait until the readiness check returns HTTP 200. "
            "Keep a node returning 503 out of the traffic pool while you investigate.",
        ]),
        ("Rehearse a change", [
            "Restore a backup in isolation. Review the module upgrade plan, including dependent addons. After the upgrade, "
            "publish runtime grants and verify a representative task with an ordinary account. Record any difference "
            "before scheduling the change on the shared server.",
        ]),
    ),
    "access": _guide(
        "Who can see and approve a purchase?",
        "Test ERPForAll roles, record rules and field access with a buyer, a reviewer and two sample companies. Check the effect of changing roles.",
        ("Define the expected decisions", [
            "Give a buyer and a reviewer separate accounts. In a test company, choose a purchase that requires approval "
            "under the configured workflow. Write down who may create the request, change its details, submit it and "
            "approve it. Use a second company for an order outside the buyer’s remit.",
        ]),
        ("Follow the order through both accounts", [
            "With the buyer’s account, create the draft and submit it for review. Open the reviewer’s inbox separately "
            "and find the request. Compare the available actions with your list. If a menu is missing, check the installed "
            "app, the feature settings and the user’s groups independently.",
            "Make a note of the order number so both people can confirm they are reviewing the same request.",
        ]),
        ("Check records and individual fields", [
            "Model permissions govern operations such as reading or editing. Record rules narrow the set of records. "
            "Field restrictions can protect particular values within an otherwise visible document.",
            "Try to find the second company’s order in a list and open its saved address. For a restricted field, "
            "also check whether the buyer can search by it.",
        ]),
        ("Repeat after a transfer", [
            "Change the reviewer’s allowed companies in the test workspace. Sign in again and reopen the previous "
            "view. A remembered company selection cannot grant membership. Record the outcome alongside the role change.",
        ]),
    ),
    "backups": _guide(
        "Restore a workspace and its attachments",
        "Plan an ERPForAll recovery exercise. Restore a local workspace or a managed server, check attachments and identify what a rollback would lose.",
        ("Choose a recovery point", [
            "Create a sample purchase with an attached quotation. Record the document reference, file name and total. "
            "Take a backup, then add a second test transaction. The first record should survive a restore. The second "
            "shows the team exactly which changes a rollback would discard.",
        ]),
        ("For a workspace created in guided setup", [
            "Stop the workspace in the local manager and choose Back up. Allow space for the database cluster, "
            "configuration and runtime storage. The archive includes attachments and credentials.",
            "Use Restore as new on the same platform. The manager creates a separate ID and port and leaves the copy "
            "stopped. Review retained accounts, sessions and outbound connections before starting it.",
        ]),
        ("For a separately managed server", [
            "Coordinate the PostgreSQL snapshot with copies of the attachment stores and protected configuration. "
            "Use backup tools matching the database’s major version. Restore into an isolated database and keep the "
            "corresponding executable, addons and browser assets together.",
            "A restored copy can retain the original store’s ownership identity. Follow the attachment recovery "
            "procedure for a test copy before allowing maintenance on its separate storage.",
        ]),
        ("Measure the result", [
            "Open the purchase and its attachment, verify the amount and check that the later transaction is absent. "
            "Record the elapsed time and any steps the next operator would need to repeat.",
        ]),
    ),
    "development": _guide(
        "Build an ERPForAll addon",
        "Design a supplier reference register with company-specific rules. Choose a declarative or Rust addon, then test installation and upgrades.",
        ("Start with a business rule", [
            "Suppose each supplier sends an external reference with a delivery. Two companies may receive the same "
            "reference, but entering it twice for one company should raise a clear error. Check existing models first. "
            "If a receipt already holds the underlying data, extending it may be enough.",
            "Name the field in terms the receiving team already uses on the delivery note.",
        ]),
        ("Choose the smallest suitable extension", [
            "A data-only addon can define models in TOML and supply views, access records and menus in data files. "
            "For this register, a business key combining company and reference can express the uniqueness rule.",
            "Choose a native Rust addon when the workflow needs custom methods. Use the ERPForAll SDK and declare "
            "dependencies in the addon manifest. Rebuild the server when adding a native crate to the workspace.",
        ]),
        ("Pair the screen with a permissions test", [
            "Give the receiving team a list, a form and an action that opens them. Create two references in separate "
            "test companies. Check that a user assigned to one company can work with its entries and cannot retrieve "
            "the other company’s records.",
        ]),
        ("Exercise the upgrade path", [
            "Try a clean installation and an upgrade from an earlier version. Check existing rows for duplicate "
            "references before introducing the new key. Include a regression test that distinguishes a duplicate "
            "from a valid reference in another company.",
        ]),
    ),
    "ai-configuration": _guide(
        "Configure the AI Assistant for each company",
        "Connect a provider, select permitted models and set a company budget in ERPForAll. Verify the AI route and data access using sample orders.",
        ("Connect an approved provider", [
            "Install AI Assistant in a test workspace. On a system you have upgraded, check the installed AI addon "
            "against the server and client versions. Configure the provider credential on the server. In the technical "
            "AI settings, match the provider name, protocol and endpoint to that registration.",
        ]),
        ("Choose models and a spending limit", [
            "Select the model IDs that the company may use. Refresh the provider’s list if its catalog has changed. "
            "Configure the route and budget for the company in which you plan to ask the first question.",
            "Check the billing currency before entering a limit. The budget uses millionths of a currency unit. "
            "For example, a monthly allowance of ten US dollars is entered as 10,000,000 micro-units in USD.",
        ]),
        ("Compare the answer with a known total", [
            "Use fictional orders. Ask how many confirmed sales orders the active company recorded in a specific month. "
            "A local slash search stays inside the client, so use a natural-language question to exercise the provider. "
            "Compare the result with the filtered Sales list.",
            "For a report that spans several companies, check the totals separately for each company and order "
            "currency.",
        ]),
        ("Verify the audience", [
            "Share the analysis with a test group through Saved Insights. Open it as a colleague with narrower rights. "
            "Check the refreshed figures and the records that colleague can open from the result.",
        ]),
    ),
    "installation": _guide(
        "Install your first ERPForAll workspace",
        "Set up an isolated ERPForAll workspace in a browser. Choose an industry, add demo records and verify the apps and company after sign-in.",
        ("Prepare the local installer", [
            "Guided setup runs on Linux or macOS with Python 3.10 or later, Bash, curl and Docker Compose v2 with "
            "Linux AMD64 support. Use a checkout of the main branch that includes the setup wizard. It installs "
            "a published container image, which may differ from the current source.",
            "Start guided setup from the project directory. The browser opens a local manager. Keep its launch "
            "file private because it grants administrative access for that session.",
        ]),
        ("Select a starting workflow", [
            "Choose Simple and Distribution to evaluate buying, stocking and selling goods. For a sales team that "
            "also tracks opportunities, select Advanced and add CRM. Review the company name, local port, business time "
            "zone and database ID.",
            "The preview helps each team confirm the initial set of apps before installation.",
        ]),
        ("Decide whether to include examples", [
            "The wizard starts with a clean company. Choose sample data for a disposable demonstration. Install the "
            "workspace, open ERPForAll and change the initial administrator password at first sign-in.",
        ]),
        ("Check the workspace as a user", [
            "Review the currency and accounting settings. Open Apps and verify the selection. Some apps install extra "
            "dependencies. Create a separate buyer account and open a sample purchase. Check the company on the document "
            "and confirm that the intended menus are available for that role.",
        ]),
    ),
    "releases": _guide(
        "Choose and verify an ERPForAll release",
        "Compare native packages, container images and source builds. Find the right ERPForAll release for your server and plan a repeatable evaluation.",
        ("Which package fits the server?", [
            "The ERPForAll 1.1.0 release includes native packages for Linux and macOS on x86-64 and ARM64. Select "
            "the architecture of the server. People who use ERPForAll through a web browser can access that server "
            "without installing its binary on their computers.",
            "The published container for this release targets Linux AMD64. Guided setup uses a pinned image. "
            "Teams evaluating a change on the main branch may need a source build to see it.",
        ]),
        ("Identify the exact build", [
            "Check the native archive against the SHA-256 checksum published with its release. Record the release "
            "version and source revision included in the archive. For a container, record the image digest so another "
            "team can pull the same build.",
            "Each native archive also includes the addons, browser assets and licenses for that build.",
        ]),
        ("Try a complete transaction", [
            "ERPForAll is in early development. Use an isolated database and run a representative workflow such as "
            "confirming a purchase, receiving only part of it and checking a supplier bill. Note the installed addons "
            "and any differences from your current process.",
        ]),
        ("Before evaluating an upgrade", [
            "Keep the previous release, database backup, attachment storage and matching configuration available. "
            "Rehearse the upgrade on a restored copy and repeat the same transaction checks before deciding whether "
            "to adopt the new release.",
        ]),
    ),
    "agent-kit": _guide(
        "Develop addons with the ERPForAll Agent Kit",
        "Explore addon dependencies, inspect model definitions and choose the right test scope with the ERPForAll development tools for coding agents.",
        ("Find the code behind a request", [
            "A buyer asks to see a supplier reference on a receipt. Before assigning the change to a coding agent, "
            "use the addon graph to find the model, its fields and the views that display them. The graph reports "
            "source locations and can show which addons depend on a proposed change.",
        ]),
        ("Choose a project scope", [
            "The kit provides task guides and Python tools. The tools use the standard library and require Python 3.10 "
            "or later. Select the target agent and preview the installation. Project scope is useful when a team wants "
            "the guides available only in one checkout.",
            "If the team keeps custom addons in a separate repository, point the graph at the matching "
            "framework checkout.",
        ]),
        ("Inspect the first draft", [
            "For a declarative addon, the scaffolder creates a starting model, list, form, access rows and menu. "
            "Run the addon linter to catch a missing manifest file, a malformed access row or a reference used before "
            "its definition. Install the result in a test workspace to check how it behaves.",
        ]),
        ("Match checks to the change", [
            "The basic level checks compilation and linting. Normal runs affected tests against PostgreSQL. Advanced "
            "covers the full workspace and client suite. Verify the revision and test scope in the results, then "
            "open the receipt screen as a buyer to confirm the requested change.",
        ]),
    ),
    "community": _guide(
        "Work with the ERPForAll community",
        "Bring a business workflow to the ERPForAll community. Learn where to ask questions, discuss design choices and follow an agreed change.",
        ("Bring a specific decision", [
            "ERPForAll is an open-source project from Indonesia in early development. Business teams can help by "
            "explaining the decisions they need to make. For example, when a supplier invoices one hundred units "
            "and only eighty have arrived, who should review the difference and what evidence do they need?",
        ]),
        ("Start a discussion", [
            "Search existing conversations for the business process and the apps involved. Describe the current "
            "workflow, the role of each participant and where the team loses information. Include a fictional order "
            "and a proposed outcome that other people can try in a demonstration workspace.",
            "Mention any differences between departments. A warehouse supervisor may need to confirm quantities "
            "while Finance decides how to handle the bill.",
        ]),
        ("Give an agreed change a clear home", [
            "When a discussion identifies a reproducible defect or an agreed improvement, link it to one issue. "
            "Reuse an existing issue when it covers the same outcome. Add enough detail for another team to decide "
            "whether the requirement applies across industries or belongs in a specialist addon.",
        ]),
        ("Help confirm the result", [
            "Try the integrated revision with the same example. Report what changed for the buyer and reviewer, "
            "which checks passed and what remains open. Workflow examples, translations, documentation corrections "
            "and focused tests all help the next evaluator.",
        ]),
    ),
    "contribute": _guide(
        "Contribute a change to ERPForAll",
        "Prepare a focused ERPForAll contribution, from a reproducible example and a test through review of the proposed change on the main branch.",
        ("Agree on one outcome", [
            "Start with an existing issue or a discussion. A useful change might clarify how a partial receipt affects "
            "a supplier bill. Give the reviewer a small example, the expected result and the part of the application "
            "that owns the decision.",
        ]),
        ("Put the change in the right place", [
            "Keep purchasing rules in an addon. A capability needed by every addon may belong in the framework. "
            "For an approval change, follow the shared approval contract, update the action inventory and keep the "
            "business checks on the source document.",
        ]),
        ("Run the checks that exercise the change", [
            "Add a test for each changed behavior. Run formatting, lint and tests for affected packages. For web "
            "changes, include type checks and client tests. Database tests need a dedicated PostgreSQL environment. "
            "The standard pull request check covers only part of this work.",
            "For the partial receipt example, include a second test with all goods received. A reviewer can "
            "then check that the ordinary workflow still works.",
        ]),
        ("Submit for review", [
            "Target the main branch and link the related issue. Explain how to repeat the example, which checks you "
            "ran and what remains unverified. Submit only material you have the right to contribute under the "
            "project’s license terms. Keep sample records fictional and review screenshots before sharing them.",
        ]),
    ),
    "issues": _guide(
        "Report a reproducible ERPForAll issue",
        "Turn an unexpected ERPForAll result into a useful bug report. Capture the version, user role, sample records and a clear acceptance check.",
        ("Describe the discrepancy", [
            "Name the screen and the result that surprised you. Suppose a filtered order list and a dashboard show "
            "different counts. Record both numbers, the period, the order status and the active company. Explain why "
            "you expected them to agree.",
            "A useful title names the task and the symptom. For example, “Monthly dashboard counts a confirmed "
            "order twice when it has two lines.”",
        ]),
        ("Reduce the example", [
            "Try the same steps in a disposable company with two confirmed orders and one draft. Note whether a single "
            "order contains multiple lines. Use the same account for both views and check the business time zone. "
            "These details help a reviewer distinguish a counting error from a difference in filters.",
        ]),
        ("Record the environment", [
            "Include the ERPForAll release or commit, operating system, PostgreSQL version and affected addons. "
            "For a browser issue, add the browser version and screen size. Review every image and log excerpt for "
            "customer details, account information and credentials. Use private vulnerability reporting for suspected "
            "security problems.",
        ]),
        ("Define the acceptance check", [
            "Search for an existing report before opening an issue. For the example above, a reviewer should be able "
            "to select confirmed orders and see two in both views. Repeat that check on the integrated revision "
            "and record the outcome.",
        ]),
    ),
    "security": _guide(
        "Report a security concern privately",
        "Use ERPForAll’s private vulnerability reporting process. Prepare a minimal example, identify the affected revision and follow the fix.",
        ("Choose the private reporting channel", [
            "If a user unexpectedly sees another company’s records, treat the observation as a potential security "
            "issue. Keep the details out of public issues, discussions and pull requests. Open the ERPForAll repository’s "
            "Security tab and choose Report a vulnerability.",
        ]),
        ("Describe the access you expected", [
            "Identify the release or commit and the affected app. Explain which user role and company were active, "
            "what the person was allowed to do and what appeared on screen. Tell the maintainers whether the problem "
            "occurred during normal use, after a configuration change or following an upgrade.",
            "Separate what you observed from any assumptions about the cause. This helps a maintainer reproduce "
            "the precise situation without access to your environment.",
        ]),
        ("Share only what is needed", [
            "Provide the steps that led to the observation. If you can illustrate the behavior with invented records "
            "in an isolated workspace, include that example. Omit passwords, session information, private documents "
            "and personal data. Avoid opening additional records to estimate the impact.",
        ]),
        ("Follow the report", [
            "Keep follow-up communication in the private report. The project asks reporters to allow time for a fix "
            "before publishing details. ERPForAll is in early development and fixes land on the main branch. Record "
            "the revision you use to verify the correction in your own evaluation environment.",
        ]),
    ),
}

_ID = {
    "deployment": _guide(
        "Menjalankan ERPForAll di server Linux",
        "Siapkan satu server ERPForAll dengan PostgreSQL dan proksi. Periksa kesiapan layanan dan uji pembaruan modul pada salinan basis data.",
        ("Siapkan satu paket rilis", [
            "Untuk evaluasi bersama, siapkan program ERP, direktori addon, dan berkas antarmuka web dari versi "
            "yang sama. Gunakan mesin terpisah untuk membangun paket. Catat revisi sumber dan simpan salinan rilis "
            "sebelumnya agar tim dapat menyiapkan kembali kedua versi.",
            "Tentukan lokasi addon dan manifes aset web dalam konfigurasi server. Apabila menggunakan jalur relatif, "
            "periksa letaknya dari direktori tempat berkas konfigurasi berada.",
        ]),
        ("Pisahkan peran basis data", [
            "ERPForAll menggunakan PostgreSQL 18 atau lebih baru. Siapkan koneksi terpisah untuk pemilik basis data, "
            "permintaan aplikasi, dan operasi simpul server. Ketiganya harus terhubung ke basis data yang sama. "
            "Siapkan pula peran pemeliharaan. Jika memakai pengelola kumpulan koneksi, pilih mode sesi.",
        ]),
        ("Periksa kesiapan layanan", [
            "Jalankan aplikasi di bawah pengelola layanan. Atur alamat publik dan tempatkan proksi balik dengan "
            "autentikasi di depan layanan lokal. Setelah server dimulai ulang, tunggu hasil pemeriksaan kesiapan "
            "HTTP 200. Jika hasilnya 503, periksa penyebabnya sebelum mengarahkan pengguna ke server tersebut.",
        ]),
        ("Uji pembaruan modul", [
            "Pulihkan cadangan di lingkungan terpisah. Tinjau rencana pembaruan dan addon lain yang bergantung pada "
            "modul tersebut. Setelah memperbarui modul, terapkan kembali hak akses basis data untuk aplikasi. Uji "
            "satu proses kerja dengan akun pengguna biasa sebelum menjadwalkan pembaruan di server bersama.",
        ]),
    ),
    "access": _guide(
        "Siapa yang boleh meninjau dan menyetujui pembelian?",
        "Uji hak akses ERPForAll dengan dua perusahaan contoh, seorang pembeli, dan seorang pemeriksa. Periksa batas akses saat peran berubah.",
        ("Tentukan kewenangan setiap peran", [
            "Buat akun terpisah bagi staf pembelian dan pemeriksa. Pilih transaksi di perusahaan uji yang memerlukan "
            "persetujuan sesuai aturan yang berlaku. Catat siapa yang boleh membuat permintaan, mengubah rincian, "
            "mengajukan, dan menyetujuinya. Siapkan satu pesanan di perusahaan kedua yang berada di luar tanggung jawab "
            "staf pembelian tersebut.",
        ]),
        ("Ikuti proses melalui kedua akun", [
            "Gunakan akun staf pembelian untuk membuat draf dan mengajukannya. Buka kotak masuk pemeriksa secara "
            "terpisah dan cari permintaan tadi. Cocokkan tindakan yang tersedia dengan pembagian kewenangan. Jika "
            "menu tidak muncul, periksa aplikasi yang terpasang, pengaturan fitur, dan keanggotaan grup pengguna.",
            "Catat nomor pesanan supaya keduanya dapat memastikan bahwa mereka sedang memeriksa permintaan yang "
            "sama.",
        ]),
        ("Periksa batas akses hingga ke kolom", [
            "Izin pada model mengatur tindakan seperti membaca atau mengubah data. Aturan rekaman membatasi data "
            "yang dapat dijangkau. Pembatasan kolom melindungi nilai tertentu di dalam dokumen yang bisa dibuka.",
            "Cari pesanan perusahaan kedua di daftar, lalu coba buka alamat dokumen yang telah disimpan. Jika ada "
            "kolom khusus pemeriksa, periksa juga apakah staf pembelian dapat menggunakannya untuk mencari data.",
        ]),
        ("Ulangi setelah pemindahan tugas", [
            "Ubah daftar perusahaan yang diizinkan untuk pemeriksa di ruang uji. Masuk kembali dan buka tampilan "
            "lama. Pilihan perusahaan yang tersimpan tidak memberikan hak akses tambahan. Catat hasilnya bersama "
            "perubahan peran.",
        ]),
    ),
    "backups": _guide(
        "Memulihkan ruang kerja beserta lampiran",
        "Uji pemulihan ERPForAll di ruang kerja lokal atau server terkelola. Periksa dokumen, lampiran, dan transaksi yang terdampak pemulihan.",
        ("Tentukan titik pemulihan", [
            "Buat contoh pesanan pembelian dengan lampiran penawaran. Catat nomor dokumen, nama berkas, dan totalnya. "
            "Buat cadangan, lalu tambahkan satu transaksi uji lagi. Pesanan pertama harus tersedia setelah pemulihan. "
            "Transaksi kedua menunjukkan perubahan yang akan hilang jika tim kembali ke cadangan tersebut.",
        ]),
        ("Ruang kerja dari panduan instalasi", [
            "Hentikan ruang kerja melalui pengelola lokal, lalu pilih Back up. Sediakan ruang untuk seluruh klaster "
            "basis data, konfigurasi, dan penyimpanan aplikasi. Arsip ini juga memuat lampiran dan informasi akses.",
            "Pilih Restore as new pada platform yang sama. Pengelola membuat salinan dengan ID dan port berbeda. "
            "Salinan masih dalam keadaan berhenti. Tinjau akun, sesi, dan koneksi keluar yang ikut tersalin sebelum "
            "menjalankannya.",
        ]),
        ("Server yang dikelola sendiri", [
            "Ambil cadangan PostgreSQL, penyimpanan lampiran, dan konfigurasi terlindungi pada titik waktu yang sesuai. "
            "Gunakan alat pencadangan yang cocok dengan versi mayor PostgreSQL. Pulihkan ke basis data terpisah dan "
            "siapkan program, addon, serta aset web dari rilis yang sama.",
            "Salinan dapat membawa identitas pemilik penyimpanan asal. Ikuti prosedur pemulihan lampiran untuk "
            "salinan uji sebelum mengaktifkan pemeliharaan pada penyimpanannya sendiri.",
        ]),
        ("Ukur hasil latihan", [
            "Buka pesanan dan lampirannya, cocokkan nominal, lalu pastikan transaksi kedua tidak ikut muncul. "
            "Catat waktu pemulihan serta langkah yang perlu diulangi oleh operator berikutnya.",
        ]),
    ),
    "development": _guide(
        "Membuat addon ERPForAll",
        "Rancang pencatatan referensi pemasok per perusahaan. Pilih addon deklaratif atau Rust, lalu uji pemasangan, hak akses, dan pembaruan.",
        ("Mulai dari aturan bisnis", [
            "Misalkan pemasok mengirim nomor referensi untuk setiap pengiriman. Dua perusahaan boleh menerima nomor "
            "yang sama, tetapi pencatatan dua kali dalam satu perusahaan harus menghasilkan pesan kesalahan yang "
            "jelas. Tinjau model yang tersedia. Jika dokumen penerimaan sudah memuat data yang diperlukan, cukup "
            "perluas model tersebut.",
            "Gunakan istilah yang sudah dikenal tim penerimaan dari surat jalan sebagai nama kolom baru.",
        ]),
        ("Pilih bentuk pengembangan", [
            "Addon deklaratif dapat mendefinisikan model dalam TOML serta menyediakan tampilan, hak akses, dan menu "
            "melalui berkas data. Untuk contoh ini, gunakan gabungan perusahaan dan nomor referensi sebagai kunci "
            "unik.",
            "Jika proses membutuhkan metode khusus, gunakan addon Rust dengan SDK ERPForAll. Cantumkan dependensi "
            "pada manifes addon. Bangun ulang server ketika menambahkan paket Rust ke proyek.",
        ]),
        ("Uji layar dan izin bersama-sama", [
            "Sediakan daftar, formulir, dan tindakan untuk membukanya bagi tim penerimaan. Masukkan nomor yang sama "
            "di dua perusahaan uji. Periksa apakah staf yang ditugaskan di satu perusahaan bisa mengelola datanya "
            "sendiri dan tidak bisa mengambil data perusahaan lain.",
        ]),
        ("Uji pemasangan dan pembaruan", [
            "Coba pemasangan baru serta pembaruan dari versi sebelumnya. Periksa duplikasi pada data lama sebelum "
            "memberlakukan kunci unik. Tambahkan pengujian yang membedakan nomor ganda dalam satu perusahaan dengan "
            "nomor yang sah di perusahaan lain.",
        ]),
    ),
    "ai-configuration": _guide(
        "Mengatur Asisten AI untuk setiap perusahaan",
        "Hubungkan penyedia AI ke ERPForAll, pilih model dan anggaran perusahaan, lalu uji rute serta izin pembacaan data dengan pesanan contoh.",
        ("Hubungkan penyedia yang disetujui", [
            "Pasang Asisten AI di ruang kerja uji. Jika sistem baru diperbarui, periksa kesesuaian versi addon AI, "
            "server, dan antarmuka web. Atur kredensial penyedia di server. Di pengaturan teknis AI, cocokkan nama, "
            "protokol, dan alamat layanan dengan yang terdaftar di server.",
        ]),
        ("Pilih model dan batas biaya", [
            "Pilih model yang boleh digunakan perusahaan. Muat ulang daftar model jika katalog penyedia berubah. "
            "Tetapkan rute dan anggaran untuk perusahaan yang akan aktif saat pertanyaan pertama dikirim.",
            "Periksa mata uang penagihan sebelum mengisi batas biaya. Anggaran dinyatakan dalam sepersejuta unit "
            "mata uang. Misalnya, untuk batas bulanan sepuluh dolar AS, masukkan 10.000.000 unit mikro dalam USD.",
        ]),
        ("Bandingkan jawaban dengan angka acuan", [
            "Gunakan pesanan fiktif. Tanyakan jumlah pesanan penjualan yang telah dikonfirmasi pada bulan tertentu "
            "di perusahaan aktif. Pencarian lokal dengan tanda garis miring berjalan di sisi pengguna. Gunakan kalimat "
            "biasa untuk menguji koneksi penyedia. Cocokkan hasilnya dengan daftar Penjualan menggunakan filter yang sama.",
            "Jika laporan mencakup beberapa perusahaan, cocokkan hasil secara terpisah untuk setiap perusahaan "
            "dan mata uang pesanan.",
        ]),
        ("Uji hak pembaca", [
            "Bagikan analisis kepada grup uji melalui Saved Insights. Buka laporan sebagai rekan dengan izin lebih "
            "terbatas. Periksa angka setelah penyegaran dan dokumen yang dapat dibuka oleh rekan tersebut dari hasilnya.",
        ]),
    ),
    "installation": _guide(
        "Memasang ruang kerja ERPForAll pertama Anda",
        "Gunakan peramban untuk menyiapkan ruang kerja ERPForAll. Pilih industri, tambahkan data contoh, lalu periksa aplikasi dan identitas perusahaan.",
        ("Siapkan pengelola lokal", [
            "Panduan instalasi berjalan di Linux atau macOS dengan Python 3.10 atau lebih baru, Bash, curl, dan "
            "Docker Compose v2 yang mendukung Linux AMD64. Gunakan salinan cabang main yang memuat pengelola instalasi. "
            "Pengelola memasang citra kontainer yang telah diterbitkan. Versinya bisa berbeda dari kode sumber terkini.",
            "Jalankan panduan instalasi dari direktori proyek. Peramban akan membuka pengelola lokal. Jaga kerahasiaan "
            "berkas peluncur karena berkas tersebut memberikan akses administratif untuk sesi itu.",
        ]),
        ("Pilih proses awal", [
            "Pilih Simple dan Distribution untuk mencoba pembelian, penyimpanan, serta penjualan barang. Jika tim "
            "penjualan juga mengelola peluang, pilih Advanced dan tambahkan CRM. Tinjau nama perusahaan, port lokal, "
            "zona waktu bisnis, dan ID basis data.",
            "Melalui pratinjau, setiap tim dapat memeriksa pilihan aplikasi sebelum memasangnya.",
        ]),
        ("Tentukan kebutuhan data contoh", [
            "Secara bawaan, pengelola membuat perusahaan tanpa transaksi contoh. Aktifkan data contoh untuk demonstrasi "
            "di ruang kerja terpisah. Pasang ruang kerja, buka ERPForAll, dan ubah kata sandi awal administrator "
            "saat pertama kali masuk.",
        ]),
        ("Masuk sebagai pengguna biasa", [
            "Periksa mata uang dan pengaturan akuntansi. Buka daftar aplikasi untuk memeriksa pilihan Anda. Beberapa "
            "aplikasi memasang modul tambahan sebagai dependensi. Buat akun staf pembelian dan buka satu pesanan contoh. "
            "Cocokkan nama perusahaan pada dokumen dan menu yang tersedia dengan peran pengguna.",
        ]),
    ),
    "releases": _guide(
        "Memilih dan memeriksa rilis ERPForAll",
        "Bandingkan paket server, citra kontainer, dan kode sumber ERPForAll. Periksa unduhan dan siapkan evaluasi yang bisa diulangi oleh tim lain.",
        ("Paket mana yang sesuai untuk server Anda?", [
            "Rilis ERPForAll 1.1.0 menyediakan paket untuk Linux dan macOS pada arsitektur x86-64 serta ARM64. "
            "Pilih sesuai arsitektur mesin server. Pengguna yang membuka ERPForAll melalui peramban dapat mengakses "
            "server tersebut tanpa memasang program server di komputer masing-masing.",
            "Citra kontainer untuk rilis ini ditujukan bagi Linux AMD64. Panduan instalasi memakai citra yang telah "
            "ditentukan. Tim yang ingin mengevaluasi perubahan di cabang main mungkin perlu membangun aplikasi dari "
            "kode sumber.",
        ]),
        ("Catat versi yang diuji", [
            "Bandingkan hasil perhitungan SHA-256 arsip dengan nilai yang diterbitkan bersama rilis. Catat versi rilis "
            "dan revisi sumber yang disertakan dalam paket. Untuk kontainer, simpan identitas citra berupa digest agar "
            "tim lain dapat mengambil salinan yang sama.",
            "Di dalam arsip paket tersedia pula addon, berkas antarmuka web, dan lisensi yang menyertai versi "
            "tersebut.",
        ]),
        ("Coba satu transaksi hingga selesai", [
            "ERPForAll masih dalam tahap awal pengembangan. Gunakan basis data terpisah untuk mengonfirmasi pembelian, "
            "menerima sebagian barang, dan memeriksa tagihan pemasok. Catat addon yang terpasang dan perbedaan dengan "
            "prosedur kerja saat ini.",
        ]),
        ("Sebelum mencoba pembaruan", [
            "Siapkan rilis sebelumnya, cadangan basis data, penyimpanan lampiran, dan konfigurasi yang sesuai. "
            "Coba pembaruan pada salinan hasil pemulihan dan ulangi pemeriksaan transaksi yang sama sebelum tim "
            "memutuskan untuk menggunakan rilis baru.",
        ]),
    ),
    "agent-kit": _guide(
        "Mengembangkan addon dengan ERPForAll Agent Kit",
        "Telusuri dependensi addon, periksa definisi model, dan pilih cakupan pengujian dengan alat pengembangan ERPForAll untuk agen pemrograman.",
        ("Temukan bagian kode yang relevan", [
            "Staf pembelian ingin melihat referensi pemasok di dokumen penerimaan. Sebelum menugaskan perubahan "
            "kepada agen pemrograman, gunakan grafik dependensi addon untuk mencari model, kolom, dan tampilan yang "
            "memuatnya. Alat ini menunjukkan lokasi sumber dan addon lain yang mungkin terdampak.",
        ]),
        ("Tentukan cakupan pemasangan", [
            "Agent Kit menyediakan panduan tugas dan alat berbasis Python. Alat tersebut hanya menggunakan pustaka "
            "standar dan membutuhkan Python 3.10 atau lebih baru. Pilih agen dan tinjau rencana pemasangan. Cakupan "
            "proyek berguna jika tim menginginkan panduan hanya tersedia dalam satu salinan repositori.",
            "Untuk addon khusus yang disimpan di repositori terpisah, arahkan alat penelusuran ke salinan "
            "kerangka ERPForAll yang sesuai.",
        ]),
        ("Periksa rancangan awal", [
            "Untuk addon deklaratif, pembuat kerangka menyiapkan model awal, daftar, formulir, aturan akses, dan menu. "
            "Jalankan pemeriksa addon untuk menemukan berkas yang terlewat dalam manifes, kesalahan bentuk baris akses, "
            "atau referensi yang digunakan terlalu dini. Pasang hasilnya di ruang kerja uji untuk memeriksa perilakunya.",
        ]),
        ("Sesuaikan pengujian dengan perubahan", [
            "Tingkat basic memeriksa kompilasi dan aturan penulisan kode. Normal menjalankan pengujian yang terdampak "
            "dengan PostgreSQL. Advanced mencakup seluruh proyek dan pengujian antarmuka. Periksa revisi dan cakupan "
            "yang tercatat dalam hasil pengujian. Buka kembali dokumen penerimaan sebagai staf pembelian untuk "
            "memastikan referensi pemasok sudah terlihat.",
        ]),
    ),
    "community": _guide(
        "Bergabung dalam komunitas ERPForAll",
        "Bahas kebutuhan bisnis di komunitas ERPForAll. Pelajari tempat bertanya, cara menyampaikan usulan, dan cara mengikuti perubahan hingga diuji.",
        ("Mulai dari keputusan yang dihadapi tim", [
            "ERPForAll merupakan proyek sumber terbuka dari Indonesia yang masih dalam tahap awal pengembangan. Tim "
            "bisnis dapat membantu dengan menjelaskan keputusan yang mereka hadapi. Misalnya, ketika pemasok menagih "
            "seratus unit dan gudang baru menerima delapan puluh, siapa yang perlu memeriksa selisihnya? Bukti apa "
            "yang mereka perlukan?",
        ]),
        ("Buka percakapan", [
            "Cari pembahasan yang sudah ada berdasarkan proses bisnis dan aplikasi yang digunakan. Jelaskan alur kerja "
            "saat ini, tugas setiap pihak, serta informasi yang sulit diperoleh. Sertakan pesanan fiktif dan usulan "
            "hasil yang dapat dicoba orang lain di ruang kerja demo.",
            "Sampaikan juga perbedaan tugas antarbagian. Kepala gudang mungkin perlu mengonfirmasi jumlah "
            "barang, sementara tim keuangan memutuskan cara menangani tagihan.",
        ]),
        ("Lacak usulan yang disepakati", [
            "Jika diskusi menghasilkan temuan yang dapat diulang atau usulan yang disepakati, hubungkan percakapan "
            "dengan satu laporan masalah. Gunakan laporan yang sudah ada jika tujuannya sama. Tambahkan konteks "
            "yang membantu tim lain menilai apakah kebutuhan itu berlaku lintas industri atau memerlukan addon khusus.",
        ]),
        ("Bantu memeriksa hasilnya", [
            "Uji revisi yang sudah digabungkan dengan contoh semula. Laporkan perubahan bagi staf pembelian dan "
            "pemeriksa, pemeriksaan yang berhasil, serta hal yang masih terbuka. Contoh proses kerja, terjemahan, "
            "perbaikan panduan, dan pengujian terarah turut membantu pengguna berikutnya.",
        ]),
    ),
    "contribute": _guide(
        "Mengajukan perubahan untuk ERPForAll",
        "Siapkan kontribusi ERPForAll dengan tujuan terukur. Sertakan contoh yang dapat diulang, hasil pengujian, serta usulan perubahan untuk cabang main.",
        ("Sepakati satu hasil", [
            "Mulailah dari diskusi atau laporan masalah yang sudah ada. Misalnya, tim ingin memperjelas pengaruh "
            "penerimaan sebagian barang terhadap tagihan pemasok. Berikan satu contoh sederhana, hasil yang diharapkan, "
            "dan bagian aplikasi yang bertanggung jawab atas keputusan tersebut.",
        ]),
        ("Pilih tempat yang tepat", [
            "Aturan pembelian berada di addon. Kemampuan yang dibutuhkan setiap addon dapat dipertimbangkan untuk "
            "kerangka inti. Jika perubahan menyangkut persetujuan, ikuti ketentuan integrasi persetujuan bersama, "
            "perbarui daftar tindakan, dan pertahankan pemeriksaan bisnis pada dokumen sumber.",
        ]),
        ("Uji perilaku yang berubah", [
            "Tambahkan pengujian untuk setiap perubahan perilaku. Jalankan pemeriksaan format, kualitas kode, dan "
            "pengujian pada paket yang terdampak. Sertakan pemeriksaan tipe dan pengujian antarmuka untuk perubahan "
            "web. Siapkan lingkungan PostgreSQL tersendiri untuk pengujian basis data. Pemeriksaan otomatis saat "
            "mengajukan perubahan hanya mencakup sebagian pekerjaan ini.",
            "Untuk contoh penerimaan sebagian barang, tambahkan satu pengujian lagi dengan seluruh barang sudah "
            "diterima. Pemeriksa dapat memastikan bahwa perubahan tetap mendukung proses penerimaan biasa "
            "dengan jumlah lengkap.",
        ]),
        ("Ajukan untuk ditinjau", [
            "Arahkan usulan ke cabang main dan tautkan laporan terkait. Jelaskan cara mengulangi contoh, pemeriksaan "
            "yang sudah dijalankan, dan hal yang belum diverifikasi. Pastikan Anda berhak menyumbangkan materi tersebut "
            "sesuai ketentuan lisensi proyek. Gunakan contoh fiktif dan periksa tangkapan layar sebelum membagikannya.",
        ]),
    ),
    "issues": _guide(
        "Melaporkan masalah ERPForAll yang bisa diulang",
        "Jelaskan hasil yang tidak sesuai di ERPForAll. Catat versi, peran pengguna, data contoh, dan cara memeriksa apakah masalah sudah teratasi.",
        ("Jelaskan perbedaannya", [
            "Sebutkan layar dan hasil yang tidak sesuai harapan. Misalnya, daftar pesanan yang sudah disaring dan "
            "dasbor menampilkan jumlah berbeda. Catat kedua angka, periode, status pesanan, serta perusahaan aktif. "
            "Jelaskan mengapa Anda mengharapkan hasil yang sama.",
            "Pilih judul yang menyebutkan proses dan gejala yang Anda temukan. Misalnya, “Dasbor bulanan "
            "menghitung satu pesanan terkonfirmasi dua kali saat pesanan memuat dua baris produk.”",
        ]),
        ("Sederhanakan contoh", [
            "Ulangi langkah di perusahaan uji dengan dua pesanan terkonfirmasi dan satu draf. Catat apakah satu "
            "pesanan memuat lebih dari satu baris produk. Gunakan akun yang sama untuk kedua tampilan dan periksa "
            "zona waktu bisnis. Rincian tersebut membantu pemeriksa membedakan kesalahan perhitungan dari perbedaan "
            "filter.",
        ]),
        ("Catat lingkungan pengujian", [
            "Sertakan versi rilis atau revisi ERPForAll, sistem operasi, versi PostgreSQL, dan addon terkait. Untuk "
            "masalah antarmuka web, tambahkan versi peramban dan ukuran layar. Periksa setiap gambar dan cuplikan "
            "catatan sistem agar tidak memuat data pelanggan, informasi akun, atau kredensial. Gunakan jalur pelaporan "
            "privat untuk dugaan masalah keamanan.",
        ]),
        ("Tentukan cara memeriksa perbaikan", [
            "Cari laporan serupa sebelum membuat laporan baru. Dalam contoh tadi, pemeriksa seharusnya bisa memilih "
            "pesanan terkonfirmasi dan melihat jumlah dua di kedua tampilan. Ulangi pemeriksaan setelah perubahan "
            "digabungkan dan catat hasilnya.",
        ]),
    ),
    "security": _guide(
        "Melaporkan masalah keamanan secara privat",
        "Gunakan jalur pelaporan kerentanan privat ERPForAll. Siapkan contoh sederhana, identifikasi revisi yang terdampak, dan ikuti perbaikannya.",
        ("Pilih jalur pelaporan privat", [
            "Jika pengguna tiba-tiba melihat data perusahaan lain di luar kewenangannya, perlakukan temuan itu sebagai "
            "dugaan masalah keamanan. Simpan rincian di luar laporan masalah, forum diskusi, dan usulan perubahan publik. "
            "Buka tab Security di repositori ERPForAll dan pilih Report a vulnerability.",
        ]),
        ("Jelaskan batas akses yang diharapkan", [
            "Cantumkan versi rilis atau revisi dan aplikasi terkait. Jelaskan peran pengguna serta perusahaan yang "
            "aktif, tindakan yang semestinya diizinkan, dan informasi yang muncul di layar. Beri tahu pengelola apakah "
            "masalah terlihat saat penggunaan biasa, setelah perubahan konfigurasi, atau setelah pembaruan aplikasi.",
            "Pisahkan hasil pengamatan dari dugaan mengenai penyebabnya. Dengan begitu, pengelola dapat "
            "memeriksa situasi yang sama tanpa harus masuk ke lingkungan kerja Anda.",
        ]),
        ("Sertakan informasi seperlunya", [
            "Tuliskan langkah yang mengarah pada temuan tersebut. Jika perilaku yang sama dapat diperagakan dengan data "
            "fiktif dalam ruang kerja terpisah, sertakan contohnya. Jangan sertakan kata sandi, informasi sesi, dokumen "
            "privat, atau data pribadi. Hindari membuka rekaman lain untuk memperkirakan luas dampak.",
        ]),
        ("Ikuti perkembangan laporan", [
            "Lanjutkan komunikasi melalui laporan privat. Pengelola proyek meminta waktu untuk memperbaiki masalah "
            "sebelum rincian dipublikasikan. ERPForAll masih dalam tahap awal pengembangan dan perbaikan masuk ke "
            "cabang main. Catat revisi yang digunakan saat memeriksa perbaikan di lingkungan evaluasi Anda.",
        ]),
    ),
}
