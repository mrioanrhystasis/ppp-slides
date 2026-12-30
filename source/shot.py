import sys, asyncio
from playwright.async_api import async_playwright
async def main(path, idxs, out):
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1280,'height':720})
        import os; await pg.goto('file://'+os.path.abspath(path)); await pg.wait_for_timeout(300)
        for i in idxs:
            await pg.evaluate(f'show({i})'); await pg.wait_for_timeout(150)
            await pg.screenshot(path=f'{out}_{i:02d}.png')
        await b.close()
path=sys.argv[1]; idxs=[int(x) for x in sys.argv[2].split(',')]; out=sys.argv[3]
asyncio.run(main(path,idxs,out))
