// Translate the address as well as the content. Fragment navigation stays native.
const links = document.querySelectorAll(".languages a");
const regions = [...document.querySelectorAll("main section[id], main article[id]")];

function setLanguageTargets(id) {
  for (const link of links) link.hash = id;
}

function fromAddress() {
  const target = regions.find(region => "#" + region.id === location.hash);
  setLanguageTargets(target ? target.id : "about");
}

function fromViewport() {
  if (regions.some(region => "#" + region.id === location.hash)) {
    fromAddress();
    return;
  }
  const readingLine = Math.min(innerHeight * 0.3, 170);
  const visible = regions.filter(region => {
    const bounds = region.getBoundingClientRect();
    return bounds.top <= readingLine && bounds.bottom > readingLine;
  });
  const anchored = visible.find(region => "#" + region.id === location.hash);
  const current = anchored || visible.find(region => region.tagName === "ARTICLE") || visible[0];
  if (current) setLanguageTargets(current.id);
}

window.addEventListener("hashchange", fromAddress);
window.addEventListener("scroll", fromViewport, {passive: true});
fromAddress();
