"""Run with sibling checkouts of skills, arche, fons, de-arsenal, guardmeerkat."""
import hashlib,json,os,subprocess,tempfile
from pathlib import Path
import duckdb

base=Path(__file__).resolve().parents[3]
market=base/'skills'
if not market.exists():
    market=base/'Meerkatia/skills'
rev='219f26c6f27d37ed7fb47bbdb12dc3f68dddfa60'
def run(*args):
    return subprocess.check_output(args,text=True).strip()

def read(repo,commit,path):
    return subprocess.check_output(['git','-C',repo,'show',commit+':'+path])

def manifest(folder):
    items=json.loads(read(market,rev,folder+'/marketplace.json'))['plugins']
    return {p['name']:p['source'] for p in items}

def entries(repo,commit,folder):
    paths=run('git','-C',repo,'ls-tree','-r','--name-only',commit,folder).splitlines()
    return {p:hashlib.sha256(read(repo,commit,p)).hexdigest()
            for p in paths if p.endswith('/SKILL.md')}

out={}
codex=manifest('.agents/plugins')
for name,src in manifest('.claude-plugin').items():
    a=entries(base/name,src['sha'],(src.get('path','')+'/skills').lstrip('/'))
    b=entries(market,rev,codex[name]['path'].removeprefix('./')+'/skills')
    assert a and b
    out[name]=dict(claude=a,codex=b,identical=sorted(a.values())==sorted(b.values()))

with tempfile.TemporaryDirectory() as tmp:
    os.chdir(tmp)
    os.environ['HOME']=tmp
    for col in ['email','contact_ref']:
        os.chdir(tmp)
        Path(col).mkdir()
        os.chdir(col)
        Path('people.csv').write_text(f'id,{col}\n1,a@example.invalid\n2,b@example.invalid\n')
        run('fons','add','people','people.csv','--project')
        def query():
            return run('fons','sql',f'SELECT id,{col} FROM people ORDER BY id','--format','csv')
        os.environ["NO_COLOR"]="1"
        plain=query()
        with open('.fons/sources.yaml','a') as f:
            f.write(f'        policy:\n            mask: [{col}]\n')
        masked=query()
        out[col]=[plain,masked]
        assert plain.count('@')==(2 if col=='contact_ref' else 0) and masked.count('@')==0 and masked.count('•••')==2
    os.chdir(tmp)
    run('arsenal','init','csv-cleanup','--dest','shop')
    os.chdir('shop')
    run('arsenal','check')
    out['pipeline']=[]
    for source in ['input/sample.csv','data/clean/*.parquet','data/clean/*.parquet']:
        if source.startswith('data'):
            run('arsenal','run')
        row=duckdb.sql(f"select count(*), count(distinct id), cast(round(sum(amount)*100) as bigint) from '{source}'").fetchall()[0]
        out['pipeline'].append(row)
print(json.dumps(out,indent=2,ensure_ascii=False))
