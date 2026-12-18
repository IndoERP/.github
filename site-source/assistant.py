"""Static, bilingual product walkthrough. Only rounded, rebased indices are public."""


def assistant(lang):
    def tr(id_text, en_text):
        return id_text if lang == "id" else en_text

    months = tr("Jan Feb Mar Apr Mei Jun Jul Agu Sep Okt Nov", "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov").split()
    values = (460, 70, 70, 70, 90, 100, 140, 80, 100, 200, 110)
    examples = (
        (0, 11, tr("Bagaimana tren pesanan kita selama 2026?", "How did orders change in 2026?"),
         tr("Tren pesanan penjualan", "Sales order trends"),
         tr("Indeks pesanan mencapai 460 pada Januari. Puncak berikutnya terjadi pada Oktober, dengan indeks 200.",
            "The order index peaked at 460 in January. October was the next strongest month, at 200."),
         tr("Puncak Januari", "January peak"), "460"),
        (1, 11, tr("Keluarkan Januari. Kapan penjualan pulih?", "Exclude January. When did orders recover?"),
         tr("Pemulihan setelah Januari", "Recovery after January"),
         tr("Indeks bertahan di 70 hingga April, lalu naik tiga bulan berturut-turut hingga mencapai 140 pada Juli.",
            "The index held at 70 through April, then climbed for three consecutive months to 140 in July."),
         tr("April ke Juli", "April to July"), "+100%"),
        (8, 11, tr("Bandingkan tiga bulan terakhir dalam tabel.", "Compare the last three months in a table."),
         tr("Perbandingan tiga bulan", "Three-month comparison"),
         tr("Indeks Oktober dua kali lipat September. Setelah turun 45% pada November, indeks masih 10% di atas September.",
            "The October index doubled from September. After a 45% fall in November, it was still 10% above September."),
         tr("Oktober ke November", "October to November"), "−45%"),
    )
    modes = (("line", tr("Garis", "Line")), ("bar", tr("Batang", "Bars")), ("table", tr("Tabel", "Table")))
    axis = tr("Indeks pesanan", "Order index")
    period = tr("Bulan", "Month")
    change = tr("Perubahan bulanan", "Monthly change")
    labels = tr("Pilih pertanyaan", "Choose a question")
    questions, panels = [], []
    for i, (start, stop, prompt, title, reply, metric, number) in enumerate(examples):
        selected = "true" if i == 0 else "false"
        hidden = "" if i == 0 else "hidden"
        questions.append(f'<button type="button" disabled aria-pressed="{selected}" aria-controls="answer-{i}">'
                         f'<span aria-hidden="true">0{i+1}</span>{prompt}</button>')
        rows, coords, dots, bars, names = [], [], [], [], []
        series = values[start:stop]
        for j, val in enumerate(series):
            name = months[start+j]
            x, y = round((j+.5)*600/len(series), 1), round(174-val*146/max(series), 1)
            coords.append(f"{x},{y}")
            dots.append(f'<circle cx="{x}" cy="{y}" r="4.6"/>')
            bars.append(f'<rect x="{x-13}" y="{y}" width="26" height="{round(175-y,1)}" rx="3"/>')
            names.append(f'<text x="{x}" y="{y-12}">{val}</text><text x="{x}" y="200">{name}</text>')
            delta = "—" if j == 0 else f"{(val/series[j-1]-1)*100:+.1f}%".replace("+0.0%", "0%")
            if lang == "id":
                delta = delta.replace(".", ",")
            rows.append(f'<tr><th scope="row">{name}</th><td>{val}</td><td>{delta}</td></tr>')
        view = "table" if i == 2 else "line"
        buttons = "".join(f'<button type="button" data-plot="{key}" aria-pressed="{str(key == view).lower()}">{label}</button>'
                          for key, label in modes)
        description = ", ".join(f"{m} {n}" for m, n in zip(months[start:stop], series))
        panels.append(f"""
        <article id="answer-{i}" class="a-report" data-mode="{view}" {hidden}>
          <div class="a-title"><div><h3>{title}</h3><span>{months[start]} – {months[stop-1]} 2026</span></div>
          <div class="a-metric">{metric}<strong>{number}</strong></div></div>
          <div class="a-controls"><b>{axis}</b><div role="group" aria-label="{tr('Tampilan', 'View')}">{buttons}</div></div>
          <div class="a-plot">
            <svg viewBox="0 0 600 212" role="img" aria-label="{axis}. {description}">
              <path d="M0 31H600M0 79H600M0 127H600M0 175H600" stroke="#dce7e6"/>
              <g class="a-bars">{''.join(bars)}</g>
              <g class="a-line"><polyline fill="none" points="{' '.join(coords)}"/>{''.join(dots)}</g>
              {''.join(names)}
            </svg>
            <table><thead><tr><th>{period}</th><th>{axis}</th><th>{change}</th></tr></thead>
              <tbody>{''.join(rows)}</tbody></table>
          </div>
          <p class="a-reply">{reply}</p>
        </article>""")
    return f"""
    <section id="assistant" class="a-section pad" aria-labelledby="a-heading">
      <div class="wrap">
        <div class="a-intro">
          <div><p class="a-kicker">AI Assistant &amp; Canvas</p>
            <h2 id="a-heading">{tr("Tanya di chat. Analisis di Canvas.", "Ask in chat. Explore in Canvas.")}</h2></div>
          <p>{tr("Ajukan pertanyaan bisnis dalam bahasa sehari-hari. Asisten menyusun metrik, grafik, dan tabel sesuai permintaan. Ubah periode atau tata letak sambil meninjau hasilnya bersama tim.",
                 "Ask a business question in your own words. The assistant builds a dashboard with the metrics, charts and tables you request. Adjust dates or layout as you review results with your team.")}</p>
        </div>
        <div class="a-workspace">
          <div class="a-chat"><h3>{tr("Coba demo interaktif", "Try the interactive demo")}</h3>
            <div role="group" aria-label="{labels}" class="a-questions">{''.join(questions)}</div>
            <p>{tr("Simulasi dengan indeks yang dibulatkan. Juni 2026 = 100. Perusahaan fiktif.", "Simulation using rounded indices. June 2026 = 100. Fictional company.")}</p>
          </div>
          <div class="a-canvas">
            <div class="a-strip"><span><svg width="18" height="18" aria-hidden="true" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="2" y="2" width="16" height="16" rx="2"/><path d="M8 2v16m0-9h10"/></svg> Canvas</span>PT Contoh Niaga</div>
            <div aria-live="polite" aria-atomic="true">{''.join(panels)}</div>
          </div>
        </div>
        <a class="a-more" href="/{lang}/ai-assistant/">{tr("Panduan Asisten AI dan Canvas", "Guide to AI Assistant and Canvas")} <span aria-hidden="true">→</span></a>
        <div class="a-notes">
          <p><strong>{tr("Buka kembali dari riwayat", "Return to your dashboard")}</strong>{tr("Judul, susunan panel, dan jenis grafik tetap sama. Angka dibaca ulang sesuai hak akses saat ini.",
            "Reopen a conversation with its dashboard title, panel layout and chart choices intact. Figures refresh under current permissions.")}</p>
          <p><strong>Saved Insights</strong>{tr("Simpan analisis untuk rapat berikutnya. Saat dibagikan, setiap anggota tim melihat data sesuai izin masing-masing.",
            "Save an analysis for your next meeting. Share it with colleagues who each see the data their own permissions allow.")}</p>
          <p><strong>{tr("Persetujuan bisnis", "Business approvals")}</strong>{tr("Jalankan tindakan yang tersedia di aplikasi melalui asisten. Hak akses dan aturan persetujuan tiap perusahaan tetap berlaku.",
            "Use the assistant to initiate actions that your apps make available. Each company’s permissions and approval rules still apply.")}</p>
        </div>
      </div>
    </section>"""
