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

const promptToggle = one(".read-prompt");
const promptSteps = one("#prompt-steps");
function expandPrompt(open) {
  promptSteps.hidden = !open;
  promptToggle.setAttribute("aria-expanded", String(open));
  promptToggle.textContent = open ? promptToggle.dataset.less : promptToggle.dataset.more;
}
expandPrompt(false);
promptToggle.hidden = false;
promptToggle.addEventListener("click", () => expandPrompt(promptSteps.hidden));

const installTabs = all(".install-tabs button");
function showInstallTab(active) {
  installTabs.forEach(tab => {
    const selected = tab === active;
    tab.setAttribute("aria-selected", String(selected));
    tab.tabIndex = selected ? 0 : -1;
    document.getElementById(tab.getAttribute("aria-controls")).hidden = !selected;
  });
}
installTabs.forEach((tab, index) => {
  const panel = document.getElementById(tab.getAttribute("aria-controls"));
  panel.setAttribute("role", "tabpanel");
  panel.setAttribute("aria-labelledby", tab.id);
  tab.addEventListener("click", () => {
    showInstallTab(tab);
    history.replaceState(null, "", index === 0 ? "#install" : "#install-agent");
  });
  tab.addEventListener("keydown", event => {
    const count = installTabs.length;
    const next = {
      ArrowLeft: (index + count - 1) % count,
      ArrowRight: (index + 1) % count,
      Home: 0,
      End: count - 1
    }[event.key];
    if (next === undefined) return;
    event.preventDefault();
    installTabs[next].focus();
    installTabs[next].click();
  });

  const button = one(".copy-install", panel);
  const notice = one(".notice", panel);
  const text = one("pre", panel);
  button.hidden = false;
  let timer;
  button.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(text.textContent);
      button.classList.add("copied");
      notice.textContent = notice.dataset.ok;
    } catch {
      button.classList.remove("copied");
      if (panel.contains(promptSteps)) expandPrompt(true);
      window.getSelection().selectAllChildren(text);
      notice.textContent = notice.dataset.failed;
    }
    clearTimeout(timer);
    timer = setTimeout(() => {
      button.classList.remove("copied");
      notice.textContent = "";
    }, 4000);
  });
});
function installFromHash() {
  showInstallTab(location.hash === "#install-agent" ? one("#agent-tab") : one("#terminal-tab"));
}
installFromHash();
one(".install-tabs").hidden = false;
window.addEventListener("hashchange", installFromHash);
