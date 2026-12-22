"""What to check in the displayed example, localized alongside the product guide."""
from technical_notes import notes


def observations(t):
    return notes(t) | {
        "sales": t(
            "Of six opportunities, two are at proposal and only one is in negotiation. Before forecasting a close, ask what would move each proposal to the next stage.",
            "Dari enam peluang, dua berada di tahap proposal dan baru satu masuk negosiasi. Sebelum membuat proyeksi penjualan, periksa apa yang masih ditunggu dari kedua calon pembeli itu."),
        "email-marketing": t(
            "The draft links a partner briefing to the January campaign. Open the agenda link and check that clicks are attributed to the newsletter before queuing the mailing.",
            "Draf ini menghubungkan undangan mitra dengan kampanye Januari. Sebelum menjadwalkan pengiriman, pastikan klik tautan agenda tercatat sebagai hasil buletin."),
        "helpdesk": t(
            "The customer requested a replacement. The ticket is still new because no agent covers all the routing tags. Assign an owner before arranging a return.",
            "Pelanggan meminta penggantian barang. Tiket masih baru karena belum ada agen yang memenuhi semua kriteria penugasan. Tetapkan penanggung jawab sebelum memproses retur."),
        "portal": t(
            "Account access is already a help topic. A customer who cannot sign in can start with the guide and include the steps already tried if a ticket is still needed.",
            "Panduan akses akun tersedia sebelum pelanggan membuka tiket. Jika panduan belum menyelesaikan masalah, pelanggan bisa menyertakan langkah yang sudah dicoba agar petugas langsung melanjutkan pemeriksaan."),
        "surveys": t(
            "The rating and delivery time are required. Compare ratings for deliveries of similar duration, then review the optional list of items to replace.",
            "Nilai layanan dan lama pengiriman wajib diisi. Bandingkan penilaian untuk durasi yang sama, lalu periksa daftar barang yang perlu diganti jika pelanggan mengisinya."),
        "purchasing": t(
            "Ten shelving units account for USD 700 of the USD 800 request. Negotiate the shelving price first and confirm the paper quantity before placing the order.",
            "Sepuluh rak menyumbang USD 700 dari total permintaan USD 800. Negosiasikan harga rak terlebih dahulu dan periksa jumlah kertas sebelum memesan."),
        "inventory": t(
            "All three transfers are complete. Trace the return to the original delivery before arranging a replacement so the warehouse does not ship twice.",
            "Ketiga transfer sudah selesai. Telusuri retur ke pengiriman awal sebelum menyiapkan penggantian agar gudang tidak mengirim barang dua kali."),
        "matching": t(
            "A receipt is linked to this USD 180 purchase order. Open it and check the quantities received for each type of coffee before approving a vendor bill.",
            "Ada satu penerimaan terkait pesanan pembelian senilai USD 180 ini. Buka penerimaannya dan periksa jumlah setiap jenis kopi yang diterima sebelum menyetujui tagihan pemasok."),
        "manufacturing": t(
            "Each display rack needs one frame and two fastener kits. The recipe is still a draft. Check that the kits are available in pairs before publishing this revision.",
            "Satu rak pajang memerlukan satu rangka dan dua set pengikat. Resep masih berupa draf. Pastikan set pengikat tersedia berpasangan sebelum menerbitkan revisi ini."),
        "accounting": t(
            "The invoice posts USD 15 to receivables and the same amount to sales. Check the customer balance before treating the sale as cash collected.",
            "Faktur mencatat piutang USD 15 dan penjualan dengan nilai yang sama. Periksa saldo pelanggan sebelum mengakui penerimaan kas."),
        "financial-reports": t(
            "Sales of Rp100,000 and expenses of Rp1,000 leave Rp99,000 in net profit. Cost of revenue is zero. Check inventory postings before interpreting the margin.",
            "Penjualan Rp100.000 dan beban Rp1.000 menghasilkan laba bersih Rp99.000. Beban pokok masih nol. Periksa jurnal persediaan sebelum menilai margin."),
        "posting-book": t(
            "The moving average method uses a single cost pool per product and company. Check the opening stock and posting accounts before publishing the book.",
            "Metode rata-rata bergerak memakai satu kelompok biaya per produk dan perusahaan. Periksa stok awal dan akun jurnal sebelum menerbitkan buku."),
        "consolidation": t(
            "Before consolidating, check that this company’s liabilities of Rp1,500 and equity of Rp99,000 match total assets of Rp100,500. Then identify any balances with other group companies.",
            "Sebelum konsolidasi, cocokkan liabilitas Rp1.500 dan ekuitas Rp99.000 dengan total aset Rp100.500. Kemudian identifikasi saldo dengan perusahaan lain dalam grup."),
        "dividends": t(
            "This proposal is still under review. The four holders would receive USD 78,400 after USD 1,600 in deductions. Two different rates produce the same USD 800 deduction on different bases.",
            "Usulan ini masih ditinjau. Empat pemegang saham akan menerima USD 78.400 setelah potongan USD 1.600. Dua tarif berbeda menghasilkan potongan yang sama, masing-masing USD 800, karena dasar perhitungannya berbeda."),
        "pos": t(
            "The Jakarta register shows one sale for Rp100,000 and no refunds today. Match it to the payment method before closing the shift.",
            "Kasir Jakarta mencatat satu penjualan Rp100.000 tanpa pengembalian dana hari ini. Cocokkan dengan metode pembayarannya sebelum menutup sif."),
        "restaurants": t(
            "One table seats four and the other seats six. Seat a group of four at the smaller table to leave space for a larger party.",
            "Satu meja memiliki empat kursi dan meja lainnya enam. Tempatkan empat tamu di meja yang lebih kecil agar meja lainnya tersedia untuk rombongan yang lebih besar."),
        "recruitment": t(
            "Compare target hires against current staffing across eight positions. Check whether the gap is concentrated in engineering or operations before choosing which vacancy to publish first.",
            "Bandingkan target perekrutan dan jumlah karyawan saat ini untuk delapan posisi. Perhatikan apakah kekurangan tenaga terkonsentrasi di teknik atau operasional sebelum menentukan lowongan prioritas."),
        "expenses": t(
            "The six drafts total USD 778. Employees paid USD 607 and the company covered USD 171. Separate the two before the review to avoid reimbursing company purchases twice.",
            "Enam draf berjumlah USD 778. Karyawan membayar USD 607 dan perusahaan menanggung USD 171. Pisahkan keduanya saat pemeriksaan agar pembelian yang dibayar perusahaan tidak diganti dua kali."),
        "attendance": t(
            "Three teams cover Tuesday. Check the handover between the afternoon and night shifts before comparing the roster with attendance records.",
            "Tiga tim bertugas hari Selasa. Periksa serah terima antara sif sore dan malam sebelum mencocokkan jadwal dengan catatan kehadiran."),
        "payroll": t(
            "Six calculated payslips total USD 21,300. The April 16–30 contract yields USD 1,600. Check the partial period against the contract before approving the batch.",
            "Total enam slip yang sudah dihitung mencapai USD 21.300. Kontrak 16–30 April menghasilkan USD 1.600. Periksa masa kerja parsial terhadap kontrak sebelum menyetujui penggajian."),
        "projects": t(
            "Seven tasks are open across two projects. All seven are unassigned and five are overdue. Assign an owner and a new deadline to the overdue work first.",
            "Dua proyek masih memiliki tujuh tugas terbuka. Semuanya belum ditugaskan dan lima sudah terlambat. Dahulukan penetapan penanggung jawab dan tenggat baru untuk kelima tugas tersebut."),
        "approvals": t(
            "The active rule covers destructive actions requested by an agent on any model. Test that a second person must review the request before the action can proceed.",
            "Aturan aktif ini mencakup tindakan destruktif yang diajukan agen pada semua model. Uji apakah orang kedua harus meninjau permintaan sebelum tindakan dapat dijalankan."),
        "documents": t(
            "Nine files span finance, procurement and warehouse operations. To investigate a supplier dispute, start with the agreement and receipt checklist, then consult the approval matrix.",
            "Sembilan berkas tersebar di keuangan, pengadaan, dan gudang. Untuk menelusuri sengketa pemasok, buka kontrak dan daftar periksa penerimaan, lalu rujuk matriks persetujuan anggaran."),
        "ai-assistant": t(
            "Seven of the ten orders are confirmed. The three drafts account for 30% of the count. Exclude them before reporting confirmed demand to the warehouse.",
            "Tujuh dari sepuluh pesanan sudah terkonfirmasi. Tiga draf menyumbang 30% dari jumlah pesanan. Keluarkan draf saat menghitung permintaan pasti untuk gudang."),
        "report-designer": t(
            "The catalog contains 12 reports. Invoices and delivery slips belong to different models. Open the delivery slip to change warehouse paperwork without changing the customer invoice.",
            "Katalog memuat 12 laporan. Faktur dan surat jalan memakai model berbeda. Pilih surat jalan saat mengubah dokumen gudang agar format faktur pelanggan tetap terjaga."),
        "ai-configuration": t(
            "At these example rates, 500,000 input tokens plus 250,000 output tokens cost USD 0.2625. The monthly token allowance runs out first, well below the temporary USD 1.50 spending limit.",
            "Dengan tarif contoh ini, biaya 500.000 token masukan dan 250.000 token keluaran adalah USD 0,2625. Kuota token bulanan sudah habis meski biaya masih jauh di bawah batas sementara USD 1,50."),
    }
