// Local interactions only. Without JS all examples, guides and screenshots remain available.
const one = (selector, parent = document) => parent.querySelector(selector);
const all = (selector, parent = document) => [...parent.querySelectorAll(selector)];

const menu = one(".menu");
const nav = one("#navigation");
function showMenu(open) {
  nav.classList.toggle("open", open);
  menu.setAttribute("aria-expanded", String(open));
}
menu.hidden = false;
menu.addEventListener("click", () => showMenu(!nav.classList.contains("open")));
document.addEventListener("keydown", event => {
  if (event.key === "Escape" && nav.classList.contains("open")) {
    showMenu(false);
    menu.focus();
  }
});
document.addEventListener("click", event => {
  if (!menu.contains(event.target)) showMenu(false);
});

const markers = all("[data-zone]");
const steps = all("[data-step]");
function showStep(key) {
  markers.forEach(link => link.setAttribute("aria-pressed", String(link.dataset.zone === key)));
  steps.forEach(text => text.hidden = text.dataset.step !== key);
}
markers.forEach(link => {
  link.setAttribute("role","button");
  link.addEventListener("click", event => {
    event.preventDefault();
    showStep(link.dataset.zone);
  });
  link.addEventListener("keydown", event => {
    if (event.key === " ") {
      event.preventDefault();
      link.click();
    }
  });
});
showStep(markers[0].dataset.zone);

const selector = one(".selector");
const screens = all(".screen");
const choices = all("[data-screen]");
function chooseScreen(id, center) {
  const current = screens.findIndex(screen => screen.id === id);
  if (current < 0) return;
  screens.forEach((screen,i) => screen.hidden = i !== current);
  choices.forEach((choice,i) => {
    if (i === current) choice.setAttribute("aria-current", "true");
    else choice.removeAttribute("aria-current");
  });
  if (center && selector.scrollWidth > selector.clientWidth) {
    const button = choices[current].getBoundingClientRect();
    selector.scrollLeft += button.left - selector.getBoundingClientRect().left + (button.width - selector.clientWidth) / 2;
  }
}
choices.forEach(link => link.addEventListener("click", event => {
  if (event.metaKey || event.ctrlKey || event.shiftKey) return;
  event.preventDefault();
  chooseScreen(link.hash.slice(1), true);
  history.replaceState(null, "", link.hash);
}));
const initialScreen = location.hash.slice(1);
chooseScreen(screens.some(s => s.id === initialScreen) ? initialScreen : screens[0].id, true);
window.addEventListener("hashchange", () => chooseScreen(location.hash.slice(1), true));

const dialog = one("dialog");
if (typeof dialog.showModal === "function") {
  all(".preview").forEach(preview => preview.addEventListener("click", event => {
    if (event.metaKey || event.ctrlKey || event.shiftKey) return;
    event.preventDefault();
    const screenshot = one("img",preview).cloneNode();
    screenshot.loading = "eager";
    one(".zoom").replaceChildren(screenshot);
    one("#shot-title").textContent = one("strong",preview.parentElement)?.textContent || one("h2",preview.parentElement).textContent;
    dialog.showModal();
    one(".zoom").scrollLeft = 0;
  }));
  one("button",dialog).addEventListener("click", () => dialog.close());
  dialog.addEventListener("click", event => { if (event.target === dialog) dialog.close(); });
}

// Two lots of 100 units, received at IDR 10,000 and IDR 14,000 before any sales.
const sold = one("#sold");
const amount = new Intl.NumberFormat(document.documentElement.lang);
const quantity = one("#quantity");
const [fifoRow, averageRow] = all(".cost-sheet tbody tr");
function compareCosts() {
  const units = sold.valueAsNumber;
  const fifo = Math.min(units, 100) * 10000 + Math.max(units - 100, 0) * 14000;
  const average = units * 12000;
  quantity.textContent = String(units);
  for (const [row, cost] of [[fifoRow, fifo], [averageRow, average]]) {
    row.cells[1].textContent = amount.format(cost);
    row.cells[2].textContent = amount.format(2400000 - cost);
  }
}
sold.addEventListener("input", compareCosts);
compareCosts();
sold.hidden = false;

const filter = one(".filter");
const search = one("input",filter);
const expand = one("button",filter);
const groups = all(".group");
const shown = () => groups.filter(g => !g.hidden);
function updateLabel() {
  const visible = shown();
  expand.disabled = !visible.length;
  expand.textContent = visible.length && visible.every(g => g.open)
    ? expand.dataset.close : expand.dataset.open;
}
filter.hidden = false;
groups.forEach(group => group.addEventListener("toggle",updateLabel));
expand.addEventListener("click", () => {
  const open = shown().some(g => !g.open);
  shown().forEach(g => g.open = open);
});
search.addEventListener("input", () => {
  const query = search.value.trim().toLowerCase();
  groups.forEach(group => {
    const category = one("summary", group).textContent.toLowerCase().includes(query);
    const apps = all("li", group);
    apps.forEach(app => app.hidden = !category && !app.textContent.toLowerCase().includes(query));
    group.hidden = apps.every(app => app.hidden);
    group.open = Boolean(query) && !group.hidden;
  });
  updateLabel();
  one("#empty").hidden = shown().length !== 0;
});

if (navigator.clipboard?.writeText) {
  const button = one(".code button");
  const notice = one(".notice");
  button.hidden = false;
  let timer;
  button.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(one(".code code").textContent);
      button.classList.add("copied");
      notice.textContent = notice.dataset.ok;
    } catch {
      notice.textContent = notice.dataset.failed;
    }
    clearTimeout(timer);
    timer = setTimeout(() => {
      button.classList.remove("copied");
      notice.textContent = "";
    }, 4000);
  });
}
document.documentElement.classList.add("enhanced");
