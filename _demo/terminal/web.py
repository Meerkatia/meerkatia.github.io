"""Record the arche web page (https://meerkatia.github.io/arche/web/) as a GIF.

Needs playwright with Chromium, and ffmpeg. Usage: python3 web.py en|ko OUT.gif
The page maps the public repositories live. Nothing is cut or sped up.
"""
import base64, os, subprocess, sys, tempfile, time
from pathlib import Path
from playwright.sync_api import sync_playwright

lang, out = sys.argv[1], sys.argv[2]
TAB = {'en': ('Hotspots', 'Data flow'), 'ko': ('핫스팟', '데이터 흐름')}[lang]
CURSOR = """
const c=document.createElement('div');c.id='rec-cursor';
c.style.cssText='position:fixed;left:600px;top:560px;width:22px;height:22px;z-index:99999;pointer-events:none;transition:left .45s ease,top .45s ease';
c.innerHTML='<svg viewBox="0 0 22 22"><path d="M3 2l14 9-6.5 1.2L7.5 19z" fill="#16232e" stroke="#fff" stroke-width="1.6"/></svg>';
document.body.append(c);
"""

with sync_playwright() as p, tempfile.TemporaryDirectory() as tmp:
    browser = p.chromium.launch(executable_path=os.environ.get("CHROMIUM"))
    page = browser.new_page(viewport={'width': 1120, 'height': 700})
    page.goto(f'https://meerkatia.github.io/arche/web/?lang={lang}', wait_until='networkidle')
    page.evaluate(CURSOR)
    shots = []
    cdp = page.context.new_cdp_session(page)

    def keep(event):
        shots.append((event['metadata']['timestamp'], event['data']))
        cdp.send('Page.screencastFrameAck', {'sessionId': event['sessionId']})

    cdp.on('Page.screencastFrame', keep)
    cdp.send('Page.startScreencast', {'format': 'png'})

    def click(target):
        target.scroll_into_view_if_needed()
        box = target.bounding_box()
        x, y = box['x'] + min(box['width'] / 2, 110), box['y'] + box['height'] / 2
        page.evaluate("([x,y])=>{const c=document.getElementById('rec-cursor');c.style.left=x+'px';c.style.top=y+'px'}", [x, y])
        page.wait_for_timeout(600)
        page.mouse.click(x, y)

    def draw(repo):
        click(page.locator('#repo'))
        page.keyboard.press('Control+A')
        page.keyboard.type(repo, delay=55)
        page.wait_for_timeout(250)
        click(page.locator('#go'))
        page.wait_for_function("document.body.dataset.state !== 'done'")
        page.wait_for_function("['done','error'].includes(document.body.dataset.state)", timeout=90000)
        if page.evaluate('document.body.dataset.state') == 'error':
            raise SystemExit(page.inner_text('#status'))
        page.wait_for_timeout(1800)
        return page.frame_locator('#frame iframe')

    page.wait_for_timeout(700)
    app = draw('pallets/flask')
    click(app.locator('button.card[title="src"]'))
    page.wait_for_timeout(1800)
    click(app.get_by_text(TAB[0], exact=True).first)
    page.wait_for_timeout(2400)
    app = draw('dbt-labs/jaffle_shop_duckdb')
    click(app.get_by_text(TAB[1], exact=True).first)
    page.wait_for_timeout(1500)
    click(app.locator('button.tcard[title$=".customers"]'))
    page.wait_for_timeout(3200)
    cdp.send('Page.stopScreencast')
    browser.close()

    lines = []
    for i, (t, data) in enumerate(shots):
        Path(tmp, f'{i:05}.png').write_bytes(base64.b64decode(data))
        gap = shots[i + 1][0] - t if i + 1 < len(shots) else 3
        lines.append(f"file '{i:05}.png'\nduration {gap:.3f}\n")
    Path(tmp, 'list').write_text(''.join(lines) + f"file '{len(shots) - 1:05}.png'\n")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-i', f'{tmp}/list', '-vf',
                    'fps=8,split[a][b];[a]palettegen=max_colors=128:stats_mode=diff[p];[b][p]paletteuse=dither=none:diff_mode=rectangle',
                    out], check=True)
    print(out, len(shots), 'frames', round(shots[-1][0] - shots[0][0], 1), 's', Path(out).stat().st_size // 1024, 'KB')
