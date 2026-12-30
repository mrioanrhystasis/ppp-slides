import sys, asyncio, os
sys.path.insert(0,'/home/claude/ppp')
import diagrams
from playwright.async_api import async_playwright
names = sys.argv[1:]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1200,'height':700})
        for n in names:
            fn=getattr(diagrams,n); svg=fn()
            html=f'<html><body style="margin:0;background:#1F2233"><div style="width:1200px;height:700px;display:flex;align-items:center;justify-content:center">{svg}</div></body></html>'
            html=html.replace('width="100%" height="100%"','style="max-width:1200px;max-height:700px"',1)
            open('/tmp/d.html','w').write(html); await pg.goto('file:///tmp/d.html'); await pg.wait_for_timeout(200)
            await pg.screenshot(path=f'/tmp/dg_{n}.png')
        await b.close()
asyncio.run(main())
