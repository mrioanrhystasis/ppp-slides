import sys, os, re, asyncio
from playwright.async_api import async_playwright
async def main(path):
    errs=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1280,'height':720})
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: errs.append(m.text) if m.type=='error' and 'youtube' not in m.text and 'net::' not in m.text and 'fonts' not in m.text else None)
        await pg.goto('file://'+os.path.abspath(path)); await pg.wait_for_timeout(400)
        n=await pg.evaluate('slides.length')
        # page order
        pages=await pg.evaluate('''[...document.querySelectorAll('.slide')].map(s=>{const b=s.querySelector('.page b');return b?parseInt(b.textContent.replace(/\\D/g,'')):null})''')
        seq=[x for x in pages if x]
        print('pages', seq, 'in order:', seq==sorted(seq))
        for i in range(n):
            await pg.evaluate(f'show({i})'); await pg.wait_for_timeout(60)
            await pg.evaluate('''()=>{const s=slides[cur];s.querySelectorAll('button').forEach(b=>{try{b.click()}catch(e){console.error('click '+e)}});}''')
            await pg.wait_for_timeout(60)
            # click on predict svg
            await pg.evaluate('''()=>{const s=slides[cur];const sv=s.querySelector('svg.predict');if(sv){sv.dispatchEvent(new MouseEvent('click',{bubbles:true,clientX:400,clientY:300}))}}''')
        # timer
        await pg.evaluate('show(2)'); await pg.keyboard.press('t'); await pg.wait_for_timeout(1500)
        t=await pg.evaluate('''()=>{const d=slides[cur].querySelector('.t-digits');return d?d.textContent:null}''')
        print('timer after 1.5s:', t)
        await pg.keyboard.press('p'); await pg.wait_for_timeout(300)
        await pg.keyboard.press('a'); await pg.keyboard.press('n'); await pg.keyboard.press('g')
        await pg.wait_for_timeout(300)
        await b.close()
    print('errors:', errs[:10] if errs else 'none')
asyncio.run(main(sys.argv[1]))
