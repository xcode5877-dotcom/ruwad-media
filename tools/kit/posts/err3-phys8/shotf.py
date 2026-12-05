import os
from playwright.sync_api import sync_playwright
F=[('1c3','s=1&c=3'),('1c2','s=1&c=2'),('1c1','s=1&c=1'),('1','s=1'),('2a','s=2&a=0'),('2','s=2'),('3','s=3'),('4a','s=4&a=0'),('4','s=4'),('5','s=5'),('6a','s=6&a=0'),('6','s=6'),('7','s=7'),('8','s=8')]
d=os.path.abspath('.')
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
    for k,q in F:
        pg.goto(f'file://{d}/err3-phys8.html?{q}'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
        pg.screenshot(path=f'out/f{k}.png')
    b.close()
