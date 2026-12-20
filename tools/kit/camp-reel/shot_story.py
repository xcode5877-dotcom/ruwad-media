import os
from playwright.sync_api import sync_playwright
here=os.path.dirname(os.path.abspath(__file__)); out=os.path.abspath(here+'/../../../camps/winter-2026/lab')
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
    for s in 'abc':
        pg.goto(f'file://{here}/story.html?s={s}'); pg.wait_for_timeout(600)
        pg.screenshot(path=f'{out}/camp-story-{s}.jpg', type='jpeg', quality=90)
    b.close()
