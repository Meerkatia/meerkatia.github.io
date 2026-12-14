'use strict';
const ko = document.documentElement.lang === 'ko';
const t = (k,e) => ko ? k : e;
const input = document.getElementById('input');
const output = document.getElementById('output');
const select = id => document.getElementById(id);
const line = (a,b) => `<div class="line"><span>${a}</span><b>${b}</b></div>`;
const reset = t('처음부터','Reset');
const rows = [[1,'Alice',4250],[2,'Bob',1700],[2,'Bob',1700],[3,'Carol',9999]];
const money = v => '$'+(v/100).toFixed(2);
const total = data => data.reduce((v,r)=>v+r[2],0);
const unique = [...new Map(rows.map(r=>[r[0],r])).values()];
const table = data => `<table><thead><tr><th>ID</th><th>${t('고객','Customer')}</th><th>${t('금액','Amount')}</th></tr></thead>
<tbody>${data.map(([id,name,v],i)=>`<tr class="${i&&data[i-1][0]===id?'dup':''}"><td>${id}</td><td>${name}</td><td>${money(v)}</td></tr>`).join('')}</tbody></table>`;
function reveal(){
  if (innerWidth<=780) output.scrollIntoView({block:'nearest'});
}
function guard(){
  const checks = ko ? [
    ['공개 로그에서 개인정보 제거','주문 로그에 전체 이메일이 표시됩니다. 불필요한 개인 정보를 지우세요.'],
    ['운영 환경에서 디버그 화면 끄기','오류 화면에 내부 경로가 노출됩니다. 사용자에게는 일반 오류 문구만 표시하세요.'],
    ['테스트 데이터 공유 범위 제한','테스트 보고서가 공개 상태입니다. 담당 팀만 접근하도록 바꾸세요.']
  ] : [
    ['Remove personal data from logs','Order logs show full email addresses. Remove unnecessary personal details.'],
    ['Turn off debug pages in production','The error page shows internal paths. Return a generic message to users.'],
    ['Restrict sample data sharing','A test report is public. Limit access to the team that needs it.']
  ];
  input.innerHTML=`<h2>${t('주문 앱 · 수정할 항목 선택','Order app · Choose fixes')}</h2>`+
    checks.map(([title,body],i)=>`<label class="row"><input type="checkbox" value="${i}"><span><b>${title}</b>${body}</span></label>`).join('')+
    `<div class="actions"><button id="run">${t('선택한 수정 적용 후 재점검','Apply fixes and recheck')}</button><button id="reset" class="alt">${reset}</button></div>`;
  const boxes=[...input.querySelectorAll('input')];
  function check(){
    const n=boxes.filter(b=>!b.checked).length;
    output.innerHTML=`<h2>${t('모의 점검 결과','Simulated review')}</h2><strong class="${n?'warn':''}">${n?'NO-GO':'GO'}</strong>
      <p>${t('남은 점검 항목 '+n+'개',n+' checks remaining')}</p>`+
      checks.map(([title],i)=>line(title,boxes[i].checked?t('수정됨','Fixed'):t('미해결','Open'))).join('')+
      `<h3>${t('출시 전 마지막 확인','Before release')}</h3><p>${t('세 가지 가상 조건만 비교합니다. 실제 스캐너 결과가 아니며 계정 간 접근 권한과 운영 환경은 별도 검토해야 합니다.','This exercise checks three fictional conditions. It does not run the scanner. Review real permissions and live behavior separately.')}</p>`;
  }
  select('run').onclick=()=>{check();reveal()};
  select('reset').onclick=()=>{boxes.forEach(b=>b.checked=false);check()};
  check();
}
function fons(){
  const examples=ko?['총매출은 얼마야?','중복 주문 찾아줘','고객별 매출','가장 큰 주문','Bob의 주문 건수']:['Total revenue','Find duplicates','Sales by customer','Largest order','How many orders for Bob?'];
  input.innerHTML=`<h2>sales.csv　·　${t('주문 원본','Raw orders')}</h2>${table(rows)}
    <label for="q"><h3>${t('주문에 대해 질문하세요','Ask about these orders')}</h3></label>
    <form><input type="text" maxlength="120" id="q" autocomplete="off"><button>${t('질문','Ask')}</button></form>
    <div class="actions">${examples.map(q=>`<button class="alt">${q}</button>`).join('')}</div>
    <label><input id="clean" type="checkbox"> ${t('주문 ID 중복 제거 후 조회','Query distinct orders by ID')}</label>
    <p>${t('예시와 비슷한 질문을 키워드로 해석합니다. SQL은 예시이며 결과는 브라우저가 계산합니다.','Keyword matching supports questions like the examples. SQL is illustrative. Results are computed in your browser.')}</p>`;
  const q=select('q'), clean=select('clean');
  function ask(){
    const s=q.value.trim().toLowerCase();
    const source=clean.checked?'clean':'sales';
    const data=clean.checked?unique:rows;
    const customer=['Alice','Bob','Carol'].find(x=>s.includes(x.toLowerCase())||s.includes({Alice:'앨리스',Bob:'밥',Carol:'캐롤'}[x]));
    const filtered=customer?data.filter(r=>r[1]===customer):data;
    let sql,answer,details='';
    const where=customer?" WHERE customer = '"+customer+"'":"";
    if (/중복|duplicate|repeated/.test(s)){
      const copies=filtered.filter((r,i)=>filtered.findIndex(x=>x[0]===r[0])!==i);
      answer=t('추가 행 '+copies.length+'개',copies.length+' extra row(s)');
      details=copies.map(r=>line('ID '+r[0]+' · '+r[1],money(r[2]))).join('');
      sql='SELECT id, COUNT(*) - 1 AS extra_rows FROM '+source+where+' GROUP BY id HAVING COUNT(*) > 1';
    } else if (/고객별|사람별|by customer|per customer|each customer/.test(s)){
      answer=money(total(filtered));
      details=[...new Set(filtered.map(r=>r[1]))].map(n=>line(n,money(total(filtered.filter(r=>r[1]===n))))).join('');
      sql='SELECT customer, SUM(amount) FROM '+source+where+' GROUP BY customer';
    } else if (/최대|제일|가장|최고|largest|highest|max|biggest/.test(s)){
      const r=filtered.reduce((a,b)=>a[2]>b[2]?a:b);
      answer=money(r[2]); details=line('ID '+r[0],r[1]);
      sql='SELECT * FROM '+source+where+' ORDER BY amount DESC LIMIT 1';
    } else if (/건수|몇\s*(건|개|줄)|개수|count|how many/.test(s)){
      answer=filtered.length+t('건',' rows'); sql='SELECT COUNT(*) FROM '+source+where;
    } else if (/매출|가격|금액|얼마|합계|총액|총합|sales|total|sum|revenue|how much/.test(s)){
      answer=money(total(filtered)); sql='SELECT SUM(amount) FROM '+source+where;
    } else {
      output.innerHTML='<h2>'+t('다른 질문을 선택해 주세요','Try a different question')+'</h2><p>'+t('매출, 중복, 건수, 고객별 합계, 최대 금액을 조회할 수 있어요.','Try totals, duplicates, counts, customer totals or the largest order.')+'</p>';return;
    }
    if(clean.checked)sql='WITH clean AS (SELECT DISTINCT id, customer, amount FROM sales)\n'+sql;
    output.innerHTML=`<h2>${t('조회 결과','Result')} · ${customer||source}</h2><strong>${answer}</strong>${details}
      <h3>SQL</h3><pre>${sql};</pre><p>${t('이 예시에서는 같은 ID의 행이 완전히 같습니다. 원본은 4행이고, 중복을 빼면 3행입니다.','Repeated IDs have identical rows in this sample. Four rows become three distinct orders.')}</p>`;
  }
  input.querySelector('form').onsubmit=e=>{e.preventDefault();ask();reveal()};
  input.querySelectorAll('button.alt').forEach(b=>b.onclick=()=>{q.value=b.textContent;ask();reveal()});
  clean.onchange=ask;q.value=examples[0];ask();
}
function pipeline(){
  let stage=0, attempts=0, published=null;
  input.innerHTML=`<h2>orders.csv　·　${t('입력 데이터','Input')}</h2>${table(rows)}
  <label class="row"><input id="dedup" type="checkbox"><span><b>${t('주문 ID로 중복 제거','Deduplicate by order ID')}</b>${t('주문 한 건이 한 행인 예시입니다. 상품별 행에는 별도 키가 필요합니다.','This sample has one row per order. Line items need a different key.')}</span></label>
  <div class="actions"><button id="run"></button><button class="alt" id="reset">${reset}</button></div>
  <p>${t('브라우저에서 체크포인트와 검증 단계를 재현합니다. 실제 CLI는 실행하지 않습니다.','This simulates checkpoints and validation in your browser without running the CLI.')}</p>`;
  const dedup=select('dedup'), run=select('run');
  function render(){
    const failed=stage===1, ready=stage===2, done=stage===3;
    const ok=t('통과','Passed'),wait=t('대기','Waiting');
    const preview=failed?rows:unique;
    run.textContent=[t('작업 시작','Start run'),t('체크포인트부터 재시도','Retry from checkpoint'),t('검증 결과 반영','Publish preview'),t('같은 입력으로 재실행','Run again')][stage];
    dedup.disabled=ready;
    output.innerHTML=`<h2>${t('실행 기록','Run history')} · ${attempts}</h2>
      <strong class="${failed?'warn':''}">${[t('준비 완료','Ready'),t('검증 실패','Check failed'),t('반영 전 확인','Preview'),t('반영 완료','Published')][stage]}</strong>`+
      line(t('01　가져오기','01　Ingest'),!attempts?wait:attempts===1?t('4행 저장','4 rows saved'):t('저장한 4행 재사용','Reused 4 rows'))+
      line(t('02　변환','02　Transform'),stage?preview.length+t('행',' rows'):wait)+
      line(t('03　ID 유일성','03　Unique IDs'),failed?t('ID 2 중복','Duplicate ID 2'):stage?ok:wait)+
      line(t('04　현재 게시된 매출','04　Published revenue'),published===null?'—':money(published))+
      `<p>${failed?t('합계가 $176.49입니다. 중복 제거를 켜고 재시도하세요. 기존 결과는 유지됩니다.','Total is $176.49. Enable deduplication and retry. Published data stays unchanged.'):ready?t('예상 결과는 3행, $159.49입니다. 확인 후 반영하세요.','Preview shows 3 rows totaling $159.49. Confirm to publish.'):done?t('결과를 교체했습니다. 같은 입력으로 한 번 더 실행해 합계를 비교하세요.','Result replaced. Run again to compare totals.'):t('먼저 기본 설정으로 시작해 검증 실패를 확인하세요.','Start with the defaults to see the validation failure.')}</p>`;
  }
  run.onclick=()=>{
    if(stage===2){published=total(unique);stage=3}
    else {attempts++;stage=dedup.checked?2:1}
    render();reveal();
  };
  select('reset').onclick=pipeline;
  render();
}
({'guardmeerkat':guard,'fons':fons,'de-arsenal':pipeline})[document.body.className]();
