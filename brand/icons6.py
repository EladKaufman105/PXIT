# usage: LOGO=1|2|3 (G1/G2/G3) python3 icons5.py   (a = ט5a, b = ט5b). Writes icons/ and the in-app header mark.
import os, sys, urllib.parse, asyncio, re
sys.argv=['x']; exec(open('/tmp/claude-0/s/929468825361/scratchpad/w/lib6.py').read())
from playwright.async_api import async_playwright
OUT='/home/claude/pxit-repo/icons/'
def full(L,u): return J(L,u,VAR)
def fullbleed(scale):
    s=full(False,'p').replace('rx="112"','rx="0"').replace('rx="110.5"','rx="0"')
    i=s.index('<g transform="translate(-10,-10)">'); j=s.index('<rect x="1.5"')
    return s[:i]+f'<g transform="translate(256 256) scale({scale}) translate(-256 -256)">'+s[i:j]+'</g></svg>'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        async def render(name,svg,size,omit):
            pg=await b.new_page(viewport={'width':size,'height':size})
            await pg.set_content(f'<body style="margin:0;background:transparent"><img src="data:image/svg+xml;utf8,{urllib.parse.quote(svg)}" width="{size}" height="{size}" style="display:block">')
            await pg.wait_for_timeout(250); await pg.screenshot(path=OUT+name,omit_background=omit); await pg.close()
        a=full(False,'p')
        await render('icon-512.png',a,512,True); await render('icon-192.png',a,192,True)
        await render('favicon-32.png',a,32,True); await render('favicon-64.png',a,64,True)
        await render('icon-maskable-512.png',fullbleed(0.74),512,False)
        await render('apple-touch-icon.png',fullbleed(0.86),180,False)
        await b.close()
    m=mark(False,'hm',VAR)
    open('/home/claude/pxit-repo/brand/mark.svg','w').write(m)
    print(len(m))
asyncio.run(main())
