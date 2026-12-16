"""Build identical local and hosted clients from trusted project files only."""
from base64 import b64encode
import json
from plotly.offline import get_plotlyjs
from src.analytics.core import BASE,payload,INPUTS
UI=BASE/'src/ui'
FONTS=BASE/'src/visualization/fonts'

def signature():
    files=[BASE/'data/processed'/n for n in INPUTS]+list(UI.glob('*.js'))+list(UI.glob('*.css'))+list(FONTS.glob('*.ttf'))
    return tuple((p.name,p.stat().st_size,p.stat().st_mtime_ns) for p in files)

def build():
    data=json.dumps(payload(),allow_nan=False,separators=(',',':'),ensure_ascii=False).replace('<',r'\u003c')
    style=''
    for n in ['400Regular','700Bold']:
        font=b64encode((FONTS/f'DMSans_{n}.ttf').read_bytes()).decode()
        style+=f'@font-face{{font-family:DM;src:url(data:font/ttf;base64,{font});font-weight:{n[:3]};font-display:swap}}'
    style+=(UI/'style.css').read_text(encoding='utf8')
    client='\n'.join((UI/(name+'.js')).read_text(encoding='utf8') for name in ['base','overview','explore','detail','priority','main'])
    return f"""<!DOCTYPE html><html lang="id"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>EduBridge Indonesia · Akses pendidikan menengah</title>
<style>{style}</style></head><body><header id="header"></header><main id="main"></main><footer id="foot"></footer>
<dialog id="modal"></dialog><div id="tooltip" role="status" hidden></div>
<script>{get_plotlyjs()}</script><script>'use strict';const DATA={data};
{client}</script></body></html>"""
if __name__=='__main__':
    (BASE/'EduBridge.html').write_text(build(),encoding='utf8')
