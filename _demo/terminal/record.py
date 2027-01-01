"""Capture Bash PTYs. Requires claude, codex, fons, arsenal, libra, arche, guardmeerkat, jq and pexpect."""
import json, os, pexpect, shutil, subprocess, sys, tempfile, time
from pathlib import Path
here = Path(__file__).resolve().parent
dest = here.parents[1]/'assets/terminal'
dest.mkdir(parents=True, exist_ok=True)

def record(name, commands, cols=78, rows=16, codes={}, before=lambda command: None):
    """Type each command in a real Bash and keep the output. `codes` holds the exit codes other
    than 0 that are expected, by command. `before` runs outside the recording; its time is cut."""
    if sys.argv[1:] and name not in sys.argv[1:]: return
    shell = pexpect.spawn('/bin/bash', ['--norc','--noprofile','--noediting','-i'],
        dimensions=(rows,cols), encoding='utf-8',timeout=90,env=dict(os.environ,
        TERM='xterm-256color',NO_COLOR='1',PS1='\\[\\e]0;done:${?}\\a\\]$ ',PS2='',PROMPT_COMMAND=''))
    shell.delaybeforesend = 0
    events = []
    start = time.monotonic()
    cut = 0
    class Log:
        def write(self,data):
            events.append([round(time.monotonic()-start-cut,3),'o',data])
        def flush(self): pass
    shell.logfile_read = Log()
    def ready(expected):
        shell.expect(r'\x1b\]0;done:(\d+)\x07\$ ')
        if int(shell.match[1])!=expected: raise RuntimeError(shell.before)
    try:
        ready(0)
        for command in commands:
            paused = time.monotonic()
            before(command)
            cut += time.monotonic()-paused
            time.sleep(.85)
            typed = 0
            for line in command.split('\n'):
                if typed: shell.sendline(); shell.expect('\r\n')
                typed = 1
                for i in range(0,len(line),3):
                    shell.send(line[i:i+3])
                    time.sleep(.064)
                    shell.expect_exact(line[i:i+3])
            shell.sendline()
            ready(codes.get(command,0))
    finally:
        shell.close(force=True)
    print(name, ''.join(e[2] for e in events),flush=True)
    header=dict(version=2,width=cols,height=rows,title=name,duration=events[-1][0])
    (dest/(name+'.cast')).write_text(''.join(json.dumps(e)+'\n' for e in [header]+events))

with tempfile.TemporaryDirectory(dir=Path.cwd()) as tmp:
    os.chdir(tmp)
    os.environ.update(HOME=tmp,CODEX_HOME=tmp+'/.codex',CLAUDE_CONFIG_DIR=tmp+'/.claude',
                      CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC='1')
    Path('.codex').mkdir()
    for tool,action in [('claude','install'),('codex','add')]:
        record(tool,[tool+' plugin marketplace add Meerkatia/skills',
                     f'{tool} plugin {action} arche@meerkatia'])
    subprocess.run(['codex','plugin','marketplace','add','Meerkatia/skills'],check=True)
    subprocess.run(['codex','plugin','add','arche@meerkatia'],check=True)
    for name,var in [('arche','ARCHE')]:
        scripts,=Path('.codex/plugins/cache/meerkatia').glob(f'{name}/*/skills/{name}/scripts')
        os.environ[var]=str(scripts.resolve())
    for folder in ['orders','dashboard']:
        shutil.copytree(here.parent/folder,folder)
    record('arche',['ls orders','python3 "$ARCHE/arche.py" orders --out map --lang en | jq .analyzed',
                    "jq '.edges[] | {from, expression, status}' map/columns.json"])
    subprocess.run(['arsenal','init','csv-cleanup','--dest','shop'],check=True)
    os.chdir('shop')
    record('fons',['cat input/sample.csv','fons add sales input/sample.csv --project',
                   'fons sql "$(cat ../orders/sales.sql)" --format csv',
                   'fons sql "SELECT id,count(*) FROM sales GROUP BY id HAVING count(*)>1"'])
    subprocess.run(['fons','rm','sales','--project'],check=not sys.argv[1:])
    query='fons sql "$(cat ../orders/sales.sql)" --format csv'
    record('de-arsenal',['arsenal check','arsenal run',"fons add sales 'data/clean/*.parquet' --project",query,'arsenal run',query])
    os.chdir('../dashboard')
    shutil.copy(here/'dashboard-fixed.js','..')
    scan='guardmeerkat scan . --json ../before.json'
    record('guardmeerkat',['head -n 2 dashboard.js',scan,
                           'cp ../dashboard-fixed.js dashboard.js   # call a server route instead',
                           'guardmeerkat scan . --baseline ../before.json'],
           cols=112,rows=28,codes={scan:1})

    # Guardmeerkat's sample app with planted holes, before and after the fixes its tests use
    os.chdir('..')
    subprocess.run(['git','clone','-q','--depth','1','https://github.com/Meerkatia/guardmeerkat'],check=True)
    fixed,=Path('guardmeerkat').rglob('tablemate-fix')
    shutil.copytree('guardmeerkat/examples/tablemate','tablemate'); shutil.copytree(fixed,'tablemate-fix')
    os.chdir('tablemate')
    subprocess.run(['git','init','-q'],check=True); subprocess.run(['git','add','-Af'],check=True)
    subprocess.run(['guardmeerkat','scan','.','--json','../app.json','--quiet'])
    record('tablemate',['guardmeerkat scan . | grep -E "GO|^Fix|^ +[0-9]+\\."',
                        'cp -R ../tablemate-fix/. . && git rm -q --cached .env',
                        'guardmeerkat scan . --baseline ../app.json | sed -n "/^Before/,\\$p" | sed "s/  (.*//"'],cols=104,rows=36)

    # fons: one join over a CSV and a SQLite file
    os.mkdir('../join'); os.chdir('../join')
    subprocess.run([sys.executable,str(here/'fons/make.py')],check=True)
    record('fons-join',['ls','fons add users users.csv --project','fons add shop shop.sqlite --project',
        'fons sql "select u.plan, count(*) as orders, sum(o.amount) as revenue \\\n    from shop.main.orders o join users u on u.id = o.user_id group by 1 order by 3 desc"',
        'fons sql "select name, email from users limit 3"'],cols=92,rows=27)

    # Pugio: killed halfway, then the same command. A killed run holds its lease for up to a
    # minute, so the recorder waits for it outside the recording.
    shutil.copytree(here/'resume','../resume'); os.chdir('../resume')
    api=subprocess.Popen([sys.executable,'orders_api.py'],stderr=subprocess.DEVNULL)
    again='# A minute later, when the killed run\'s lock has expired: the same command'
    kill='timeout -s KILL 3.5 pugio run collect.yaml'
    try:
        record('resume',[kill,'pugio status collect.yaml',again,'pugio run collect.yaml',
            """arsenal query "SELECT count(*) AS rows, count(DISTINCT order_id) AS ids FROM 'data/orders/*.parquet'\""""],
            cols=104,rows=22,codes={kill:137},before=lambda c: time.sleep(62) if c==again else None)
    finally:
        api.terminate()

    # Libra: a commit that drops one filter, on TPC-H scale 0.1
    import duckdb
    os.mkdir('../libra'); os.chdir('../libra')
    with duckdb.connect('tpch.duckdb') as db: db.execute('install tpch; load tpch; call dbgen(sf=0.1)')
    Path('models').mkdir(); Path('.gitignore').write_text('*.duckdb\n.arche/\n')
    sql=(here/'libra/customer_revenue.sql').read_text()
    git=['git','-c','user.name=demo','-c','user.email=demo@example.com']
    subprocess.run(['git','init','-q'],check=True)
    for side,text in [('base',sql),('head',sql.replace("  AND l.l_returnflag <> 'R'\n",''))]:
        Path('models/customer_revenue.sql').write_text(text)
        subprocess.run(['git','add','.'],check=True)
        subprocess.run([*git,'commit','-qm',side],check=True)
        subprocess.run(['arche','run','.','--out','../arche-'+side,'--lang','en'],check=True,stdout=subprocess.DEVNULL)
    subprocess.run(['arche','changes','--out','../arche-head','--base','HEAD~1','--head','HEAD',
                    '--base-out','../arche-base'],check=True,stdout=subprocess.DEVNULL)
    record('libra',['git diff -U1 HEAD~1 | tail -n 4',
        'libra diff models/customer_revenue.sql --git HEAD~1 --key o_custkey \\\n    --database tpch.duckdb --arche ../arche-head --arche-base ../arche-base'],cols=108,rows=28)
