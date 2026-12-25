import pathlib, json
from playwright.sync_api import sync_playwright
OUT = pathlib.Path.home()/'workspace/your_files/fort-myers-v4-2026-12-26'
OUT.mkdir(parents=True, exist_ok=True)
pages = [('home','/'),('ceiling','/ceiling-water-damage-fort-myers/'),('slab','/slab-leak-water-damage-fort-myers/'),('condo','/condo-water-damage-fort-myers/'),('contact','/contact/'),('areas','/service-areas/'),('privacy','/privacy-policy/')]
results=[]
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/home/hatch/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome')
    for name,path in pages:
        for label,w,h in [('desktop',1440,1000),('mobile',390,844)]:
            pg = b.new_page(viewport={'width':w,'height':h})
            pg.goto('http://127.0.0.1:8977'+path, wait_until='networkidle')
            pg.wait_for_timeout(600)
            m = pg.evaluate("""()=>{const h1=document.querySelector('h1');const r=h1.getBoundingClientRect();const cs=getComputedStyle(h1);
            const menu=document.querySelector('.menu-toggle');const mr=menu?menu.getBoundingClientRect():null;
            return {title:document.title,h1:h1.textContent.trim(),h1size:cs.fontSize,h1lines:Math.round(r.height/parseFloat(cs.lineHeight)),scrollW:document.documentElement.scrollWidth,innerW:innerWidth,menuRight:mr?Math.round(mr.right):null,body:getComputedStyle(document.body).fontSize}}""")
            pg.screenshot(path=str(OUT/f'{name}-{label}.png'))
            if name=='home' and label=='desktop':
                pg.evaluate("window.scrollTo(0,1400)"); pg.wait_for_timeout(900)
                pg.screenshot(path=str(OUT/'home-sections-desktop.png'))
                pg.evaluate("window.scrollTo(0,3200)"); pg.wait_for_timeout(900)
                pg.screenshot(path=str(OUT/'home-process-desktop.png'))
            results.append({'page':name,'view':label,**m})
            pg.close()
    b.close()
print(json.dumps(results,indent=1))
