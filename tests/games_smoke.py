"""Smoke tests: python3 tests/games_smoke.py  (needs: pip install playwright && playwright install chromium)"""
import functools, http.server, threading, sys, os
from playwright.sync_api import sync_playwright
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8766),functools.partial(http.server.SimpleHTTPRequestHandler,directory=root))
threading.Thread(target=srv.serve_forever,daemon=True).start()
B='http://127.0.0.1:8766'; fails=[]
def check(name,ok,info=''):
    print(('PASS ' if ok else 'FAIL ')+name+(' '+str(info) if info else '')); 
    if not ok: fails.append(name)
with sync_playwright() as p:
    b=p.chromium.launch()
    for vn,vp,touch in [('mobile',{'width':390,'height':844},True),('desktop',{'width':1280,'height':800},False)]:
        pg=b.new_context(viewport=vp,has_touch=touch).new_page(); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        for path in ['/','/games/rooftop-rush/','/games/neon-drift/','/games/gravity-lab/','/games/daily-cipher/']:
            pg.goto(B+path); pg.wait_for_timeout(300)
            check(f'{vn} {path} no overflow',pg.evaluate('document.documentElement.scrollWidth')<=vp['width'])
        check(f'{vn} no JS page errors',not errs,errs)
        # Daily Cipher gameplay: win, lose, restart, keyboard
        pg.goto(B+'/games/daily-cipher/?seed=t1'); sec=pg.evaluate('window.__dc.secret')
        for n in sec: pg.click(f'#pal button[data-i="{n}"]')
        pg.click('#go'); check(f'{vn} cipher win',('Cracked' in pg.inner_text('#status')),pg.inner_text('#status'))
        pg.click('#again'); check(f'{vn} cipher restart clears board',pg.inner_text('#status').startswith('New practice'))
        wrong=(sec[0]+1)%6
        for _ in range(8):
            for _ in range(4): pg.click(f'#pal button[data-i="{wrong}"]')
            pg.click('#go')
        check(f'{vn} cipher lose after 8 guesses','Out of guesses' in pg.inner_text('#status'),pg.inner_text('#status'))
        pg.goto(B+'/games/daily-cipher/?seed=t2'); pg.keyboard.press('1'); pg.keyboard.press('2'); pg.keyboard.press('Backspace'); pg.keyboard.press('3')
        pg.keyboard.press('Enter'); check(f'{vn} cipher keyboard + incomplete-guess guard','Pick 4' in pg.inner_text('#status'))
        pg.goto(B+'/games/daily-cipher/'); check(f'{vn} cipher links to 3 other games',pg.locator('.dc-global a[href^="/games/"]').count()==3)
    b.close()
print('FAILED: '+', '.join(fails) if fails else 'ALL PASSED'); sys.exit(1 if fails else 0)
