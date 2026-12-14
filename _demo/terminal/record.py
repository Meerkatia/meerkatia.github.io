"""Capture Bash PTYs. Requires claude, codex, fons, arsenal, jq and pexpect."""
import json, os, pexpect, shutil, tempfile, time
from pathlib import Path
here = Path(__file__).resolve().parent
dest = here.parents[1]/'assets/terminal'
dest.mkdir(parents=True, exist_ok=True)
cols, rows = 78, 16

def record(name, commands):
    shell = pexpect.spawn('/bin/bash', ['--norc','--noprofile','--noediting','-i'],
        dimensions=(rows,cols), encoding='utf-8',timeout=90,env=dict(os.environ,
        TERM='xterm-256color',NO_COLOR='1',PS1='\\[\\e]0;done:${?}\\a\\]$ ',PROMPT_COMMAND=''))
    shell.delaybeforesend = 0
    events = []
    start = time.monotonic()
    class Log:
        def write(self,data):
            events.append([round(time.monotonic()-start,3),'o',data])
        def flush(self): pass
    shell.logfile_read = Log()
    def ready(expected):
        shell.expect(r'\x1b\]0;done:(\d+)\x07\$ ')
        if int(shell.match[1])!=expected: raise RuntimeError(shell.before)
    try:
        ready(0)
        for command in commands:
            time.sleep(.85)
            for i in range(0,len(command),3):
                shell.send(command[i:i+3])
                time.sleep(.064)
                shell.expect_exact(command[i:i+3])
            shell.sendline()
            ready(1 if name=='guardmeerkat' and command.startswith('python') else 0)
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
    import subprocess
    subprocess.run(['codex','plugin','add','guardmeerkat@meerkatia'],check=True)
    for name,var in [('arche','ARCHE'),('guardmeerkat','GUARD')]:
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
    subprocess.run(['fons','rm','sales','--project'],check=True)
    query='fons sql "$(cat ../orders/sales.sql)" --format csv'
    record('de-arsenal',['arsenal check','arsenal run',"fons add sales 'data/clean/*.parquet' --project",query,'arsenal run',query])
    os.chdir('../dashboard')
    record('guardmeerkat',['head -n 2 dashboard.js','python3 "$GUARD/scan.py" .','echo $?'])
