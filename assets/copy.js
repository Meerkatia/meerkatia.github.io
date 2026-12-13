// Adds a copy button to each install command on the home page.
(() => {
  if (!navigator.clipboard) return;
  const ko = document.documentElement.lang === 'ko';
  const label = ko ? '복사' : 'Copy', done = ko ? '복사됨' : 'Copied';
  for (const box of document.querySelectorAll('.gate .cmd')) {
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'copy';
    button.textContent = label;
    button.addEventListener('click', async () => {
      await navigator.clipboard.writeText(box.querySelector('code').textContent.trim());
      button.textContent = done;
      setTimeout(() => { button.textContent = label; }, 1600);
    });
    box.append(button);
  }
})();
