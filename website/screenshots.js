// Change only the ERP screenshots. Keep each link usable without the viewer.
(() => {
  const dialog = one("dialog");
  const zoom = one(".zoom", dialog);
  const key = "erfora.screenshot-mode";
  const system = matchMedia("(prefers-color-scheme: dark)");
  // The next source has the same viewport condition without the OS theme.
  const darkSources = all('source[media*="prefers-color-scheme"]');
  let choice;
  try {
    const saved = localStorage.getItem(key);
    if (saved === "dark" || saved === "light") choice = saved;
  } catch {
    // Storage can be blocked. The controls still work for this page.
  }

  function update() {
    const mode = choice || (system.matches ? "dark" : "light");
    all(".shot-mode [data-mode]").forEach(button => {
      button.setAttribute("aria-pressed", String(button.dataset.mode === mode));
    });
    if (choice) {
      darkSources.forEach(source => {
        source.media = choice === "dark" ? (source.nextElementSibling.media || "all") : "not all";
      });
    }
    all("picture [data-dark]").forEach(image => {
      const attr = image.tagName === "SOURCE" ? "srcset" : "src";
      image.dataset.light ??= image.getAttribute(attr);
      const url = image.dataset[mode];
      if (image.getAttribute(attr) !== url) image.setAttribute(attr, url);
      const link = image.closest("a");
      if (link && attr === "src") link.setAttribute("href", url);
    });
  }

  all(".shot-mode").forEach(group => {
    group.hidden = dialog.contains(group);
    group.addEventListener("click", event => {
      const button = event.target.closest("[data-mode]");
      if (!button) return;
      choice = button.dataset.mode;
      update();
      try {
        localStorage.setItem(key, choice);
      } catch {
        // A per-page choice is sufficient in private browsing.
      }
    });
  });
  system.addEventListener("change", update);
  update();

  if (typeof dialog.showModal !== "function") return;
  all("a.preview, .guide-shot a").forEach(link => link.addEventListener("click", event => {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    const img = one("img", link);
    const copy = (one("picture", link) || img).cloneNode(true);
    all('source[type="image/webp"]', copy).forEach(source => source.remove());
    (one("img", copy) || copy).loading = "eager";
    zoom.replaceChildren(copy);
    one("#shot-title").textContent = one("figcaption strong", link.parentElement)?.textContent || img.alt;
    one(".shot-mode", dialog).hidden = !img.dataset.dark;
    dialog.showModal();
    zoom.scrollTo(0, 0);
  }));
  one(".close-shot", dialog).addEventListener("click", () => dialog.close());
  dialog.addEventListener("click", event => { if (event.target === dialog) dialog.close(); });
  dialog.addEventListener("close", () => zoom.replaceChildren());
})();
