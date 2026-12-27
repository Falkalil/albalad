"""أيقونة اللعبة: روشان مضيء ليلًا، رسم أصلي بالكود. python3 tools/icon.py يكتب icon-*.png في الجذر"""
import os
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def lat(x,y,w,h,n):
    s=w/n;o=''.join(f'<path d="M{x+i*s:.1f} {y}V{y+h}"/>' for i in range(1,n))
    m=round(h/s);return o+''.join(f'<path d="M{x} {y+j*h/m:.1f}H{x+w}"/>' for j in range(1,m))
win=''.join(f'<rect x="{x}" y="204" width="68" height="112" rx="4" fill="url(#g)"/><g stroke="#6b3418" stroke-width="5">{lat(x,204,68,112,4)}</g>' for x in(144,222,300))
ART=f'''<rect x="118" y="96" width="276" height="26" rx="5" fill="#a65a2c"/><path d="M130 122H382L394 150H118Z" fill="#7a3d1c"/>
{''.join(f'<path d="M{118+i*23} 150h23l-11.5 20z" fill="#b8692f"/>' for i in range(12))}
<rect x="128" y="172" width="256" height="222" fill="#8a4722"/><rect x="128" y="172" width="256" height="18" fill="#a65a2c"/>{win}
<rect x="118" y="326" width="276" height="16" fill="#b8692f"/>{''.join(f'<rect x="{144+i*78}" y="352" width="68" height="32" rx="3" fill="#6b3418"/><path d="M{178+i*78} 356l12 12-12 12-12-12z" fill="#c98243"/>' for i in range(3))}
<path d="M118 394H394L352 428H160Z" fill="#6b3418"/>'''
def svg(px,scale,rx):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{px}" height="{px}" viewBox="0 0 512 512"><defs><linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#12544a"/><stop offset="1" stop-color="#1f7a6b"/></linearGradient><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe3a0"/><stop offset="1" stop-color="#f5a83c"/></linearGradient></defs><rect width="512" height="512" rx="{rx}" fill="url(#b)"/><g transform="translate(256 256) scale({scale}) translate(-256 -262)">{ART}</g></svg>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None);g=b.new_page()
    for n,px,sc,rx in(('192',192,1.12,96),('512',512,1.12,96),('180',180,1.02,0),('mask',512,.86,0)):
        g.set_viewport_size(dict(width=px,height=px));g.set_content('<style>*{margin:0}svg{display:block}</style>'+svg(px,sc,rx));g.screenshot(path=f'{R}/icon-{n}.png',omit_background=True)
    b.close()
