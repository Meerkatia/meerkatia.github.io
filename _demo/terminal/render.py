"""Render the recorded PTY output, preserving timing to the nearest tenth."""
import json, re
from pathlib import Path
import pyte
from PIL import Image, ImageDraw, ImageFont

folder = Path(__file__).resolve().parents[2]/'assets/terminal'
regular=ImageFont.truetype('DejaVuSansMono.ttf',22)
bold=ImageFont.truetype('DejaVuSansMono-Bold.ttf',22)
small=ImageFont.truetype('DejaVuSansMono.ttf',18)
names={'claude':'Claude Code','codex':'Codex CLI','arche':'arche','fons':'fons','de-arsenal':'de arsenal','guardmeerkat':'guardmeerkat'}

def frame(view,name):
    im=Image.new('RGB',(1110,104+31*view.lines),'#16232e')
    pen=ImageDraw.Draw(im)
    pen.rectangle((0,0,1110,65),fill='#213441')
    pen.rounded_rectangle((34,16,76,50),radius=7,fill='#ffbe85')
    pen.text((42,18),'>_',font=bold,fill='#16232e')
    pen.text((92,18),names[name],font=bold,fill='#fff5ea')
    pen.text((1070,33),'meerkatia  /  bash',font=small,fill='#b7cbd5',anchor='rm')
    for i,row in enumerate(view.display):
        line=row.rstrip()
        ink='#d1dfe6'
        if line.startswith('$'): ink='#ffcb99'
        elif any(x in line for x in ['NO-GO','critical','Secret exposed']): ink='#ff947f'
        elif any(x in line for x in ['Installed plugin','Added plugin','159.49','176.49','inferred','2   2','Added marketplace']): ink='#7fe2bc'
        pen.text((36,86+31*i),line,font=regular,fill=ink)
    x,y=36+view.cursor.x*regular.getlength('a'),90+view.cursor.y*31
    pen.rectangle([x,y,x+10,y+21],fill='#ffbe85')
    return im

for path in folder.glob('*.cast'):
    head,*events=map(json.loads,path.read_text().splitlines())
    view=pyte.Screen(head['width'],max(head['height'], {'guardmeerkat':23, 'de-arsenal':24,'fons':17}.get(path.stem,0)))
    stream=pyte.Stream(view)
    times=[]; frames=[]
    for t,_,data in events:
        stream.feed(re.sub(r'\x1b\[[<>][\d;]*[a-zA-Z]','',data))
        tick=round(t*10)*100
        if times and times[-1]==tick: frames.pop(); times.pop()
        times.append(tick);frames.append(frame(view,path.stem))
    frames[-1].save(path.with_suffix('.png'))
    delays=[b-a for a,b in zip(times,times[1:])]+[3600]
    frames[0].save(path.with_suffix('.gif'),save_all=True,append_images=frames[1:],duration=delays,loop=0,optimize=True)
    print(path.stem,len(frames),sum(delays),flush=True)
