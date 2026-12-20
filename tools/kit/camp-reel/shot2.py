import sys, os
from playwright.sync_api import sync_playwright
here=os.path.dirname(os.path.abspath(__file__)); out=sys.argv[1]; os.makedirs(out,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
    for s in ['h1','h2','h3','h4','h5','h6','end2']:
        pg.goto(f'file://{here}/ov2.html?s={s}'); pg.wait_for_timeout(500)
        pg.screenshot(path=f'{out}/ov2-{s}.png', omit_background=(s!='end2'))
    b.close()
