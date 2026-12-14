(() => {
  const ko = document.documentElement.lang === 'ko';
  const guess = document.getElementById('guess');
  const result = document.getElementById('verdict');
  const title = result.querySelector('h3');
  const data = impactData.amount;
  const reports = [
    ['dashboard','AU',ko ? '호주 매출' : 'Australian sales'],
    ['reporting','Ada',ko ? 'Ada의 구매액' : 'Ada’s spending']
  ];
  const answers = [
    ko ? 'Ada의 구매액도 달라져요.' : 'Ada’s spending changes too.',
    ko ? '호주 매출도 달라져요.' : 'Australian sales change too.',
    ko ? '맞아요. 두 보고서 모두 바뀝니다.' : 'Correct. Both reports change.'
  ];
  const buttons = guess.querySelectorAll('button');
  let last;
  for (const button of buttons) {
    button.onclick = () => {
      last = button;
      title.textContent = answers[button.dataset.pick];
      const changes = result.querySelector('.changes');
      changes.replaceChildren();
      for (const [table,key,label] of reports) {
        const amount = phase => data[phase][table].find(row => row[0] === key)[1];
        const row = document.createElement('div');
        const value = document.createElement('b');
        value.textContent = '$'+amount('before')+' → $'+amount('after');
        row.append(label,value);
        changes.append(row);
      }
      guess.hidden = true;
      result.hidden = false;
      title.focus({preventScroll:true});
      result.parentElement.scrollIntoView({block:'nearest'});
    };
  }
  document.getElementById('again').onclick = () => {
    result.hidden = true;
    guess.hidden = false;
    last.focus();
  };
  guess.hidden = false;
})();
