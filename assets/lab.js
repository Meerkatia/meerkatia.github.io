(() => {
  const root = document.querySelector('.session');
  if (!root) return;
  const links = root.querySelectorAll('[data-session]');
  function select(link) {
    for (const item of links) {
      const active = item === link;
      item.setAttribute('aria-current', String(active));
      document.getElementById('chat-' + item.dataset.session).hidden = !active;
    }
  }
  if (links.length) select(links[0]);
  for (const link of links) {
    link.addEventListener('click', event => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      select(link);
    });
  }
  if (!navigator.clipboard) return;
  const ko = document.documentElement.lang === 'ko';
  for (const button of root.querySelectorAll('.request button')) {
    button.hidden = false;
    const label = button.textContent;
    button.addEventListener('click', async () => {
      const prompt = button.previousElementSibling;
      try {
        await navigator.clipboard.writeText(prompt.textContent);
        button.textContent = ko ? '복사됨' : 'Copied';
      } catch {
        window.getSelection().selectAllChildren(prompt);
        button.textContent = ko ? '선택한 문장을 복사하세요' : 'Copy selected text';
      }
      setTimeout(() => { button.textContent = label; }, 2400);
    });
  }
})();
