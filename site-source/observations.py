"""What to check in the displayed example, localized alongside the product guide."""
from technical_notes import notes


def observations(t):
    return notes(t) | {
        "sales": t(
            "Of six opportunities, two are at proposal and only one is in negotiation. Before forecasting a close, ask what would move each proposal to the next stage.",
            "Dari enam peluang, dua berada di tahap proposal dan baru satu masuk negosiasi. Sebelum membuat proyeksi penjualan, periksa apa yang masih ditunggu dari kedua calon pembeli itu."),
        "email-marketing": t(
            "The draft targets wholesale partners within the product updates list. Check the intersection of the two groups, then use the agenda link to distinguish clicks from this newsletter.",
            "Draf ini menyaring mitra grosir dari daftar pelanggan informasi produk. Tinjau siapa yang memenuhi kedua kriteria, lalu gunakan tautan agenda untuk melacak klik dari kampanye ini."),
        "helpdesk": t(
            "Three tickets are new and two await customers. Assign the three new ones first, then set a follow-up date for the other two so they stay visible.",
            "Tiga tiket baru belum ditangani dan dua tiket menunggu pelanggan. Tetapkan penanggung jawab untuk tiga tiket baru, lalu jadwalkan tindak lanjut bagi dua tiket lainnya."),
        "portal": t(
            "Account access is already a help topic. A customer who cannot sign in can start with the guide and include the steps already tried if a ticket is still needed.",
            "Panduan akses akun tersedia sebelum pelanggan membuka tiket. Jika panduan belum menyelesaikan masalah, pelanggan bisa menyertakan langkah yang sudah dicoba agar petugas langsung melanjutkan pemeriksaan."),
        "surveys": t(
            "The two required answers capture delivery time and a rating. Compare ratings for deliveries of similar duration, then review optional photos to investigate low scores.",
            "Dua jawaban wajib mencatat waktu pengiriman dan nilai layanan. Bandingkan nilai untuk durasi yang sama, lalu periksa foto kemasan yang dilampirkan saat menelusuri nilai rendah."),
        "purchasing": t(
            "Fifty units at Rp48,000 give a subtotal of Rp2.4 million. The order is fully billed. Check the linked receipt before accepting that all 50 units arrived.",
            "Sebanyak 50 unit dengan harga Rp48.000 menghasilkan subtotal Rp2,4 juta. Pesanan sudah ditagih penuh. Buka bukti penerimaan untuk memastikan 50 unit benar-benar tiba."),
        "inventory": t(
            "Follow the rack through 21 movements. One frame and two fastener kits leave stock for production. One finished rack returns to stock before delivery to the customer.",
            "Telusuri alur rak di antara 21 mutasi. Gudang mengeluarkan satu rangka dan dua set pengikat untuk produksi. Satu rak jadi masuk kembali ke stok sebelum dikirim ke pelanggan."),
        "matching": t(
            "The draft matches a purchase for ten units at USD 50 each. Confirm the USD 500 subtotal against the receipt and check who can authorize payment.",
            "Draf tagihan cocok dengan pesanan sepuluh unit seharga USD 50 per unit. Cocokkan subtotal USD 500 dengan bukti penerimaan, kemudian periksa siapa yang berwenang menyetujui pembayaran."),
        "manufacturing": t(
            "The order closed with one rack produced. Posted quantities match the plan for both the frame and the two fastener kits. If the margin looks low, inspect conversion costs next.",
            "Produksi satu rak sudah ditutup. Pemakaian satu rangka dan dua set pengikat sesuai rencana. Bila margin masih rendah, langkah berikutnya adalah memeriksa biaya konversi."),
        "accounting": t(
            "Two debits of Rp70,000 and Rp30,000 balance a single Rp100,000 payable. Check the 70/30 allocation against the cost center agreement before reviewing each department’s spending.",
            "Dua debit Rp70.000 dan Rp30.000 mengimbangi satu utang Rp100.000. Pastikan alokasi 70 banding 30 sesuai kesepakatan pusat biaya sebelum menilai pengeluaran tiap bagian."),
        "financial-reports": t(
            "November income reached USD 56,855.49, yet cost of revenue is zero. Reconcile inventory costs and posting dates before interpreting the reported gross margin.",
            "Pendapatan November mencapai USD 56.855,49, sementara beban pokok pendapatan masih nol. Cocokkan biaya persediaan dan tanggal jurnal sebelum menilai margin kotor."),
        "posting-book": t(
            "This published book uses moving average costs pooled by company and product. A transfer between two warehouses within the same company stays in a single cost pool.",
            "Buku yang sudah terbit ini memakai biaya rata-rata bergerak per perusahaan dan produk. Perpindahan antar gudang dalam perusahaan yang sama tetap memakai satu kelompok biaya."),
        "consolidation": t(
            "Translated revenue of USD 47,075.49 less expenses of USD 36,006.34 leaves USD 11,069.15. The elimination column is zero. Check for unclassified intercompany sales before approving the result.",
            "Pendapatan setelah penjabaran USD 47.075,49 dikurangi beban USD 36.006,34 menghasilkan laba USD 11.069,15. Kolom eliminasi masih nol. Periksa apakah seluruh penjualan antarperusahaan sudah ditandai."),
        "dividends": t(
            "This proposal is still under review. The four holders would receive USD 78,400 after USD 1,600 in deductions. Two different rates produce the same USD 800 deduction on different bases.",
            "Usulan ini masih ditinjau. Empat pemegang saham akan menerima USD 78.400 setelah potongan USD 1.600. Dua tarif berbeda menghasilkan potongan yang sama, masing-masing USD 800, karena dasar perhitungannya berbeda."),
        "pos": t(
            "Opening cash of Rp200,000 plus Rp90,000 in receipts matches the Rp290,000 counted. With no difference to investigate, the next check is the closing journal entry.",
            "Kas awal Rp200.000 ditambah penerimaan Rp90.000 sama dengan hasil hitung Rp290.000. Selisih kas nol, jadi pemeriksaan bisa dilanjutkan ke jurnal penutupan."),
        "restaurants": t(
            "The occupied table has two guests and the available table seats two. The next pair can sit immediately. A larger group needs a different arrangement.",
            "Satu meja terisi dua tamu, satu lagi tersedia untuk dua orang. Dua tamu berikutnya bisa langsung duduk. Rombongan yang lebih besar membutuhkan pengaturan meja berbeda."),
        "recruitment": t(
            "Compare target hires against current staffing across eight positions. Check whether the gap is concentrated in engineering or operations before choosing which vacancy to publish first.",
            "Bandingkan target perekrutan dan jumlah karyawan saat ini untuk delapan posisi. Perhatikan apakah kekurangan tenaga terkonsentrasi di teknik atau operasional sebelum menentukan lowongan prioritas."),
        "expenses": t(
            "The six drafts total USD 778. Employees paid USD 607 and the company covered USD 171. Separate the two before the review to avoid reimbursing company purchases twice.",
            "Enam draf berjumlah USD 778. Karyawan membayar USD 607 dan perusahaan menanggung USD 171. Pisahkan keduanya saat pemeriksaan agar pembelian yang dibayar perusahaan tidak diganti dua kali."),
        "attendance": t(
            "The weekend schedule has fewer shifts and a later start than weekdays. Compare this plan with attendance records before treating a later check-in as an exception.",
            "Jadwal akhir pekan memuat lebih sedikit sif dengan jam mulai lebih siang. Cocokkan rencana ini dengan catatan kehadiran sebelum menandai jam masuk sebagai keterlambatan."),
        "payroll": t(
            "Six calculated payslips total USD 21,300. The April 16–30 contract yields USD 1,600. Check the partial period against the contract before approving the batch.",
            "Total enam slip yang sudah dihitung mencapai USD 21.300. Kontrak 16–30 April menghasilkan USD 1.600. Periksa masa kerja parsial terhadap kontrak sebelum menyetujui penggajian."),
        "projects": t(
            "Both projects have seven open tasks in total and none has an assignee. Start by assigning the overdue task, then agree on a deadline for the requested changes.",
            "Tujuh tugas dari dua proyek masih terbuka dan semuanya belum memiliki penanggung jawab. Tetapkan pemilik tugas yang terlambat terlebih dahulu, lalu sepakati tenggat untuk permintaan perubahan."),
        "approvals": t(
            "The active rule covers destructive actions requested by an agent on any model. Test that a second person must review the request before the action can proceed.",
            "Aturan aktif ini mencakup tindakan destruktif yang diajukan agen pada semua model. Uji apakah orang kedua harus meninjau permintaan sebelum tindakan dapat dijalankan."),
        "documents": t(
            "Nine files span finance, procurement and warehouse operations. To investigate a supplier dispute, start with the agreement and receipt checklist, then consult the approval matrix.",
            "Sembilan berkas tersebar di keuangan, pengadaan, dan gudang. Untuk menelusuri sengketa pemasok, buka kontrak dan daftar periksa penerimaan, lalu rujuk matriks persetujuan anggaran."),
        "ai-assistant": t(
            "Seven of the ten orders are confirmed. The three drafts account for 30% of the count. Exclude them before reporting confirmed demand to the warehouse.",
            "Tujuh dari sepuluh pesanan sudah terkonfirmasi. Tiga draf menyumbang 30% dari jumlah pesanan. Keluarkan draf saat menghitung permintaan pasti untuk gudang."),
        "saved-insight": t(
            "Confirmed orders doubled from two to four in November, then fell to two in December. Check whether December is complete before calling this a reversal.",
            "Pesanan terkonfirmasi naik dari dua menjadi empat pada November, lalu kembali ke dua pada Desember. Sebelum menyimpulkan tren berbalik, periksa apakah data Desember sudah lengkap."),
        "report-designer": t(
            "The catalog contains 12 reports. Invoices and delivery slips belong to different models. Open the delivery slip to change warehouse paperwork without changing the customer invoice.",
            "Katalog memuat 12 laporan. Faktur dan surat jalan memakai model berbeda. Pilih surat jalan saat mengubah dokumen gudang agar format faktur pelanggan tetap terjaga."),
        "ai-configuration": t(
            "At these example rates, 500,000 input tokens plus 250,000 output tokens cost USD 0.2625. The monthly token allowance runs out first, well below the temporary USD 1.50 spending limit.",
            "Dengan tarif contoh ini, biaya 500.000 token masukan dan 250.000 token keluaran adalah USD 0,2625. Kuota token bulanan sudah habis meski biaya masih jauh di bawah batas sementara USD 1,50."),
    }
