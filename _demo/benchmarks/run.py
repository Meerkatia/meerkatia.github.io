"""Run from a checkout directory containing arche and guardmeerkat."""
import csv, io, json, os, shutil, sqlite3, subprocess, sys, tempfile
from pathlib import Path
import duckdb
from sqlglot.lineage import lineage

base = Path.cwd()
here = Path(__file__).resolve().parent
results = []
def check(case, tool, actual, expected):
    results.append(dict(case=case, tool=tool, actual=actual, expected=expected,
                        passed=actual == expected))

def run(*args, cwd=None, codes=(0,)):
    proc = subprocess.run(args, cwd=cwd, text=True, stdout=subprocess.PIPE)
    if proc.returncode not in codes:
        raise RuntimeError((args, proc.stdout))
    return proc.stdout

with tempfile.TemporaryDirectory() as folder:
    os.chdir(folder)
    os.environ['HOME'] = folder
    shutil.copytree(here/'_demo', '_demo')
    Path('assets').mkdir()
    run(sys.executable, '_demo/impact/run.py', base/'arche/skills/arche/scripts')
    data = json.loads(Path('assets/impact-data.js').read_text().split(' = ',1)[1].strip()[:-1])
    targets = ['dashboard.sales','dashboard.label','reporting.value','reporting.account']
    for key, want in [('amount',[0,2]),('region',[1]),('customer_id',[3])]:
        case = data[key]
        expected = [targets[i] for i in want]
        affected = {x['column'][4:] for x in case['impact']['affected']}
        check(key, 'Arche', [x for x in targets if x in affected], expected)
        sql = {k:v.split(' AS\n')[1] for k,v in case['sql'].items()}
        found = []
        for name in targets:
            view, alias = name.split('.')
            node = lineage(alias,sql[view],schema={},sources={k:sql[k] for k in ('customer','revenue')})
            if any(n.name == 'orders.'+key for n in node.walk()):
                found.append(name)
        check(key,'SQLGlot',found,expected)

    run('arsenal','init','csv-cleanup','--dest','pipeline')
    src = 'pipeline/input/sample.csv'
    run('fons','add','sales',src,'--project')
    db = sqlite3.connect(':memory:')
    db.execute('create table sales(id integer, customer text, zip text, amount real)')
    db.executemany('insert into sales values (?,?,?,?)',list(csv.reader(Path(src).read_text().splitlines()))[1:])
    for expr, expected in [('count(*)',4),('count(distinct id)',3),('round(sum(amount)*100)',17649)]:
        q = 'select '+expr+' as answer from sales'
        check(expr,'SQLite',db.execute(q).fetchone()[0],expected)
        check(expr,'fons',float(run('fons','sql',q,'--format','csv').splitlines()[1]),expected)

    expected = [(1,'Alice',4250),(2,'Bob',1700),(3,'Carol',9999)]
    run('arsenal','check',cwd='pipeline')
    for n in (1,2):
        run('arsenal','run',cwd='pipeline')
        for tool, path in [('DE Arsenal','pipeline/data/clean/*.parquet'),('DuckDB',src)]:
            distinct = 'distinct' if tool=='DuckDB' else ''
            rows = duckdb.sql(f"select {distinct} id, customer, cast(round(amount*100) as integer) from '{path}' order by id").fetchall()
            check('run '+str(n),tool,rows,expected)

    Path('fixture').mkdir()
    for label, value, expected in [('control','COLOR=blue',False),('synthetic','OPENAI_API_KEY=sk-'+'abcD1379xZ'*5,True)]:
        Path('fixture/.env').write_text(value+'\n')
        run(sys.executable,base/'guardmeerkat/skills/guardmeerkat/scripts/scan.py','fixture','--json','report.json',codes=(0,1,2))
        check(label,'Guardmeerkat',bool(json.loads(Path('report.json').read_text())['findings']),expected)
        report = json.loads(run('detect-secrets','scan','--all-files','--no-verify','fixture'))
        check(label,'detect-secrets',bool(report['results']),expected)
print(json.dumps(results,indent=2))
