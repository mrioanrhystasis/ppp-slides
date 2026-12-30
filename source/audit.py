import sys, asyncio, glob
from playwright.async_api import async_playwright
JS = """
() => {
  const s = [...document.querySelectorAll('.slide')].find(x=>getComputedStyle(x).display!=='none');
  const body = s.querySelector('.body')||s;
  const br = body.getBoundingClientRect();
  let worst = 0, who = '';
  body.querySelectorAll('*').forEach(e => {
    if (e.closest('.ans') && getComputedStyle(e.closest('.ans')).display==='none') return;
    const r = e.getBoundingClientRect();
    if (r.height === 0) return;
    const over = r.bottom - br.bottom;
    if (over > worst) { worst = over; who = e.tagName + '.' + (e.className||'').toString().slice(0,30); }
  });
  return {title: (s.querySelector('h1')||{}).textContent, over: Math.round(worst), who};
}
"""
async def main(paths):
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1280,'height':720})
        for path in paths:
            import os; await pg.goto('file://'+os.path.abspath(path)); await pg.wait_for_timeout(300)
            n = await pg.evaluate('document.querySelectorAll(".slide").length')
            bad = []
            for i in range(n):
                await pg.evaluate(f'show({i})'); await pg.wait_for_timeout(60)
                r = await pg.evaluate(JS)
                if r['over'] > 2: bad.append((i+1, r['over'], r['who'], (r['title'] or '')[:50]))
            print(path.split('/')[-1], n, 'slides', 'OK' if not bad else '')
            for x in bad: print('   OVERFLOW slide', *x)
        await b.close()
paths = sys.argv[1:] or sorted(glob.glob('/home/claude/ppp/out/*.html'))
asyncio.run(main(paths))
