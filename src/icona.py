from playwright.sync_api import sync_playwright
import os
H=lambda n:f'''<style>@font-face{{font-family:P;src:url(file://{os.path.abspath("fonts")}/pacifico-latin-400-normal.woff2)}}@font-face{{font-family:B;src:url(file://{os.path.abspath("fonts")}/bebas-neue-latin-400-normal.woff2)}}
body{{margin:0;width:512px;height:512px;background:#fff;color:#1E7A4C;display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative;zoom:{n/512}}}body::after{{content:"";position:absolute;inset:14px;border:12px solid;border-radius:96px}}
.a{{font:126px/1.3 P}}.b{{font:29px B;letter-spacing:.16em;margin-top:2px}}.c{{font:44px P;margin-top:2px}}</style><div class=a>Velocci</div><div class=b>★ ROMA · EAT TO RUN ★</div><div class=c>food program</div>'''
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,f in ((512,'icon-512'),(192,'icon-192'),(180,'apple-touch-icon')):
        pg=b.new_page(viewport=dict(width=n,height=n)); open('/tmp/i.html','w').write('<meta charset=utf8>'+H(n)); pg.goto('file:///tmp/i.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(200); pg.screenshot(path=f'icons/{f}.png')
