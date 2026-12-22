"""Decisions illustrated by the platform guide screenshots."""


def notes(t):
    return {
        "deployment": t(
            "Accounting separates global settings from company settings. After deployment, check which teams can open the budgeting and consolidation reports in each company.",
            "Akuntansi memisahkan pengaturan global dan perusahaan. Setelah penerapan, periksa tim yang bisa mengakses laporan anggaran dan konsolidasi di setiap perusahaan."),
        "access": t(
            "Every buyer can confirm an order directly. To test an approval limit, change the policy and compare orders just below and above the threshold.",
            "Setiap pembeli bisa langsung mengonfirmasi pesanan. Untuk menguji batas persetujuan, ubah kebijakan dan bandingkan pesanan tepat di bawah serta di atas ambang tersebut."),
        "backups": t(
            "Receivables end at zero after a USD 15 debit and a USD 15 credit. Verify both movements after a restore. A missing pair would leave the same closing balance.",
            "Piutang berakhir nol setelah debit dan kredit masing-masing USD 15. Periksa kedua mutasi setelah pemulihan karena saldo akhir tetap sama jika keduanya hilang."),
        "development": t(
            "The editor lists 798 views, with separate form and list layouts for accounts. Edit the list to compare fields across records without changing the account form.",
            "Editor menampilkan 798 tampilan. Akun memiliki formulir dan daftar terpisah. Ubah daftar untuk membandingkan data antarbaris tanpa mengubah formulir akun."),
        "installation": t(
            "The Professional services preset includes six apps, with Projects and Timesheets already selected. "
            "If your team also buys materials, switch to Advanced and review whether to add Purchasing before installation.",
            "Pilihan jasa profesional mencakup enam aplikasi, termasuk Proyek dan Pencatatan Waktu. "
            "Jika tim juga membeli bahan, masuk ke mode Advanced dan pertimbangkan penambahan aplikasi Pembelian sebelum instalasi.",
        ),
        "releases": t(
            "After an update, check the launcher with the same role. Open Purchase and Accounting to confirm that a buyer can still trace an order to its bill.",
            "Setelah pembaruan, periksa daftar aplikasi dengan peran yang sama. Buka Pembelian dan Akuntansi untuk memastikan pembeli bisa menelusuri pesanan hingga tagihannya."),
        "agent-kit": t(
            "The desk has two variants but no units on hand. Check the stock of each variant before adding an availability indicator to the product form.",
            "Meja kerja memiliki dua varian dengan stok kosong. Periksa stok per varian sebelum menambahkan indikator ketersediaan ke formulir produk."),
        "community": t(
            "The coffee delivery needs a weight check and a seal inspection. When asking the community about a failed inspection, include the test type and the expected tolerance.",
            "Kiriman kopi memerlukan pemeriksaan berat dan segel. Saat mendiskusikan pemeriksaan yang gagal di komunitas, sertakan jenis pengujian dan batas toleransinya."),
        "contribute": t(
            "One unit entered stock, went to a customer and came back. When contributing a change to returns, include a test that checks all three movements and the final quantity of one.",
            "Satu unit masuk gudang, dikirim ke pelanggan, lalu kembali ke gudang. Saat mengusulkan perubahan pada retur, sertakan pengujian untuk ketiga mutasi dan saldo akhir satu unit."),
        "issues": t(
            "The second customer has the most sales, yet the two margins in dollars are only USD 10 apart. Include both the margin amount and the percentage when reporting a discrepancy.",
            "Penjualan pelanggan kedua paling besar, tetapi selisih margin kedua pelanggan hanya USD 10. Saat melaporkan selisih, sertakan nilai dan persentase marginnya."),
        "security": t(
            "Check the inventory settings for traceability and delivery documents. When reporting an exposure, specify whether the detail appeared on screen or on a printed slip.",
            "Periksa pengaturan pelacakan stok dan dokumen pengiriman. Saat melaporkan data yang terlihat tanpa izin, jelaskan apakah data muncul di layar atau di surat jalan tercetak."),
    }
