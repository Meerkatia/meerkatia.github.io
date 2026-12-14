import sqlite3
import json, tempfile, subprocess, sys
from pathlib import Path
here = Path(__file__).resolve().parent
scripts = Path(sys.argv[1]).resolve()
data = {}

def evaluate(sql):
    db = sqlite3.connect(":memory:")
    db.executescript("""CREATE TABLE raw_orders(price,discount,buyer,market);
        INSERT INTO raw_orders VALUES (120,20,'Ada','AU'),(80,5,'Ben','KR'),(50,0,'Kim','JP');""")
    for name in ("orders","revenue","customer","dashboard","reporting"):
        db.execute(sql[name])
    result = {k:db.execute("SELECT * FROM "+k+" ORDER BY amount DESC" if k=="orders" else "SELECT * FROM "+k+" ORDER BY 1").fetchall() for k in sql}
    db.close()
    return result

with tempfile.TemporaryDirectory() as temp:
    root = Path(temp)
    repo = root/'fixture'
    repo.mkdir()
    def run(*args):
        return subprocess.check_output(args, cwd=repo, text=True).strip()
    def commit(message):
        run('git','add','.')
        run('git','-c','user.name=Arche','-c','user.email=demo@example.org','commit','-qm',message)
        return run('git','rev-parse','HEAD')
    run('git','init','-q')
    for f in here.glob('*.sql'):
        (repo/f.name).write_bytes(f.read_bytes())
    base = commit('baseline')
    run(sys.executable,scripts/"arche.py",".","--out",root/"base")
    for column,old,new in [('amount','price','price - discount'),('customer_id','buyer','UPPER(buyer)'),('region','market','LOWER(market)')]:
        (repo/'orders.sql').write_text((here/'orders.sql').read_text().replace(old,new))
        head=commit(column)
        out=root/column
        run(sys.executable,scripts/'arche.py','.', '--out',out)
        run(sys.executable,scripts/'changes.py','--base',base,'--base-out',root/'base','--head',head,'--out',out)
        impact = json.loads((out/'changes.json').read_text())['column_impact']
        assert not impact['truncated'] and [s['column'] for s in impact['seeds']] == ['col:orders.'+column]
        sql = {p.stem:p.read_text().strip() for p in repo.glob('*.sql')}
        before = dict(sql,orders=(here/'orders.sql').read_text())
        print(column,[(c['column'],c['status']) for c in impact['affected']])
        data[column] = dict(old=old,new=new,impact=impact,sql=sql,before=evaluate(before),after=evaluate(sql))
(here.parents[1]/'assets/impact-data.js').write_text('const impactData = '+json.dumps(data, indent=2)+';\n')
