#!/usr/bin/env python3
"""Smoke test: every page opens, links resolve, search and walkthrough work, nothing overflows on a phone.  Run: python3 test/smoke.py [screenshot folder]"""
import sys,os,threading,http.server,functools
from playwright.sync_api import sync_playwright
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=root));threading.Thread(target=srv.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{srv.server_port}/';out=sys.argv[1] if len(sys.argv)>1 else None;bad=[]
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome')
    for name,w,h in(('phone',375,780),('desk',1200,850)):
        pg=b.new_page(viewport={'width':w,'height':h});pg.on('pageerror',lambda e:bad.append(f'js error {e}'));pg.on('response',lambda r:r.status>=400 and bad.append(f'{r.status} {r.url}'))
        pg.goto(url);ids=pg.evaluate("[...document.querySelectorAll('main>section')].map(s=>s.id)")
        for i in ids:
            pg.evaluate("i=>{location.hash=i}",i);pg.wait_for_timeout(60)
            if not pg.is_visible('#'+i): bad.append(f'{name} {i} hidden')
            o=pg.evaluate("document.documentElement.scrollWidth-innerWidth")
            if o>0: bad.append(f'{name} {i} overflows by {o}px')
            if out: pg.screenshot(path=f'{out}/{name}-{i}.png',full_page=True)
        bad+=[f'broken link {x}' for x in pg.evaluate("[...document.querySelectorAll('a[href^=\"#\"]')].map(a=>a.getAttribute('href')).filter(h=>h.length>1&&!document.getElementById(h.slice(1)))")]
        dup=pg.evaluate("(()=>{const s={};document.querySelectorAll('[id]').forEach(e=>s[e.id]=(s[e.id]||0)+1);return Object.keys(s).filter(k=>s[k]>1)})()")
        if dup: bad.append(f'duplicate ids {dup}')
        pg.fill('#q','siege');pg.wait_for_timeout(50)
        if pg.locator('#res a').count()<2: bad.append('search found too little')
        pg.keyboard.press('Enter');pg.evaluate("location.hash='walk'");pg.wait_for_timeout(60);pg.click('.wb .nx')
        if not pg.is_visible('.ws[data-s="2"]'): bad.append('walkthrough stuck')
        pg.evaluate("location.hash='troops'");pg.wait_for_timeout(60);pg.fill('#tq','elephants');n=pg.locator('#tt tr[data-f]:visible').count()
        if not 3<=n<=60: bad.append(f'troop filter {n}')
        pg.click('#theme')
        if out:
            pg.evaluate("location.hash='tax'");pg.wait_for_timeout(60);pg.screenshot(path=f'{out}/{name}-dark.png',full_page=True)
    b.close()
print('\n'.join(sorted(set(bad))) or 'All checks passed');sys.exit(bool(bad))
