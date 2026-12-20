import sys, os
from playwright.sync_api import sync_playwright
here=os.path.dirname(os.path.abspath(__file__)); out=sys.argv[1] if len(sys.argv)>1 else here+'/out'
os.makedirs(out,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
    for s in ['s1','s2','s3','s4','s5','s6','end']:
        pg.goto(f'file://{here}/ov.html?s={s}'); pg.wait_for_timeout(500)
        pg.screenshot(path=f'{out}/ov-{s}.png', omit_background=(s!='end'))
    b.close()
