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

document.documentElement.classList.add("enhanced");
