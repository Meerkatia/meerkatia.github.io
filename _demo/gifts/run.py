"""Run with the arche scripts directory as argument, fons and libra on PATH."""
import json, os, sqlite3, subprocess, sys, tempfile
from pathlib import Path

scripts = Path(sys.argv[1]).resolve()
views = Path(__file__).resolve().parent.parent/'impact'
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    repo = root/'sql'
    repo.mkdir()
    os.environ['HOME'] = tmp

    def run(*args, cwd=root):
        return subprocess.check_output(args, cwd=cwd, text=True).strip()

    run('git','init','-q',cwd=repo)
    refs = []
    for name, key in [('before','buyer'), ('after','recipient')]:
        queries = []
        for view in ['orders','customer','reporting']:
            sql = (views/(view+'.sql')).read_text().replace('buyer',key)
            (repo/(view+'.sql')).write_text(sql)
            queries.append(sql.strip().removesuffix(';').replace('CREATE VIEW '+view+' AS',view+' AS (')+')')
        query = 'WITH '+',\n'.join(queries)+' SELECT * FROM reporting'
        (root/(name+'.sql')).write_text(query)
        run('git','add','.',cwd=repo)
        run('git','-c','user.name=Test','-c','user.email=test@example.org','commit','-qm',name,cwd=repo)
        refs.append(run('git','rev-parse','HEAD',cwd=repo))
        run(sys.executable,scripts/'arche.py','.', '--out',root/name,cwd=repo)
    run(sys.executable,scripts/'changes.py','--base',refs[0],'--base-out',root/'before',
        '--head',refs[1],'--out',root/'after',cwd=repo)
    impact = json.loads((root/'after/changes.json').read_text())['column_impact']
    report = {'arche': {k:[x['column'] for x in impact[k]] for k in ['seeds','affected']}}
    for case, gifts in [('self',[]),('equal',[('Ada','Ben',20),('Ben','Ada',20)]),
                        ('unequal',[('Ada','Ben',30),('Ben','Ada',10)])]:
        rows = [('Ada','Ada',100),('Ben','Ben',60)] + gifts
        folder = root/case
        folder.mkdir()
        (folder/'orders.csv').write_text('buyer,recipient,price,market\n'+''.join(
            f'{a},{b},{v},AU\n' for a,b,v in rows))
        run('fons','add','sales','orders.csv','--project',cwd=folder)
        audit = run('fons','sql','SELECT buyer, recipient, price FROM sales WHERE buyer <> recipient ORDER BY buyer',
                    '--format','csv',cwd=folder)
        db = sqlite3.connect(folder/'shop.db')
        db.execute('CREATE TABLE raw_orders(order_id INTEGER PRIMARY KEY, buyer TEXT, recipient TEXT, price INTEGER, market TEXT)')
        db.executemany("INSERT INTO raw_orders VALUES (NULL,?,?,?,'AU')",rows)
        db.commit()
        values = {n:dict(db.execute((root/(n+'.sql')).read_text())) for n in ('before','after')}
        db.close()
        diff = json.loads(run('libra','diff','--before','before.sql','--after','after.sql',
                              '--key','account','--database',folder/'shop.db','--engine','sqlite','--format','json'))
        for label, key in [('original','buyer'),('candidate','recipient')]:
            (root/(label+'.sql')).write_text(
                f'SELECT order_id, {key} AS customer_id, price FROM raw_orders')
        orders = json.loads(run('libra','diff','--before','original.sql','--after','candidate.sql',
                                '--key','order_id','--database',folder/'shop.db','--engine','sqlite','--format','json'))
        assert orders['changes']['columns']['customer_id'] == len(gifts)
        assert diff['changes']['changed_rows'] == (2 if case == 'unequal' else 0)
        assert len(audit.splitlines()) == 1 + len(gifts)
        report[case] = dict(fons=audit, sqlite=values, by_account=diff, by_order=orders)
    print(json.dumps(report,indent=2))
