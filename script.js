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
  const thumbnail = link.querySelector("img");
  function useFullSize() {
    if (thumbnail.src !== link.href) thumbnail.src = link.href;
  }
  thumbnail.addEventListener("error", useFullSize, { once: true });
  if (thumbnail.complete && !thumbnail.naturalWidth) useFullSize();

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

// Keep chronological reading order while preserving each photo's proportions.
const gallery = document.querySelector("main");
function arrangeGallery() {
  if (!photos.length) return;
  const style = getComputedStyle(gallery);
  const columns = Number(style.columnCount);
  const gap = parseFloat(style.columnGap);
  const width = (gallery.getBoundingClientRect().width - gap * (columns - 1)) / columns;
  const heights = Array(columns).fill(0);
  gallery.classList.add("arranged");
  for (const link of photos) {
    const img = link.querySelector("img");
    const column = heights.indexOf(Math.min(...heights));
    link.style.width = width + "px";
    link.style.left = column * (width + gap) + "px";
    link.style.top = heights[column] + "px";
    heights[column] += width * Number(img.getAttribute("height")) / Number(img.getAttribute("width")) + gap;
  }
  gallery.style.height = Math.max(...heights) + "px";
}

layout.addEventListener("click", arrangeGallery);
new ResizeObserver(arrangeGallery).observe(gallery);
arrangeGallery();
