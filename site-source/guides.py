"""Bilingual evaluation guides for the public ERPForAll site."""


def guides(lang):
    if lang == "en":
        return _EN
    if lang == "id":
        return _ID
    raise ValueError(f"Unsupported guide language: {lang!r}")


_EN = {
    "ai-assistant": {
        "title": "Test a sales dashboard in AI Assistant",
        "summary": (
            "Follow five orders from chat to Canvas in ERPForAll. Check the counts, reopen the dashboard "
            "and see which records a colleague can read."
        ),
        "sections": [
            ("Start with a count you can verify", [
                "For a weekly sales review, the team needs to know how many orders have been confirmed. "
                "Use an empty test company with Sales and AI Assistant installed. Ask an administrator to "
                "configure the AI provider, company route and budget, and enable interactive reports.",
                "Create five sample orders. Confirm three, leave one quotation in draft and cancel the last. "
                "Put several products on one order to catch a report that counts lines twice.",
            ]),
            ("Ask once, then check both views", [
                "Try this in chat. “How many sales orders do we have in each status, including draft quotations "
                "and cancellations? Give me a bar chart and a table that share a status filter.”",
                "Open Canvas Studio. If the filter appears, choose Sales Order for confirmed orders. "
                "Both views should show three. Choose Open source records and match the order numbers against Sales. "
                "If you see Partial results, check which groups are missing before quoting a total.",
            ]),
            ("What changes when you reopen the conversation?", [
                "Reset the filter and note the dashboard title and layout. Confirm the draft in Sales, then "
                "reopen the conversation. New read-only dashboards like this one keep their title "
                "and layout. ERPForAll checks access again and reads current records. You should now see "
                "four confirmed orders and five orders overall.",
            ]),
            ("Share the report with a second reader", [
                "When Save insight is available, review the labels and query before saving. An ERP manager "
                "can share the definition with an internal group through Saved Insights. Temporary filter "
                "choices stay out of the definition.",
                "Ask a colleague with narrower access to compare the result with their own Sales list. "
                "Their total can differ from yours. Sharing the dashboard grants no additional record access.",
            ]),
        ],
        "links": [],
    },
    "posting-book": {
        "title": "Compare FIFO and moving average in Posting Book",
        "summary": (
            "Trace two receipts and one delivery through ERPForAll. Compare the cost of goods sold, "
            "value the remaining stock and reconcile the general ledger."
        ),
        "sections": [
            ("Set up two comparable books", [
                "Why can the same stock carry two different values? To isolate the effect "
                "of the costing method, run the same transactions in two empty test companies. Use one "
                "warehouse and one product in each, with no opening balance.",
                "Install Inventory Accounting. In each company, create a Posting Book for the primary "
                "general ledger. Choose Company and product as the cost scope and an effective date before "
                "the first receipt. Select FIFO in one company and moving average in the other.",
            ]),
            ("Check where each amount will land", [
                "Choose the journal and map accounts for inventory, goods received but not yet invoiced, "
                "cost of goods sold and stock differences. Open Preview Posting Accounts for the product. "
                "Check whether a category rule changes the inventory account before publishing each book.",
            ]),
            ("Receive 50 units and deliver 35", [
                "Receive 30 units at IDR 20,000 each, then 20 at IDR 25,000. Deliver 35 units to a "
                "customer after both receipts. Exclude tax, freight and returns from this exercise.",
                "FIFO uses the first 30 units and five from the second receipt. The delivery costs "
                "IDR 725,000. The remaining 15 units are worth IDR 375,000.",
                "Moving average spreads IDR 1,100,000 across 50 units. At IDR 22,000 each, the delivery "
                "costs IDR 770,000 and the closing inventory is worth IDR 330,000.",
            ]),
            ("Reconcile the difference", [
                "Open Inventory to General Ledger at the same cutoff in both companies. The IDR 45,000 "
                "difference in delivery cost should appear in reverse in closing stock. Together, cost "
                "and closing stock should equal IDR 1,100,000 in each book.",
                "If the ledger differs, check Inventory Journal Queue and trace the distribution back to "
                "the delivery. Keep the test companies separate. Switching to or from FIFO currently "
                "requires a zero stock balance.",
            ]),
        ],
        "links": [],
    },
    "portal": {
        "title": "Test customer support and careers in the portal",
        "summary": (
            "Check what customers, support staff and applicants see in ERPForAll Portal. Follow a ticket, "
            "a private note and a vacancy through a staging site."
        ),
        "sections": [
            ("Give each participant a separate view", [
                "Deploy ERPForAll Portal as a separate frontend on the same HTTPS origin as your test ERP. "
                "Enable portal access for one Helpdesk team. Link two test accounts to different customer "
                "contacts and use a separate browser profile for each.",
                "Keep a third window open for the support agent. Customers sign in through ERPForAll. "
                "The agent works in Helpdesk, where the team can see both customer messages and internal notes.",
            ]),
            ("Follow a delivery question", [
                "As the first customer, open a ticket asking whether a Friday delivery can move to Monday. "
                "Reply with a fictional delivery slip. Have the agent check the file, write an internal "
                "note about staffing and send a separate customer reply confirming the new date.",
                "Reopen the ticket as the first customer. The new date should be visible and the staffing "
                "note should remain private. Check the attachment with a contact allowed to download it.",
            ]),
            ("Can another customer see the conversation?", [
                "Restrict the ticket to the first contact. Open the ticket link in the second customer's "
                "browser. That account should see neither the conversation nor its attachment. Check the "
                "ticket's Portal access settings if the result differs.",
            ]),
            ("Test recruitment in two steps", [
                "With Recruitment and the careers gateway connected, publish one sample vacancy and keep "
                "another in draft. As a visitor, check that only the published position appears. If the "
                "draft is visible, check its publication status and the company selected for the gateway.",
                "Application intake requires separate setup. If enabled, submit a fictional CV while the "
                "position is still open. Ask a recruiter to verify that the right company and vacancy "
                "received one application with the file attached. Finally, close the position and check that "
                "the old link no longer opens it.",
            ]),
        ],
        "links": [],
    },
    "accounting": {
        "title": "Track an invoice paid in two instalments",
        "summary": (
            "Record a partial customer payment in ERPForAll Accounting. Follow the outstanding balance "
            "from the invoice to the partner ledger and final settlement."
        ),
        "sections": [
            ("Give the customer one open invoice", [
                "A customer pays part of an invoice on Friday and promises the balance next week. What "
                "should the collections team ask for on Monday? In a test company using rupiah, create "
                "a customer with no previous transactions and select a bank journal for the exercise.",
                "In Accounting, open Customers and then Invoices. Create an invoice for two service units "
                "at IDR 600,000 each. Leave tax and discounts out of this example. Save and confirm the "
                "invoice. Record its number and check that Amount Due is IDR 1,200,000.",
            ]),
            ("Keep the shortfall open", [
                "Choose Register Payment and enter IDR 450,000 in the bank journal. Select Keep open for "
                "the difference and create the payment. The invoice total should stay at IDR 1,200,000 "
                "while Amount Due falls to IDR 750,000.",
                "Open Partner Ledger for the same company and customer. Include both dates in the period. "
                "Match the invoice and the first payment to the running balance. The collections team "
                "should now follow up on IDR 750,000.",
            ]),
            ("Verify the second payment", [
                "Return to the invoice and register the remaining IDR 750,000. Check for a paid invoice, "
                "a zero balance and two linked payments. Ask a colleague to trace both payments from the "
                "customer ledger. If a balance remains, check the payment dates and customer before "
                "recording another payment. Reconcile the bank statement separately.",
            ]),
        ],
        "links": [],
    },
    "financial-reports": {
        "title": "Trace a monthly expense increase to its source",
        "summary": (
            "Compare two months in ERPForAll financial reports, open the journal items behind an expense "
            "and check that the exported figures match your review."
        ),
        "sections": [
            ("Build a comparison with a known difference", [
                "The operations manager wants to know why maintenance costs rose in April. In a test "
                "company, use an empty maintenance expense account. Post one expense for IDR 800,000 "
                "in March and another for IDR 1,000,000 in April. Leave a second April expense of "
                "IDR 300,000 in draft.",
                "Open Profit and Loss for April and compare it with the previous period. Check the dates "
                "on both columns. Expand operating expenses and locate maintenance. The increase should "
                "be IDR 200,000, or 25 percent. Standard statements include posted entries only.",
            ]),
            ("Find the transaction behind the amount", [
                "Select the April figure or choose Records behind on the row. Check the journal item, "
                "posting date and source reference. Return through the breadcrumb trail and verify that "
                "the comparison and expanded account remain in place.",
                "Ask an authorized accountant to post the draft in the test company. Refresh the report. "
                "The April figure should reach IDR 1,300,000 and the difference should rise to IDR 500,000.",
            ]),
            ("Check the review copy", [
                "Expand the sections the reviewer needs and use Show more for additional rows. Export a "
                "PDF for the meeting and an XLSX file for analysis. Compare the company, dates, visible "
                "detail and maintenance totals with the screen. For a group with different functional "
                "currencies, prepare a consolidation run before comparing companies.",
            ]),
        ],
        "links": [],
    },
    "consolidation": {
        "title": "Reconcile a sale within a group of companies",
        "summary": (
            "Test ERPForAll consolidation with a service invoice between a parent and subsidiary. "
            "Trace the matching balances, eliminations and group result."
        ),
        "sections": [
            ("Set the reporting boundary", [
                "A parent company bills its wholly owned subsidiary for maintenance. Both companies "
                "need the invoice in their own books. How much revenue should this sale contribute "
                "to the group?",
                "Enable Group Consolidation in a test environment. Give the reviewer access to both "
                "companies. Use rupiah for both ledgers and the group reporting currency. Add the parent "
                "and subsidiary to a consolidation group and use full consolidation with 100 percent ownership.",
            ]),
            ("Connect both sides of the transaction", [
                "Link each trading partner contact to the group company it represents. Use Bootstrap Group "
                "FS Chart and verify how local receivables, payables, service revenue and maintenance "
                "expenses map to group statement lines.",
                "Post a service invoice for IDR 2,400,000 at the parent and a matching vendor bill at "
                "the subsidiary. Use the same period, leave both unpaid and exclude tax for this exercise.",
            ]),
            ("Check the group result", [
                "Run consolidation for that period. In the IC Reconciliation Matrix, compare the two "
                "companies. The receivable and payable should match. Inspect the elimination lines in the "
                "consolidation ledger and unfold the corresponding rows in consolidated profit and loss.",
                "The internal sale should contribute zero group revenue and zero group expense after "
                "elimination. If an amount remains, compare posting dates, trading partner links and "
                "account mappings. Check that group assets equal liabilities plus equity before locking the run.",
            ]),
        ],
        "links": [],
    },
    "dividends": {
        "title": "Trace a cash dividend through a holding company",
        "summary": (
            "Test how ERPForAll allocates a cash dividend to direct shareholders, displays indirect "
            "ownership and records the approved resolution in the journal."
        ),
        "sections": [
            ("Who should appear on the payment list?", [
                "In a test company, plan a gross cash dividend of IDR 80 million. A holding company "
                "owns 60 percent of the issuer and an outside investor owns 40 percent. One person "
                "owns a quarter of the holding company. Should the issuer also pay that person?",
                "Install Shareholders & Dividends. In Shareholder Registers, enter the issuer's two "
                "direct holders and link the holding company's contact to its company record. Use zero "
                "withholding for this example. Confirm that the shares total 100 percent before locking "
                "the register. Record the holding company's own shareholders separately.",
            ]),
            ("Compare direct and indirect interests", [
                "Create a resolution with the gross amount, record date, declaration date and payment "
                "due date. Select the journal and equity and liability accounts. Calculate & Submit "
                "uses the latest confirmed register effective on the record date.",
                "The holding company receives a gross entitlement of IDR 48 million and the investor "
                "IDR 32 million. Group Ownership shows the person's indirect interest of IDR 12 million. "
                "The issuer still owes just two direct holders.",
            ]),
            ("Review the entry before settlement", [
                "Ask an Accounting Administrator other than the preparer to approve the resolution. "
                "Post it and check that one entry records IDR 80 million in total dividend liabilities. "
                "A further distribution by "
                "the holding company needs its own resolution.",
                "Finance supplies approved amounts and withholding rates. The workflow covers a single "
                "proportional cash distribution. Bank payments and recipient accounting are separate steps.",
            ]),
        ],
        "links": [],
    },
    "recruitment": {
        "title": "Follow a hire from vacancy to onboarding",
        "summary": (
            "Test the handover from recruiter to interviewer and back in ERPForAll Recruitment. "
            "Check application stages, follow-up dates and the first onboarding task."
        ),
        "sections": [
            ("Open one position and add two applicants", [
                "A warehouse needs a shift supervisor. The recruiter wants to interview one applicant "
                "today and follow up with a second next week. Use a test company and two fictional "
                "applications to see how the team tracks both decisions.",
                "In Recruitment, open Vacancies, select the supervisor position and choose Open Recruitment. "
                "Assign a recruiter and create both applications for that vacancy. You can run the exercise "
                "internally. Publishing a position on a public careers site requires a separate portal connection.",
            ]),
            ("Check the interviewer's queue", [
                "Choose Start Screening on both applications. Give the first one a follow-up date of "
                "today, assign an interviewer and select Move to Interview. Leave the second in screening "
                "with a date next week.",
                "In Applications, filter by the position and select Due Today. Check that only the first "
                "applicant appears. Ask the interviewer to locate that application under My Interviews. "
                "Clear the date filter and group by stage to see both applicants.",
            ]),
            ("Confirm the handover to HR", [
                "Select Make Offer for the first applicant. Once the fictional applicant accepts, choose "
                "Hire and confirm. Open the employee link and look for Complete employee onboarding on "
                "the Onboarding tab. The assigned recruiter should receive the initial task.",
                "Review the owner and due date in Onboarding. Mark the task done and check its status on "
                "the application. Confirm that the second applicant still has a follow-up date.",
            ]),
        ],
        "links": [],
    },
    "expenses": {
        "title": "Check an expense claim and its reimbursement",
        "summary": (
            "Follow a receipt through ERPForAll Expenses. Check who reviews the claim, what Finance "
            "posts and how much the employee is still owed after a partial payment."
        ),
        "sections": [
            ("Start with an employee-paid receipt", [
                "An employee buys office supplies for IDR 360,000. Finance plans to reimburse IDR 200,000 "
                "now and the balance next week. In a test company, link the employee to a user and assign "
                "a line manager. Ask Finance to set up an expense category with a receipt requirement "
                "and a reconcilable employee payable account.",
                "Open My expenses, enter the merchant, date, category, currency and total, then select "
                "the employee as payer. Attach a fictional receipt. Use no recoverable tax in this example.",
            ]),
            ("Check the manager's decision", [
                "Submit the expense. The line manager can find it in Team approvals. Have the manager "
                "return it with a reason, correct the draft and submit it again. After approval, check "
                "Approval history with the claimant.",
                "In Preview journal, Finance should see a debit of IDR 360,000 to office supplies and "
                "an equal credit to the employee payable. Post to Accounting and locate the claim in "
                "Reimbursements due.",
            ]),
            ("Does payment need another review?", [
                "Prepare the first reimbursement for IDR 200,000. If the company requires reimbursement "
                "review, an independent Accounting Manager must approve the payment before posting and "
                "reconciliation. Check that the employee is still owed IDR 160,000 after the first payment.",
                "Settle the balance and verify that the claim has no open amount. For a company-paid "
                "purchase, check the configured clearing account instead.",
            ]),
        ],
        "links": [],
    },
    "attendance": {
        "title": "Check an overnight shift in HR attendance",
        "summary": (
            "Test an overnight shift in ERPForAll Attendance. Review a missing check-out, inspect "
            "correction history and see how employees can retry an interrupted punch."
        ),
        "sections": [
            ("Set a common time zone", [
                "A shift starts at ten on Monday night and finishes at six on Tuesday morning. The "
                "supervisor needs one continuous attendance record. In a test company, link a fictional "
                "active employee to a user. Set the employee and HR reviewer to the same time zone so "
                "they can compare times directly.",
                "ERPForAll stores timestamps in UTC and displays them in each user's selected time zone. "
                "Use a week without a clock change for this eight-hour example.",
            ]),
            ("Recreate the missing record", [
                "As an HR officer, open Attendance Records and choose Add Missing Attendance. Enter "
                "Monday at 22:00 through Tuesday at 06:00 and record why the interval was missing. "
                "Try adding another interval starting at 05:30 on Tuesday. The overlap should prevent it.",
                "If the employee checked in but forgot to check out, find the open shift and use Correct "
                "attendance to add the end time. Each employee can have only one open shift.",
            ]),
            ("Review what changed", [
                "Correct the end time to 06:15 and enter a reason. In Correction History, verify the "
                "previous and revised times, who made the change and when. Ask the employee to check "
                "their own record in My Attendance.",
                "For everyday check-ins, a dropped connection can leave the result uncertain. Use Retry "
                "check-in or Retry check-out in the same browser tab to resolve the original request.",
            ]),
        ],
        "links": [],
    },
    "payroll": {
        "title": "Verify a first payslip for a partial month",
        "summary": (
            "Calculate a sample mid-month hire in ERPForAll Payroll. Check prorated wages, review "
            "the source of each line and see what changes after approval."
        ),
        "sections": [
            ("Make the first calculation easy to check", [
                "A fictional employee starts on 16 April. Their monthly wage is IDR 9,000,000. In a "
                "test company, create an active contract from that date and assign a salary structure "
                "with a single wage rule. Leave allowances and deductions out so the team can isolate "
                "the effect of the start date.",
                "Have a Payroll Officer create a regular batch covering 1 through 30 April. The contract "
                "covers 15 of the month's 30 calendar days, including 16 April. The wage line should "
                "therefore show IDR 4,500,000.",
            ]),
            ("Explain the figure before approving", [
                "Choose Compute payslips. Open the slip and inspect the contract, inputs and calculation "
                "saved for the wage line. If calculation stops, check for open attendance or overlapping "
                "eligible contracts. A batch restricted to a salary structure only includes matching contracts.",
                "Before approval, return the batch to draft if the start date needs correction. Recalculate "
                "and have a Payroll Manager compare the result with the expected amount.",
            ]),
            ("Check what each role can do next", [
                "Approve the batch and ask the employee to open My Payslips. Approval freezes the result. "
                "Later corrections belong in an adjustment batch.",
                "To test journal posting, install the payroll accounting integration and assign a Payroll "
                "Accountant. Verify the journal and rule mappings, then trace the posted entry back to "
                "the batch. Local payroll rules and payment files require separate setup.",
            ]),
        ],
        "links": [],
    },
    "report-designer": {
        "title": "Design and test a multipage quotation",
        "summary": (
            "Build a quotation in ERPForAll Report Designer. Check page breaks, preview long product "
            "descriptions and publish a layout for one company's Print menu."
        ),
        "sections": [
            ("Choose the right starting point", [
                "A sales team needs a short quotation for repeat orders and a detailed version for projects. "
                "Install Sales and Report Designer, select the test company and give the author the Report "
                "Designer role.",
                "Choose New layout and select Quotation to add a separate print option. Editing an installed "
                "report affects its existing Print entry. Choose A4 portrait and prepare two sample quotations, "
                "one with a single item and another long enough to fill several pages.",
            ]),
            ("Plan for the longest description", [
                "Add the quotation number and customer fields from Data. Connect the detail table to the "
                "order lines. Set column widths for description, quantity, unit price and amount. A custom "
                "layout supports one detail table with up to ten columns.",
                "Place totals on the last page using Last only. Choose Use record and preview both examples. "
                "Check that headings repeat, each item stays together and the longest text fits. Resolve "
                "highlighted overflow before opening the browser print dialog.",
            ]),
            ("Test publication and recovery", [
                "Save a draft while another salesperson checks the current Print menu. Publish when the "
                "layout is ready, refresh the quotation and print a copy at actual size. Readers still "
                "need permission to see the underlying records and fields.",
                "To restore a previous design, open its revision in History and publish it again. Existing "
                "PDF attachments keep the version used when they were created.",
            ]),
        ],
        "links": [],
    },
}


_ID = {
    "ai-assistant": {
        "title": "Menguji dasbor penjualan di AI Assistant",
        "summary": (
            "Telusuri lima pesanan dari chat ke Canvas ERPForAll. Cocokkan hasilnya dengan data penjualan, "
            "buka riwayat, lalu uji akses rekan satu tim."
        ),
        "sections": [
            ("Siapkan angka pembanding untuk rapat mingguan", [
                "Berapa pesanan yang sudah dikonfirmasi tim penjualan? Untuk menguji jawaban asisten, "
                "siapkan perusahaan uji yang belum memiliki transaksi. Pasang Sales dan AI Assistant. "
                "Minta administrator mengatur penyedia AI, rute dan anggaran perusahaan, serta mengaktifkan "
                "laporan interaktif.",
                "Buat lima pesanan contoh. Konfirmasi tiga, biarkan satu penawaran sebagai draf, lalu "
                "batalkan satu lagi. Masukkan beberapa produk dalam satu pesanan agar mudah mendeteksi "
                "jika asisten keliru menghitung baris produk.",
            ]),
            ("Bandingkan grafik dan tabel", [
                "Coba tanyakan lewat chat. “Ada berapa pesanan penjualan di tiap status? Sertakan penawaran "
                "yang masih draf dan pesanan yang dibatalkan. Buat grafik batang dan tabel dengan satu "
                "filter status untuk keduanya.”",
                "Buka Canvas Studio. Jika filter tersedia, pilih Sales Order untuk pesanan terkonfirmasi. "
                "Grafik dan tabel seharusnya menunjukkan tiga pesanan. Pilih Open source records dan cocokkan "
                "nomornya dengan daftar di Sales. Jika muncul Partial results, periksa kelompok yang belum "
                "tampil sebelum mengutip totalnya.",
            ]),
            ("Apa yang berubah saat riwayat dibuka?", [
                "Atur ulang filter, lalu catat judul dan tata letak dasbor. Konfirmasi penawaran yang "
                "masih draf di Sales. Buka kembali percakapan dari riwayat.",
                "Untuk dasbor baru yang hanya membaca data seperti contoh ini, judul dan tata letak tetap "
                "sama. ERPForAll memeriksa kembali hak akses dan membaca data terkini. Kini seharusnya ada "
                "empat pesanan terkonfirmasi dari total lima pesanan.",
            ]),
            ("Coba dengan hak akses yang lebih terbatas", [
                "Jika tersedia, pilih Save insight dan periksa label serta kueri sebelum menyimpan. Manajer "
                "ERP dapat membagikan definisi laporan kepada grup internal lewat Saved Insights. Pilihan "
                "filter sementara tidak ikut tersimpan.",
                "Minta rekan dengan akses lebih terbatas mencocokkan hasilnya dengan daftar Sales miliknya. "
                "Jumlahnya bisa berbeda karena berbagi dasbor tidak menambah hak akses atas pesanan.",
            ]),
        ],
        "links": [],
    },
    "posting-book": {
        "title": "Uji FIFO dan rata-rata bergerak di Posting Book",
        "summary": (
            "Ikuti dua penerimaan dan satu pengiriman di ERPForAll. Hitung harga pokok penjualan serta "
            "nilai stok akhir, lalu cocokkan dengan buku besar."
        ),
        "sections": [
            ("Buat dua perusahaan uji", [
                "Mengapa nilai persediaan bisa berbeda padahal jumlah barangnya sama? Gunakan dua "
                "perusahaan uji agar hanya metode biaya yang berbeda. Siapkan masing-masing dengan satu "
                "gudang dan satu produk tanpa saldo awal.",
                "Pasang Inventory Accounting. Di setiap perusahaan, buat Posting Book untuk buku besar "
                "utama. Pilih Company and product sebagai lingkup biaya. Tetapkan tanggal berlaku sebelum "
                "penerimaan pertama. Gunakan FIFO di perusahaan pertama dan rata-rata bergerak di perusahaan kedua.",
            ]),
            ("Periksa akun sebelum menerbitkan buku", [
                "Pilih jurnal dan tentukan akun persediaan, barang diterima yang belum ditagih, harga pokok "
                "penjualan serta selisih stok. Buka Preview Posting Accounts untuk produk uji. Periksa apakah "
                "aturan kategori mengubah akun persediaan yang akan digunakan. Setelah sesuai, terbitkan kedua buku.",
            ]),
            ("Terima 50 unit dan kirim 35 unit", [
                "Di tiap perusahaan, terima 30 unit seharga Rp20.000 per unit, lalu 20 unit seharga Rp25.000 "
                "per unit. Setelah kedua penerimaan selesai, kirim 35 unit ke pelanggan. Abaikan pajak, ongkos "
                "angkut dan retur dalam latihan ini.",
                "Dengan FIFO, pengiriman memakai 30 unit dari penerimaan pertama dan lima unit dari penerimaan "
                "kedua. Harga pokok penjualan mencapai Rp725.000. Sisa 15 unit bernilai Rp375.000.",
                "Dengan rata-rata bergerak, total biaya Rp1.100.000 dibagi 50 unit menghasilkan Rp22.000 per "
                "unit. Harga pokok penjualan menjadi Rp770.000 dan nilai persediaan akhir Rp330.000.",
            ]),
            ("Telusuri selisih Rp45.000", [
                "Buka Inventory to General Ledger pada tanggal batas yang sama. Dengan rata-rata bergerak, "
                "harga pokok penjualan lebih tinggi Rp45.000 dan stok akhir lebih rendah Rp45.000. Jika "
                "dijumlahkan, keduanya tetap Rp1.100.000 di tiap buku.",
                "Jika saldo buku besar belum cocok, periksa Inventory Journal Queue dan telusuri distribusi "
                "biaya hingga ke pengiriman asal. Gunakan perusahaan uji terpisah karena perubahan metode "
                "dari atau ke FIFO saat ini mensyaratkan saldo stok nol.",
            ]),
        ],
        "links": [],
    },
    "portal": {
        "title": "Uji layanan pelanggan dan rekrutmen di portal",
        "summary": (
            "Periksa tampilan ERPForAll Portal bagi pelanggan, petugas layanan dan pelamar. Uji akses ke "
            "tiket, catatan internal dan lowongan di lingkungan uji."
        ),
        "sections": [
            ("Pisahkan sesi pelanggan dan petugas", [
                "Pasang ERPForAll Portal sebagai aplikasi web terpisah pada alamat HTTPS yang sama dengan ERP "
                "uji. Aktifkan akses portal untuk satu tim Helpdesk. Hubungkan dua akun uji ke kontak pelanggan "
                "yang berbeda. Gunakan profil peramban terpisah untuk setiap akun.",
                "Buka jendela ketiga untuk petugas layanan. Pelanggan masuk melalui ERPForAll, sedangkan "
                "petugas bekerja di Helpdesk untuk membaca pesan pelanggan dan mencatat diskusi internal.",
            ]),
            ("Ikuti satu permintaan perubahan jadwal", [
                "Sebagai pelanggan pertama, buat tiket untuk meminta pengiriman hari Jumat dipindah ke Senin. "
                "Balas tiket dengan melampirkan surat jalan fiktif. Minta petugas memeriksa berkas, "
                "menulis catatan internal tentang jadwal tim, lalu mengirim balasan terpisah kepada "
                "pelanggan untuk mengonfirmasi tanggal baru.",
                "Buka kembali tiket sebagai pelanggan pertama. Pastikan tanggal baru terlihat dan catatan "
                "internal tetap tersembunyi. Coba unduh lampiran dengan akun yang memiliki izin unduh.",
            ]),
            ("Apakah pelanggan lain bisa membaca tiket itu?", [
                "Batasi akses tiket hanya untuk kontak pertama. Buka tautan tiket di peramban pelanggan kedua. "
                "Akun kedua seharusnya tidak dapat membaca percakapan atau mengunduh lampiran. Jika hasilnya "
                "berbeda, periksa pengaturan Portal access pada tiket.",
            ]),
            ("Periksa publikasi lowongan dan penerimaan lamaran", [
                "Setelah Recruitment dan gateway karier terhubung, terbitkan satu lowongan contoh dan biarkan "
                "satu lagi sebagai draf. Buka halaman karier sebagai pengunjung. Pastikan hanya posisi yang "
                "sudah terbit yang muncul.",
                "Penerimaan lamaran memerlukan pengaturan tersendiri. Jika sudah aktif, kirim CV fiktif saat "
                "lowongan masih terbuka. Minta perekrut memastikan satu lamaran beserta CV masuk ke perusahaan "
                "dan posisi yang benar. Terakhir, tutup lowongan dan periksa bahwa tautan lama sudah tidak "
                "menampilkan posisi tersebut.",
            ]),
        ],
        "links": [],
    },
    "accounting": {
        "title": "Menelusuri pelunasan faktur dalam dua tahap",
        "summary": (
            "Catat pembayaran sebagian di ERPForAll Accounting. Cocokkan sisa piutang pada faktur dengan "
            "buku besar pelanggan hingga pembayaran terakhir."
        ),
        "sections": [
            ("Siapkan satu faktur pelanggan", [
                "Pelanggan membayar sebagian tagihan pada hari Jumat dan berjanji melunasinya pekan depan. "
                "Berapa yang perlu ditagih tim piutang pada Senin pagi? Gunakan perusahaan uji bermata "
                "uang rupiah. Buat pelanggan tanpa transaksi sebelumnya dan siapkan jurnal bank untuk latihan ini.",
                "Dari Accounting, buka Customers lalu Invoices. Buat faktur untuk dua unit jasa masing-masing "
                "seharga Rp600.000. Abaikan pajak dan diskon dalam contoh ini. Simpan dan konfirmasi faktur. "
                "Catat nomornya lalu periksa bahwa Amount Due menunjukkan Rp1.200.000.",
            ]),
            ("Sisakan piutang yang belum dibayar", [
                "Pilih Register Payment, tentukan jurnal bank dan masukkan Rp450.000. Pilih Keep open untuk "
                "selisihnya, lalu buat pembayaran. Total faktur tetap Rp1.200.000, sedangkan jumlah yang "
                "masih harus dibayar turun menjadi Rp750.000.",
                "Buka Partner Ledger untuk perusahaan dan pelanggan yang sama. Pilih periode yang mencakup "
                "tanggal faktur dan pembayaran pertama. Cocokkan kedua transaksi dengan saldo berjalan. "
                "Tim piutang kini bisa menagih sisa Rp750.000 kepada pelanggan. Sertakan nomor faktur "
                "dan tanggal pembayaran pertama agar pelanggan dapat mencocokkan jumlah tersebut dengan catatannya.",
            ]),
            ("Periksa pelunasan dari dua sisi", [
                "Kembali ke faktur dan catat pembayaran kedua sebesar Rp750.000. Pastikan status faktur "
                "sudah lunas, sisa tagihan nol dan kedua pembayaran terhubung ke faktur tersebut.",
                "Minta rekan menelusuri dua pembayaran dari buku besar pelanggan. Jika masih ada saldo, "
                "periksa tanggal pembayaran dan kontak pelanggan sebelum memasukkan pembayaran lain. "
                "Lakukan rekonsiliasi rekening koran secara terpisah.",
            ]),
        ],
        "links": [],
    },
    "financial-reports": {
        "title": "Menelusuri kenaikan biaya di laporan keuangan",
        "summary": (
            "Bandingkan biaya dua bulan di laporan laba rugi ERPForAll. Buka rincian jurnal di balik "
            "angkanya dan periksa hasil ekspor untuk rapat keuangan."
        ),
        "sections": [
            ("Siapkan pembanding untuk dua bulan", [
                "Manajer operasional ingin tahu penyebab kenaikan biaya pemeliharaan bulan April. Di "
                "perusahaan uji, pilih akun beban pemeliharaan tanpa transaksi lain. Bukukan Rp800.000 "
                "pada Maret dan Rp1.000.000 pada April. Biarkan satu transaksi April senilai Rp300.000 "
                "dalam bentuk draf.",
                "Buka Profit and Loss untuk April dan pilih perbandingan dengan periode sebelumnya. "
                "Periksa tanggal pada kedua kolom. Buka rincian beban operasional dan cari akun "
                "pemeliharaan. Kenaikannya seharusnya Rp200.000 atau 25 persen. Laporan standar hanya "
                "menghitung jurnal yang sudah dibukukan.",
            ]),
            ("Dari angka di laporan ke transaksi asal", [
                "Klik nilai bulan April atau pilih Records behind pada baris akun. Periksa rincian jurnal, "
                "tanggal pembukuan dan referensi dokumen asal. Kembali melalui tautan navigasi di atas "
                "laporan. Pastikan kedua kolom pembanding dan rincian akun tetap terbuka.",
                "Minta akuntan yang berwenang membukukan draf tadi di perusahaan uji. Segarkan laporan. "
                "Biaya April kini seharusnya mencapai Rp1.300.000 dengan kenaikan Rp500.000 dari Maret. "
                "Buka kembali baris akun pemeliharaan. Kali ini seharusnya ada dua transaksi April. "
                "Cocokkan masing-masing nilai dengan referensi dokumen yang dicatat tim akuntansi.",
            ]),
            ("Siapkan bahan rapat yang bisa diperiksa", [
                "Buka rincian yang dibutuhkan peserta rapat. Pilih Show more jika masih ada baris yang "
                "belum dimuat. Ekspor PDF untuk rapat dan XLSX untuk analisis. Cocokkan perusahaan, "
                "periode, rincian dan total biaya dengan tampilan di layar. Untuk grup dengan mata uang "
                "fungsional berbeda, gunakan laporan konsolidasi.",
            ]),
        ],
        "links": [],
    },
    "consolidation": {
        "title": "Menguji eliminasi transaksi antarperusahaan",
        "summary": (
            "Ikuti penjualan jasa dari induk ke anak perusahaan di ERPForAll. Cocokkan piutang, utang "
            "dan hasil eliminasi pada laporan konsolidasi grup."
        ),
        "sections": [
            ("Tentukan perusahaan yang masuk laporan", [
                "Perusahaan induk menagih jasa pemeliharaan kepada anak perusahaan yang dimiliki sepenuhnya. "
                "Keduanya perlu mencatat transaksi di buku masing-masing. Berapa pendapatan dari penjualan "
                "ini yang seharusnya muncul di tingkat grup?",
                "Aktifkan Group Consolidation di lingkungan uji. Berikan akses ke kedua perusahaan bagi "
                "pemeriksa. Gunakan rupiah pada kedua buku besar dan laporan grup. Tambahkan induk dan "
                "anak perusahaan ke grup konsolidasi. Pilih konsolidasi penuh dengan kepemilikan 100 persen.",
            ]),
            ("Hubungkan kedua sisi transaksi", [
                "Tautkan kontak setiap mitra transaksi dengan perusahaan grup yang diwakilinya. Jalankan "
                "Bootstrap Group FS Chart. Periksa pemetaan akun piutang, utang, pendapatan jasa dan "
                "beban pemeliharaan ke masing-masing pos laporan grup.",
                "Di perusahaan induk, bukukan faktur jasa senilai Rp2.400.000. Di anak perusahaan, "
                "bukukan tagihan pemasok dengan nilai yang sama. Gunakan periode yang sama, biarkan "
                "tagihan belum dibayar dan abaikan pajak untuk latihan ini.",
            ]),
            ("Periksa hasil pada tingkat grup", [
                "Jalankan konsolidasi untuk periode tersebut. Buka IC Reconciliation Matrix dan cocokkan "
                "piutang induk dengan utang anak perusahaan. Periksa baris eliminasi di buku besar "
                "konsolidasi, lalu buka rincian pendapatan dan beban pada laporan laba rugi grup.",
                "Setelah eliminasi, transaksi internal ini seharusnya menyumbang nol rupiah pada pendapatan "
                "dan beban grup. Jika ada sisa, periksa tanggal pembukuan, tautan mitra dan pemetaan akun. "
                "Pastikan aset grup sama dengan jumlah liabilitas dan ekuitas sebelum mengunci hasilnya.",
            ]),
        ],
        "links": [],
    },
    "dividends": {
        "title": "Menghitung hak dividen dalam grup perusahaan",
        "summary": (
            "Uji pembagian dividen tunai di ERPForAll. Bedakan hak pemegang saham langsung dan kepemilikan "
            "tidak langsung, lalu periksa jurnal hasil persetujuan."
        ),
        "sections": [
            ("Siapa yang berhak menerima pembayaran?", [
                "Perusahaan uji akan membagikan dividen tunai bruto Rp80 juta. Perusahaan induk memiliki "
                "60 persen saham dan investor luar memiliki 40 persen. Seseorang memegang seperempat saham "
                "induk. Apakah penerbit dividen juga berutang kepada orang tersebut?",
                "Pasang Shareholders & Dividends. Di Shareholder Registers, masukkan dua pemegang saham "
                "langsung penerbit. Tautkan kontak induk ke data perusahaannya. Gunakan tarif pemotongan "
                "nol untuk latihan ini. Pastikan total kepemilikan 100 persen sebelum mengonfirmasi daftar. "
                "Catat pemegang saham induk dalam daftar terpisah.",
            ]),
            ("Bandingkan hak langsung dan tidak langsung", [
                "Buat keputusan dividen dengan nilai bruto, tanggal pencatatan pemegang saham, tanggal "
                "deklarasi dan jatuh tempo. Pilih jurnal, akun ekuitas dan akun utang dividen. Calculate "
                "& Submit menggunakan daftar terkonfirmasi terakhir yang berlaku pada tanggal pencatatan.",
                "Hak bruto induk sebesar Rp48 juta dan hak investor luar Rp32 juta. Group Ownership "
                "menunjukkan kepentingan tidak langsung senilai Rp12 juta bagi pemegang seperempat saham "
                "induk. Penerbit tetap hanya memiliki dua penerima langsung.",
            ]),
            ("Periksa jurnal sebelum pembayaran", [
                "Minta administrator akuntansi yang berbeda dari penyusun keputusan untuk menyetujuinya. "
                "Setelah dibukukan, pastikan satu "
                "jurnal mencatat total utang dividen Rp80 juta. Jika induk ingin membagikan dividen lagi, "
                "induk perlu membuat keputusan tersendiri. Periksa kedua penerima langsung di Posted Dividends.",
                "Tim keuangan menetapkan nilai dan tarif pemotongan yang disetujui. Alur ini mencakup "
                "satu pembagian tunai secara proporsional. Transfer bank dan pembukuan di sisi penerima "
                "dilakukan terpisah.",
            ]),
        ],
        "links": [],
    },
    "recruitment": {
        "title": "Dari pembukaan lowongan ke hari pertama kerja",
        "summary": (
            "Uji alur ERPForAll Recruitment dari seleksi hingga penerimaan karyawan. Periksa jadwal "
            "tindak lanjut, daftar wawancara dan penanggung jawab tugas pertama."
        ),
        "sections": [
            ("Buka satu posisi untuk dua pelamar", [
                "Sebuah gudang membutuhkan pengawas sif. Perekrut ingin mewawancarai satu pelamar hari "
                "ini dan menghubungi pelamar kedua pekan depan. Gunakan perusahaan uji dan dua lamaran "
                "fiktif untuk melihat cara tim memantau kedua proses tersebut.",
                "Di Recruitment, buka Vacancies, pilih posisi pengawas lalu tekan Open Recruitment. "
                "Tentukan perekrut dan buat dua lamaran untuk posisi itu. Latihan ini bisa dilakukan "
                "secara internal. Untuk menayangkan lowongan di situs karier publik, hubungkan portal "
                "karier secara terpisah.",
            ]),
            ("Periksa daftar kerja pewawancara", [
                "Pilih Start Screening untuk kedua lamaran. Pada lamaran pertama, isi tanggal tindak "
                "lanjut hari ini, tentukan pewawancara dan pilih Move to Interview. Biarkan lamaran kedua "
                "dalam tahap seleksi dengan tanggal tindak lanjut pekan depan.",
                "Di Applications, pilih posisi pengawas dan aktifkan filter Due Today. Pastikan hanya "
                "pelamar pertama yang muncul. Minta pewawancara mencari lamaran itu di My Interviews. "
                "Hapus filter tanggal dan kelompokkan lamaran berdasarkan tahap untuk melihat keduanya.",
            ]),
            ("Pastikan ada yang menangani karyawan baru", [
                "Pilih Make Offer pada lamaran pertama. Setelah pelamar fiktif menerima tawaran, pilih "
                "Hire dan konfirmasi. Buka tautan karyawan dan cari tugas Complete employee onboarding "
                "di tab Onboarding. Perekrut yang ditunjuk seharusnya menerima tugas awal ini.",
                "Periksa penanggung jawab dan tenggat di Onboarding. Tandai tugas selesai dan periksa "
                "statusnya pada lamaran. Pastikan jadwal tindak lanjut pelamar kedua masih tercatat "
                "di daftar kerja perekrut.",
            ]),
        ],
        "links": [],
    },
    "expenses": {
        "title": "Menelusuri penggantian biaya karyawan",
        "summary": (
            "Ikuti satu kuitansi di ERPForAll Expenses dari pengajuan hingga penggantian biaya. "
            "Periksa persetujuan, jurnal dan sisa utang setelah pembayaran sebagian."
        ),
        "sections": [
            ("Mulai dari pembelian dengan uang pribadi", [
                "Seorang karyawan membeli perlengkapan kantor seharga Rp360.000. Tim keuangan berencana "
                "mengganti Rp200.000 sekarang dan sisanya pekan depan. Di perusahaan uji, tautkan data "
                "karyawan dengan akun pengguna dan tentukan atasan langsungnya.",
                "Minta tim keuangan menyiapkan kategori biaya yang mewajibkan kuitansi serta akun utang "
                "karyawan yang mendukung rekonsiliasi. Buka My expenses, masukkan nama toko, tanggal, "
                "kategori, mata uang dan total. Pilih karyawan sebagai pembayar dan lampirkan kuitansi "
                "fiktif. Gunakan contoh tanpa pajak masukan.",
            ]),
            ("Periksa keputusan atasan dan jurnal biaya", [
                "Ajukan klaim. Atasan langsung dapat menemukannya di Team approvals. Minta atasan "
                "mengembalikan klaim dengan alasan, lalu perbaiki draf dan ajukan kembali. Setelah "
                "disetujui, periksa riwayat keputusan bersama karyawan melalui Approval history.",
                "Di Preview journal, periksa debit Rp360.000 pada beban perlengkapan kantor dan kredit "
                "dengan nilai yang sama pada utang karyawan. Pilih Post to Accounting, lalu cari klaim "
                "di Reimbursements due.",
            ]),
            ("Apakah pembayaran perlu persetujuan lagi?", [
                "Siapkan penggantian pertama sebesar Rp200.000. Jika perusahaan mewajibkan peninjauan "
                "pembayaran, manajer akuntansi lain harus menyetujui pembayaran sebelum pembukuan dan "
                "rekonsiliasi. Periksa bahwa sisa utang kepada karyawan menjadi Rp160.000 setelah "
                "pembayaran pertama. Minta tim keuangan memeriksa kembali saldo ini di Reimbursements due "
                "sebelum menyiapkan pembayaran kedua pada pekan berikutnya.",
                "Lunasi sisanya dan pastikan saldo klaim sudah nol. Untuk pembelian yang dibayar langsung "
                "oleh perusahaan, periksa akun perantara yang ditetapkan pada kategori biaya.",
            ]),
        ],
        "links": [],
    },
    "attendance": {
        "title": "Menguji pencatatan jam kerja lintas hari",
        "summary": (
            "Uji sif malam di ERPForAll Attendance. Periksa jam pulang yang terlewat, riwayat koreksi "
            "oleh HR dan cara mengulangi pencatatan saat koneksi terputus."
        ),
        "sections": [
            ("Samakan zona waktu saat membandingkan catatan", [
                "Seorang karyawan mulai bekerja Senin pukul sepuluh malam dan selesai Selasa pukul enam "
                "pagi. Pengawas perlu melihat satu catatan kehadiran yang utuh. Di perusahaan uji, "
                "hubungkan karyawan aktif fiktif ke akun pengguna. Pilih zona waktu yang sama untuk "
                "karyawan dan petugas HR agar waktunya mudah dibandingkan.",
                "ERPForAll menyimpan waktu dalam UTC dan menampilkannya sesuai zona waktu masing-masing "
                "pengguna. Untuk contoh delapan jam ini, pilih pekan tanpa perubahan zona waktu.",
            ]),
            ("Catat sif yang terlewat", [
                "Sebagai petugas HR, buka Attendance Records lalu pilih Add Missing Attendance. Isi waktu "
                "mulai Senin pukul 22.00 dan waktu selesai Selasa pukul 06.00. Catat alasannya. Coba "
                "tambahkan sif lain mulai Selasa pukul 05.30. Sistem seharusnya menolak waktu yang "
                "tumpang tindih.",
                "Jika karyawan sudah mencatat jam masuk tetapi lupa mencatat jam pulang, cari sif yang "
                "masih terbuka. Gunakan Correct attendance untuk mengisi jam pulang. Setiap karyawan "
                "hanya dapat memiliki satu sif terbuka.",
            ]),
            ("Baca riwayat koreksi", [
                "Ubah jam pulang menjadi 06.15 dan masukkan alasan. Di Correction History, periksa waktu "
                "sebelum dan sesudah koreksi, nama petugas dan waktu perubahan. Minta karyawan memeriksa "
                "catatannya sendiri lewat My Attendance. Selisih antara jam masuk dan jam pulang kini "
                "delapan jam lima belas menit.",
                "Jika koneksi terputus saat mencatat kehadiran, gunakan Retry check-in atau Retry check-out "
                "di tab peramban yang sama untuk mengetahui hasil permintaan semula.",
            ]),
        ],
        "links": [],
    },
    "payroll": {
        "title": "Memeriksa slip gaji untuk bulan pertama kerja",
        "summary": (
            "Hitung gaji karyawan yang mulai bekerja di tengah bulan dengan ERPForAll Payroll. Periksa "
            "dasar perhitungan dan cara mengoreksi hasil setelah disetujui."
        ),
        "sections": [
            ("Hitung nilai pembanding terlebih dahulu", [
                "Seorang karyawan fiktif mulai bekerja pada 16 April dengan gaji bulanan Rp9.000.000. "
                "Di perusahaan uji, buat kontrak aktif sejak tanggal itu dan pilih struktur gaji dengan "
                "satu aturan upah. Abaikan tunjangan serta potongan agar pengaruh tanggal mulai kerja "
                "mudah diperiksa.",
                "Minta petugas dengan peran Payroll Officer membuat proses penggajian reguler untuk "
                "1 hingga 30 April. Masa kontrak mencakup 15 dari 30 hari kalender, termasuk 16 April. "
                "Nilai pada baris upah seharusnya Rp4.500.000.",
            ]),
            ("Telusuri angka sebelum memberi persetujuan", [
                "Pilih Compute payslips. Buka slip dan periksa kontrak, data masukan serta perhitungan "
                "yang tersimpan pada baris upah. Jika proses berhenti, cari catatan kehadiran yang "
                "masih terbuka atau kontrak yang tumpang tindih. Jika struktur gaji dipilih saat "
                "memulai proses, hanya kontrak dengan struktur itu yang disertakan.",
                "Sebelum disetujui, kembalikan proses ke draf bila tanggal mulai kerja perlu diperbaiki. "
                "Hitung ulang dan minta Payroll Manager mencocokkan hasilnya dengan nilai pembanding.",
            ]),
            ("Periksa akses setelah penggajian disetujui", [
                "Setujui hasil penggajian dan minta karyawan membuka My Payslips. Persetujuan mengunci "
                "hasil. Gunakan proses penyesuaian terpisah jika ada koreksi berikutnya. Bandingkan "
                "slip awal dan penyesuaian agar dasar koreksinya dapat ditelusuri.",
                "Untuk menguji pembukuan, pasang integrasi akuntansi penggajian dan tunjuk Payroll Accountant. "
                "Periksa jurnal serta pemetaan akun tiap aturan, lalu telusuri jurnal yang dibukukan ke "
                "proses penggajian asal. Aturan lokal dan berkas pembayaran memerlukan pengaturan tersendiri.",
            ]),
        ],
        "links": [],
    },
    "report-designer": {
        "title": "Merancang penawaran di Report Designer",
        "summary": (
            "Buat penawaran di ERPForAll Report Designer. Uji deskripsi produk yang panjang, periksa "
            "pergantian halaman dan terbitkan desain pada menu cetak perusahaan."
        ),
        "sections": [
            ("Pilih cara membuat desain", [
                "Tim penjualan membutuhkan penawaran singkat untuk pesanan rutin dan versi terperinci "
                "untuk proyek. Pasang Sales dan Report Designer, pilih perusahaan uji, lalu berikan "
                "peran Report Designer kepada penyusun dokumen.",
                "Pilih New layout lalu Quotation untuk menambahkan pilihan cetak terpisah. Jika Anda "
                "menyunting laporan terpasang, perubahan akan berlaku pada pilihan cetak yang sudah ada. "
                "Gunakan kertas A4 tegak. Siapkan dua penawaran contoh, satu dengan satu produk dan "
                "satu lagi sepanjang beberapa halaman.",
            ]),
            ("Uji deskripsi produk terpanjang", [
                "Ambil nomor penawaran dan data pelanggan dari panel Data. Hubungkan tabel rincian "
                "dengan baris pesanan. Atur lebar kolom deskripsi, jumlah barang, harga satuan dan "
                "nilai. Satu desain khusus mendukung satu tabel rincian hingga sepuluh kolom.",
                "Gunakan Last only agar total muncul di halaman terakhir. Pilih Use record dan buka "
                "pratinjau kedua contoh. Pastikan judul kolom berulang, setiap baris tetap utuh dan "
                "deskripsi terpanjang terbaca. Perbaiki bagian yang ditandai melampaui batas sebelum mencetak.",
            ]),
            ("Terbitkan dan uji pemulihan versi", [
                "Simpan draf sambil meminta rekan memeriksa menu Print saat ini. Setelah desain siap, "
                "terbitkan, muat ulang formulir penawaran dan cetak satu salinan dengan ukuran asli. "
                "Pengguna tetap memerlukan izin membaca dokumen dan data yang dicetak.",
                "Untuk mengembalikan desain lama, buka revisinya melalui History dan terbitkan kembali. "
                "Lampiran PDF yang sudah ada tetap memakai versi saat berkas dibuat.",
            ]),
        ],
        "links": [],
    },
}
