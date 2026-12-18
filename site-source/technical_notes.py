"""Decisions illustrated by the platform guide screenshots."""


def notes(t):
    return {
        "deployment": t(
            "Global settings show four accounting features enabled, including budget controls and group consolidation. "
            "After deployment, switch to the current company and verify that its finance team can open the expected reports.",
            "Empat fitur akuntansi aktif di pengaturan global, termasuk pengendalian anggaran dan konsolidasi grup. "
            "Setelah penerapan, beralihlah ke pengaturan perusahaan aktif dan pastikan tim keuangan dapat membuka laporan yang diperlukan.",
        ),
        "access": t(
            "The manager threshold reads 5,000, yet the selected policy lets every buyer confirm orders directly. "
            "To test manager approval, change the policy in a demo company and try orders on either side of the threshold.",
            "Ambang persetujuan manajer terisi 5.000, tetapi kebijakan yang dipilih mengizinkan setiap pembeli langsung mengonfirmasi pesanan. "
            "Untuk menguji persetujuan manajer, ubah kebijakan di perusahaan demo dan coba pesanan di bawah serta di atas ambang tersebut.",
        ),
        "backups": t(
            "Petty cash ends at zero after a $100 debit and a $100 credit. "
            "After restoring the backup, check both movements for the same period because a missing pair would leave the closing balance unchanged.",
            "Saldo akhir kas kecil nol setelah debit dan kredit masing-masing 100 dolar AS. "
            "Sesudah pemulihan, periksa kedua mutasi pada periode yang sama karena hilangnya kedua transaksi sekaligus tidak mengubah saldo akhir.",
        ),
        "development": t(
            "Among 600 installed views, the account model has separate form and list entries. "
            "Search by model and choose the list if buyers need to compare values across records before opening one.",
            "Di antara 600 tampilan terpasang, model akun memiliki entri terpisah untuk formulir dan daftar. "
            "Cari berdasarkan model dan pilih daftar bila pengguna perlu membandingkan nilai beberapa baris sebelum membuka satu dokumen.",
        ),
        "installation": t(
            "The Professional services preset includes six apps, with Projects and Timesheets already selected. "
            "If your team also buys materials, switch to Advanced and review whether to add Purchasing before installation.",
            "Pilihan jasa profesional mencakup enam aplikasi, termasuk Proyek dan Pencatatan Waktu. "
            "Jika tim juga membeli bahan, masuk ke mode Advanced dan pertimbangkan penambahan aplikasi Pembelian sebelum instalasi.",
        ),
        "releases": t(
            "The launcher shows ten apps, including Purchase and Accounting. "
            "After an upgrade, sign in with the same role and open both apps to verify that a buyer can still trace a purchase to its bill.",
            "Daftar ini memuat sepuluh aplikasi, termasuk Pembelian dan Akuntansi. "
            "Setelah pembaruan, masuk dengan peran yang sama dan buka keduanya untuk memastikan pembeli masih bisa menelusuri pesanan hingga tagihannya.",
        ),
        "agent-kit": t(
            "On hand and forecast both show 12 units, with one stock movement linked to the product. "
            "After changing the form, open that movement to check that the addon preserved the link.",
            "Stok tersedia dan proyeksi sama-sama menunjukkan 12 unit, dengan satu mutasi terkait produk. "
            "Setelah mengubah formulir, buka mutasi tersebut untuk memastikan tautan tetap berfungsi setelah pemasangan addon.",
        ),
        "community": t(
            "The same coffee delivery passed its weight check and failed its packaging inspection. "
            "When bringing this example to the community, specify who should decide whether the warehouse can accept the shipment.",
            "Kiriman kopi yang sama lolos pemeriksaan berat tetapi gagal dalam pemeriksaan kemasan. "
            "Saat membahas contoh ini bersama komunitas, jelaskan siapa yang berwenang memutuskan apakah gudang boleh menerima kiriman tersebut.",
        ),
        "contribute": t(
            "A $100 freight charge raises the value of ten units from $500 to $600. "
            "For a valuation change, give reviewers a test that also checks the resulting cost of $60 per unit.",
            "Ongkos angkut 100 dolar AS menaikkan nilai sepuluh unit barang dari 500 menjadi 600 dolar AS. "
            "Saat mengusulkan perubahan valuasi, sertakan pengujian yang memeriksa hasil per unit sebesar 60 dolar AS.",
        ),
        "issues": t(
            "Under Quotation, the pivot shows a count of 5 and a quantity of 18. "
            "When reporting a discrepancy, name the measure and status you compared so another person can reproduce the result.",
            "Pada kolom Quotation, tabel pivot menunjukkan hitungan 5 dan kuantitas 18. "
            "Saat melaporkan selisih, sebutkan ukuran dan status yang dibandingkan agar pemeriksa dapat mengulangi perhitungan yang sama.",
        ),
        "security": t(
            "Expiry dates are enabled, while printing them on delivery slips is unchecked. "
            "If a user sees unexpected lot details, specify whether they appeared in the workspace or on the printed document when reporting privately.",
            "Fitur tanggal kedaluwarsa aktif, sedangkan opsi pencetakannya di surat jalan tidak dicentang. "
            "Jika rincian lot terlihat di luar kewenangan pengguna, jelaskan dalam laporan privat apakah informasi muncul di aplikasi atau pada dokumen cetak.",
        ),
    }
