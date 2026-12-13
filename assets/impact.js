const ko = document.documentElement.lang === 'ko';
const tr = (kr, en) => ko ? kr : en;
const el = id => document.getElementById(id);
const text = (id, kr, en) => el(id).textContent = tr(kr, en);
const root = ko ? '/ko/' : '/';
el('home').href = root;
el('guide').href = root+'projects/arche/';
text('lang','English','한국어');
text('guide','arche 설치하기 →','Install arche →');
text('repo','샘플 SQL 보기','Sample SQL');
document.querySelector('h1').textContent = tr('AI가 SQL 한 줄을 바꿨습니다.','AI changed one line of SQL.');
text('intro','어떤 보고서를 다시 확인해야 할까요? 변경안을 선택하면 연결된 파일과 컬럼이 표시됩니다.','Which reports need a second look? Choose an edit to trace the affected files and columns.');
text('choose','01　변경안 선택','01　Choose an edit');
text('mapTitle','02　영향 범위','02　Downstream impact');
text('detail','03　SQL과 첫 행 비교','03　SQL and first-row comparison');
text('hint','색이 있는 파일을 누르면 SQL과 결과를 볼 수 있습니다.','Select a highlighted file to inspect its SQL and output.');
text('method','arche로 미리 분석한 3개 변경안입니다. 숫자는 원본 파일을 제외한 정적 연결 수이며, 예시 값은 주문 3건을 SQLite로 실행한 결과입니다.','Three edits precomputed with arche. Counts cover downstream references only. Example values come from running three sample orders in SQLite.');
const keys = ['amount','region','customer_id'];
const labels = ko ? ['할인 적용','지역 소문자','고객 ID 대문자'] : ['Discount','Region','Customer ID'];
const names = ['orders','revenue','customer','dashboard','reporting'];
const columns = {orders:['amount','customer_id','region'],revenue:['region','total'],customer:['customer_id','spend'],dashboard:['label','sales'],reporting:['account','value']};
let current, active;
function show(file) {
  const example = impactData[current];
  const column = active[file];
  const index = columns[file].indexOf(column);
  const value = phase => example[phase][file][0][index];
  el('nodes').querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.file===file)));
  el('filename').textContent = file+'.sql  /  '+column;
  const source = el('source');
  source.replaceChildren();
  for (const part of example.sql[file].split(new RegExp('('+column+')','g'))) {
    if (part===column) {
      const mark = document.createElement('mark');
      mark.textContent = part;
      source.append(mark);
    } else source.append(part);
  }
  el('results').textContent = value('before')+'  → ';
  const result = document.createElement('b');
  result.textContent = value('after');
  el('results').append(result);
  if (current==='amount') text('note','첫 주문의 가격 120에서 할인액 20을 뺍니다. 두 보고서 모두 금액을 사용합니다.','The first order has a price of 120 and a discount of 20. Both reports use the amount.');
  else if (current==='region') text('note','지역은 매출 집계의 그룹 키입니다. 고객별 집계에는 사용되지 않습니다.','Region groups the revenue rows. The customer summary does not use it.');
  else text('note','고객 ID는 고객별 집계의 그룹 키입니다. 지역별 매출에는 사용되지 않습니다.','Customer ID groups customer spending. Regional revenue does not use it.');
}
function select(key) {
  current=key;
  const d=impactData[key];
  const impact=d.impact;
  active={orders:key};
  for (const c of impact.affected) {
    const [table,field]=c.column.slice(4).split('.');
    active[table]=field;
  }
  el('choices').querySelectorAll('button').forEach((b,i)=>b.setAttribute('aria-pressed',String(keys[i]===key)));
  el('minus').textContent='− '+d.old+' AS '+key;
  el('plus').textContent='+ '+d.new+' AS '+key;
  const n=impact.affected_files.length, m=impact.affected.length;
  text('count', '파일 '+n+'개 · 컬럼 '+m+'개',n+' files · '+m+' columns');
  el('left').classList.toggle('active',!!active.revenue);
  el('right').classList.toggle('active',!!active.customer);
  el('nodes').replaceChildren();
  for (const name of names) {
    const button=document.createElement('button');
    button.dataset.file=name;
    button.disabled=!active[name];
    button.classList.toggle('affected',!!active[name]);
    button.textContent=name+'.sql';
    const span=document.createElement('span');
    span.textContent=active[name]||tr('연결 없음','No impact');
    button.append(span);
    button.onclick=()=>{
      show(name);
      if (matchMedia('(max-width:850px)').matches) {
        el('detail').scrollIntoView({block:'nearest'});
        el('note').scrollIntoView({block:'nearest'});
      }
    };
    el('nodes').append(button);
  }
  show(active.dashboard?'dashboard':'reporting');
  el('lang').hash=key;
}
keys.forEach((key,i)=>{
  const b=document.createElement('button');
  b.textContent=labels[i];
  b.onclick=()=>{select(key);history.replaceState(null,'','#'+key);};
  el('choices').append(b);
});
select(keys.includes(location.hash.slice(1))?location.hash.slice(1):'amount');
