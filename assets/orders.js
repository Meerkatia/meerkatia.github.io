// Local illustration of the csv-cleanup fixture. The CLI demo lives in _demo.
(() => {
  const demo = document.querySelector('#try-orders');
  if (!demo) return;
  const ko = document.documentElement.lang === 'ko';
  const rows = [...demo.querySelectorAll('tbody tr')];
  const clean = demo.querySelector('[data-action="clean"]');
  let runs = 0;
  function render() {
    const seen = new Set();
    let cents = 0, count = 0;
    for (const row of rows) {
      const id = row.cells[0].textContent;
      const dropped = runs > 0 && seen.has(id);
      row.classList.toggle('dropped', dropped);
      seen.add(id);
      if (dropped) continue;
      count++;
      cents += Number(row.cells[2].textContent.replace(/[$.]/g, ''));
    }
    demo.classList.toggle('is-clean', runs > 0);
    const label = ko ? (runs ? runs + '회 실행' : '원본') : (runs ? 'Run ' + runs : 'Original');
    demo.querySelector('output').textContent =
      label + ' · ' + count + (ko ? '행' : ' rows') + ' · $' + (cents / 100).toFixed(2);
    clean.textContent = ko ? (runs ? '다시 실행' : '중복 주문 제거')
                           : (runs ? 'Run again' : 'Remove duplicate orders');
  }
  clean.addEventListener('click', () => { runs++; render(); });
  demo.querySelector('[data-action="reset"]').addEventListener('click', () => { runs = 0; render(); });
  render();
  demo.querySelector('.receipt-actions').hidden = false;
})();
