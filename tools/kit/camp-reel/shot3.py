import sys,os,re
from playwright.sync_api import sync_playwright
here=os.path.dirname(os.path.abspath(__file__)); src=sys.argv[1]; out=sys.argv[2]; os.makedirs(out,exist_ok=True)
ids=sys.argv[3:] or re.findall(r'class="s(?: end)?" id="(\w+)"',open(f'{here}/{src}').read())
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
    for s in ids:
        pg.goto(f'file://{here}/{src}?s={s}'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(250)
        pg.screenshot(path=f'{out}/{s}.png',omit_background=True)
    b.close()
