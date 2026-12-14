for (const panel of document.querySelectorAll('.recordings details')) {
  const gif = panel.querySelector('a');
  const still = gif.nextElementSibling;
  const image = new Image();
  image.alt = panel.querySelector('span').textContent;
  panel.append(image);
  panel.addEventListener('toggle', () => {
    if (!panel.open) {
      image.removeAttribute('src');
      return;
    }
    image.src = matchMedia('(prefers-reduced-motion: reduce)').matches ? still.href : gif.href;
  });
}
