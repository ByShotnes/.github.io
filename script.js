const photos = [...document.querySelectorAll("main a")];
const viewer = document.querySelector("dialog");
const image = viewer.querySelector("img");
let current = 0;

function show(index) {
  current = (index + photos.length) % photos.length;
  image.src = photos[current].href;
  image.alt = photos[current].querySelector("img").alt;
  viewer.querySelector("span").textContent = `${current + 1} / ${photos.length}`;
}

photos.forEach((link, index) => {
  link.addEventListener("click", event => {
    if (event.metaKey || event.ctrlKey || event.shiftKey || !viewer.showModal) return;
    event.preventDefault();
    show(index);
    viewer.showModal();
  });
});

viewer.querySelector("#close").onclick = () => viewer.close();
viewer.querySelector("#prev").onclick = () => show(current - 1);
viewer.querySelector("#next").onclick = () => show(current + 1);
viewer.addEventListener("keydown", event => {
  if (event.key === "ArrowLeft") show(current - 1);
  if (event.key === "ArrowRight") show(current + 1);
});

const menus = document.querySelectorAll("header details");
document.addEventListener("click", event => {
  for (const menu of menus) {
    if (!menu.querySelector("summary").contains(event.target)) menu.open = false;
  }
});
document.addEventListener("keydown", event => {
  if (event.key === "Escape") menus.forEach(menu => menu.open = false);
});

const randomPhoto = document.querySelector("#random");
randomPhoto.hidden = !photos.length;
randomPhoto.onclick = () => photos[Math.floor(Math.random() * photos.length)].click();

const layout = document.querySelector("#layout");
layout.onclick = () => {
  const single = document.querySelector("main").classList.toggle("single");
  layout.textContent = single ? "Vis to kolonner" : "Vis én kolonne";
};
