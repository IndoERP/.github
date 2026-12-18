// A local teaching example. State lasts until the visitor resets or reloads.
(() => {
  const root = document.querySelector(".x-example");
  const en = document.documentElement.lang === "en";
  const t = (english, indonesian) => en ? english : indonesian;
  const quotes = [...root.querySelectorAll(".x-quotes input")];
  const original = quotes.filter(q => q.defaultChecked);
  const heading = root.querySelector(".x-review h3");
  const message = root.querySelector(".x-review p");
  const change = root.querySelector(".x-change");
  const simulate = change.querySelector("input");
  const next = root.querySelector("#x-next");
  const back = root.querySelector("#x-back");
  const restart = root.querySelector(".x-reset");
  const choice = root.querySelector("#x-choice");
  const amount = root.querySelector("#x-value");
  const format = new Intl.NumberFormat(en ? "en" : "id");
  const tasks = new Set();
  let state = "select";
  let accepted = null;

  function render() {
    const selected = quotes.filter(q => q.checked);
    const n = selected.length;
    const list = selected.map(q => q.value).join(", ");
    const first = selected[0]?.value;
    amount.parentElement.hidden = !n;
    const value = selected.reduce((sum, q) => sum + Number(q.dataset.amount), 0);
    amount.textContent = (en ? "IDR " : "Rp") + format.format(value);
    choice.textContent = list || t("None", "Belum ada");
    for (const q of quotes) {
      q.disabled = state !== "select" || q === accepted;
      const badge = q.closest("label").querySelector(".x-state");
      badge.hidden = q !== accepted && !tasks.has(q);
      badge.textContent = q === accepted ? t("Order placed", "Jadi pesanan") : t("Task created", "Tugas tercatat");
    }
    change.hidden = state !== "preview" || accepted !== null;
    back.hidden = state !== "preview" && !(state === "changed" && n > 0);
    next.disabled = false;
    if (state === "select") {
      heading.textContent = n ? t("Start with ", "Dahulukan ") + first : t("Choose a quote", "Pilih penawaran");
      message.textContent = n
        ? t("This is the first quote due in your selection. Check the proposed reminders before creating any tasks.",
            "Batas waktu penawaran ini paling dekat dalam pilihan Anda. Periksa usulan pengingat sebelum membuat tugas.")
        : t("Select at least one quote to see the proposed tasks.", "Pilih setidaknya satu penawaran untuk melihat usulan tugas.");
      next.textContent = t("Preview tasks", "Pratinjau tugas");
      next.disabled = n === 0;
    } else if (state === "preview") {
      heading.textContent = t("Review your reminders", "Periksa usulan pengingat");
      message.textContent = t("Schedule one internal task for yourself today for each selected quote.",
                              "Anda akan mendapat satu tugas internal untuk setiap penawaran terpilih. Semua tugas dijadwalkan hari ini.");
      change.querySelector("span").textContent = t(
        "Simulate the customer accepting " + first + " before confirmation.",
        "Simulasikan pelanggan menerima " + first + " sebelum konfirmasi.");
      next.textContent = t("Confirm " + n + (n === 1 ? " task" : " tasks"), "Konfirmasi " + n + " tugas");
    } else if (state === "changed") {
      heading.textContent = t("The selection has changed", "Pilihan Anda berubah");
      message.textContent = accepted.value + t(" became an order. No tasks were created. ", " sudah menjadi pesanan. Belum ada tugas yang dibuat. ")
        + (n ? t("Review the remaining quotes before confirming.", "Tinjau sisa pilihan sebelum mengonfirmasi.")
             : t("Choose another quote.", "Pilih penawaran lain."));
      next.textContent = n ? t("Confirm " + n + (n === 1 ? " task" : " tasks"), "Konfirmasi " + n + " tugas")
                           : t("Choose again", "Pilih kembali");
    } else {
      heading.textContent = state === "done" ? t("Follow-up scheduled", "Tindak lanjut terjadwal")
                                             : t("No duplicate tasks", "Tidak ada tugas ganda");
      message.textContent = t(
        "The list shows " + tasks.size + (tasks.size === 1 ? " task. " : " tasks. ") + "Record the outcome of each follow-up separately.",
        "Daftar memuat " + tasks.size + " tugas. Hasil setiap tindak lanjut masih perlu dicatat.");
      next.textContent = state === "done" ? t("Try confirming again", "Coba konfirmasi lagi") : restart.textContent.trim();
    }
  }

  function select(reset) {
    state = "select";
    if (reset) {
      accepted = null;
      simulate.checked = true;
      tasks.clear();
      for (const q of quotes) q.checked = original.includes(q);
    }
    render();
    quotes.find(q => !q.disabled).focus();
  }

  for (const q of quotes) q.addEventListener("change", render);
  next.addEventListener("click", () => {
    if (state === "select") {
      state = "preview";
    } else if (state === "preview" && simulate.checked && !accepted) {
      accepted = quotes.find(q => q.checked);
      accepted.checked = false;
      state = "changed";
    } else if (state === "changed" && !quotes.some(q => q.checked)) {
      select(false);
      return;
    } else if (state === "repeat") {
      select(true);
      return;
    } else {
      const before = tasks.size;
      for (const q of quotes) if (q.checked && q !== accepted) tasks.add(q);
      state = tasks.size === before ? "repeat" : "done";
    }
    render();
    if (!change.hidden) simulate.focus({preventScroll: true});
  });
  back.addEventListener("click", () => select(false));
  restart.addEventListener("click", () => select(true));
  restart.hidden = choice.parentElement.hidden = next.parentElement.hidden = false;
  render();
})();
