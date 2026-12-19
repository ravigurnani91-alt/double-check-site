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
        for path in ['/','/games/rooftop-rush/','/games/neon-drift/','/games/gravity-lab/','/games/daily-cipher/','/games/tower-stack/','/games/fact-or-fake/','/games/echo-grid/']:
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
        pg.goto(B+'/games/daily-cipher/'); check(f'{vn} cipher links to 8 other games',pg.locator('.dc-global a[href^="/games/"]').count()==8)
    hp=b.new_context(viewport={'width':390,'height':844}).new_page(); hp.goto(B+'/')
    check('home: 9 challenge links',hp.locator('a[href^="https://wa.me/"]').count()==9)
    am=hp.locator('a[href*="amazon.in"]'); check('home: every Amazon link has tag vridhiink-21',am.count()>=15 and all('tag=vridhiink-21' in am.nth(i).get_attribute('href') for i in range(am.count())),am.count())
    check('home: disclosure present','Amazon Associate' in hp.inner_text('body'))
    # Tower Stack: perfects, slice, game over, restart (test mode freezes the slider)
    for vn,vp,touch in [('mobile',{'width':390,'height':844},True),('desktop',{'width':1280,'height':800},False)]:
        pg=b.new_context(viewport=vp,has_touch=touch).new_page(); pg.goto(B+'/games/tower-stack/?test=1')
        for _ in range(5): pg.evaluate('window.__ts.setX(85)'); pg.click('#drop')
        s=pg.evaluate('window.__ts.state'); check(f'{vn} stack 5 perfects',s['score']==5 and s['combo']==5 and not s['over'],s)
        pg.evaluate('window.__ts.setX(0)'); pg.click('#drop'); s=pg.evaluate('window.__ts.state'); check(f'{vn} stack slice narrows tower',s['score']==6 and s['w']<190 and s['combo']==0,s)
        pg.evaluate('window.__ts.setX(300)'); pg.click('#drop'); s=pg.evaluate('window.__ts.state'); check(f'{vn} stack miss = game over',s['over'],s)
        pg.click('#again'); s=pg.evaluate('window.__ts.state'); check(f'{vn} stack restart',s['score']==0 and not s['over'],s)
        pg.keyboard.press('Space'); check(f'{vn} stack keyboard drop',pg.evaluate('window.__ts.state')['score']==1)
        pg.goto(B+'/games/tower-stack/'); check(f'{vn} stack links to 8 other games',pg.locator('.dc-global a[href^="/games/"]').count()==8)
    for vn,vp,touch in [('mobile',{'width':390,'height':844},True),('desktop',{'width':1280,'height':800},False)]:
        pg=b.new_context(viewport=vp,has_touch=touch).new_page(); pg.goto(B+'/games/fact-or-fake/?test=1'); pg.click('#t')
        for _ in range(3):
            a=pg.evaluate('window.__fof.answer'); pg.click('#t' if a==1 else '#f'); pg.click('#next')
        s=pg.evaluate('window.__fof.state'); check(f'{vn} fof 3 correct = streak 3, score>0',s['streak']==3 and s['score']>0 and s['lives']==3,s)
        for i in range(3):
            a=pg.evaluate('window.__fof.answer'); pg.click('#f' if a==1 else '#t')
            if i<2: pg.click('#next')
        s=pg.evaluate('window.__fof.state'); check(f'{vn} fof 3 wrong = game over, streak reset',s['over'] and s['lives']==0 and s['streak']==0,s)
        check(f'{vn} fof explanation shown',len(pg.inner_text('#fb'))>20)
        pg.click('#again'); s=pg.evaluate('window.__fof.state'); check(f'{vn} fof restart',s['score']==0 and s['lives']==3 and not s['over'],s)
        pg.click('#t'); a=pg.evaluate('window.__fof.answer'); pg.keyboard.press('t' if a==1 else 'f'); check(f'{vn} fof keyboard answer',pg.evaluate('window.__fof.state')['score']>0)
    c=b.new_context(viewport={'width':390,'height':844}); c.add_init_script("if(!localStorage.getItem('seeded')){localStorage.setItem('seeded','1');localStorage.setItem('dc_stack_v1',JSON.stringify({best:12,ach:{first:1,ten:1}}));localStorage.setItem('dc_cipher_v1',JSON.stringify({played:3,wins:2,streak:2}));localStorage.setItem('dc_fof_v1',JSON.stringify({best:80,ach:{first:1}}));localStorage.setItem('dc_nick','Ravi Tester')}")
    pp=c.new_page(); pp.goto(B+'/profile/'); tx=pp.inner_text('#stats')
    check('profile shows seeded stats','12 floors' in tx and 'Streak: 2' in tx and '80 points' in tx,tx[:120]); check('profile shows nickname and achievements',pp.input_value('#nick')=='Ravi Tester' and 'Skyscraper' in pp.inner_text('#ach'))
    check('profile no overflow',pp.evaluate('document.documentElement.scrollWidth')<=390)
    pp.on('dialog',lambda d:d.accept()); pp.click('#reset'); check('profile reset clears data','No data yet' in pp.inner_text('#stats'))
    hp=b.new_context(viewport={'width':390,'height':844}).new_page(); hp.goto(B+'/'); check('home footer links privacy, about, profile',all(hp.locator(f'footer a[href="{u}"]').count()==1 for u in ['/privacy-policy.html','/about.html','/profile/']))
    check('privacy policy mentions local storage','local storage' in open(root+'/privacy-policy.html').read())
    # Older games now save progress (real play, mobile viewport)
    og=b.new_context(viewport={'width':390,'height':844}); pg=og.new_page(); pe=[]; pg.on('pageerror',lambda e:pe.append(str(e)))
    pg.goto(B+'/games/rooftop-rush/'); pg.click('#start')
    try: pg.wait_for_function("document.getElementById('dc-best').textContent.includes('Your best')",timeout=15000); ok=True
    except Exception: ok=False
    check('rooftop saves best score after a run',ok,pg.inner_text('#dc-best'))
    pg.goto(B+'/games/neon-drift/'); pg.click('#go')
    try: pg.wait_for_function("document.getElementById('dc-best').textContent.includes('Your best')",timeout=45000); ok=True
    except Exception: ok=False
    check('neon drift saves best score after a crash',ok,pg.inner_text('#dc-best'))
    pg.goto(B+'/games/gravity-lab/')
    for _ in range(6): pg.keyboard.press('ArrowRight')
    for _ in range(6): pg.keyboard.press('ArrowUp')
    pg.wait_for_timeout(300); check('gravity lab saves best moves for a cleared level','L1 = 12' in pg.inner_text('#dc-best'),pg.inner_text('#dc-best'))
    pg.goto(B+'/profile/'); tx=pg.inner_text('#stats'); check('profile lists all three older games','Rooftop Rush best' in tx and 'Neon Drift best' in tx and 'Gravity Lab' in tx)
    check('older games: no JS errors',not pe,pe)
    import glob,struct
    root_pages=[f for f in glob.glob(root+'/*.html') if os.path.basename(f) not in ('index.html','privacy-policy.html')]
    check('every archive page has exactly one DoubleCheck promo card',all(open(f).read().count('dc-promo -->')==1 for f in root_pages),len(root_pages))
    def dims(p):
        d=open(p,'rb').read(24); return struct.unpack('>II',d[16:24])
    check('share images exist with right size',dims(root+'/assets/og-1200x630.png')==(1200,630) and all(dims(root+'/assets/og-'+g+'.png')==(1200,630) for g in ['rooftop-rush','neon-drift','gravity-lab','daily-cipher','tower-stack','fact-or-fake']))
    check('home and games declare og:image + twitter card',all(('og:image"' in open(f).read() and 'summary_large_image' in open(f).read()) for f in [root+'/index.html']+glob.glob(root+'/games/*/index.html')))
    pp=b.new_context(viewport={'width':390,'height':844}).new_page(); pp.goto(B+'/ingredient-checker.html'); check('promo card visible, links work, no overflow on a skincare page',pp.locator('aside.dc-promo a').count()==4 and pp.evaluate('document.documentElement.scrollWidth')<=390)
    pp.locator('aside.dc-promo a').first.click(); pp.wait_for_timeout(300); check('promo link opens a game',('/games/fact-or-fake/' in pp.url) and 'utm_source=archive' in pp.url,pp.url)
    for vn,vp,touch in [('mobile',{'width':390,'height':844},True),('desktop',{'width':1280,'height':800},False)]:
        pg=b.new_context(viewport={'width':vp['width'],'height':vp['height']},has_touch=touch).new_page(); pg.goto(B+'/games/echo-grid/?test=1'); pg.click('#start')
        def wait_in(): pg.wait_for_function("window.__eg.state.phase==='input'",timeout=8000)
        for L in range(1,5):
            wait_in(); e=pg.evaluate('window.__eg'); order=[(s//3)*3+(2-s%3) if e['mirror'] else s for s in e['seq']]
            check(f'{vn} echo level {L} mirror flag correct',e['mirror']==(L==4),e['state'])
            for i in order: pg.click(f'#grid button[data-i="{i}"]')
        wait_in(); s=pg.evaluate('window.__eg.state'); check(f'{vn} echo cleared 4 levels incl. a mirror round',s['cleared']==4 and s['level']==5,s)
        st=pg.evaluate("JSON.parse(localStorage.getItem('dc_echo_v1'))"); check(f'{vn} echo saves best + mirror achievement',st['best']==4 and st['ach'].get('mir')==1,st)
        e=pg.evaluate('window.__eg'); wrong=[i for i in range(9) if i!=(e['seq'][0] if not e['mirror'] else (e['seq'][0]//3)*3+(2-e['seq'][0]%3))][0]
        pg.click(f'#grid button[data-i="{wrong}"]'); s=pg.evaluate('window.__eg.state'); check(f'{vn} echo wrong tile costs a life',s['lives']==2,s)
        for _ in range(2):
            wait_in(); e=pg.evaluate('window.__eg'); w=[i for i in range(9) if i!=(e['seq'][0] if not e['mirror'] else (e['seq'][0]//3)*3+(2-e['seq'][0]%3))][0]; pg.click(f'#grid button[data-i="{w}"]')
        s=pg.evaluate('window.__eg.state'); check(f'{vn} echo game over after 3 lives',s['phase']=='over' and s['lives']==0,s)
        pg.click('#start'); pg.wait_for_function("window.__eg.state.phase==='input'",timeout=8000); s=pg.evaluate('window.__eg.state'); check(f'{vn} echo restart',s['level']==1 and s['lives']==3,s)
    import re as _re
    srcs=[f for f in glob.glob(root+'/**/*.html',recursive=True) if _re.search(r"gtag\('event','game_start',\{[^}]*\bsource:",open(f).read())]
    check('analytics events do not use the reserved "source" parameter',not srcs,srcs)
    for vn,vp,touch in [('mobile',{'width':390,'height':844},True),('desktop',{'width':1280,'height':800},False)]:
        pg=b.new_context(viewport=vp,has_touch=touch).new_page(); U=B+'/games/number-forge/?test=1&puzzle=1,2,3,4,24'
        def M(a,op,c): pg.click(f'#tiles button[data-i="{a}"]'); pg.click(f'.ops button[data-op="{op}"]'); pg.click(f'#tiles button[data-i="{c}"]')
        pg.goto(U); M(0,'−',1); check(f'{vn} forge: subtraction below zero refused','below zero' in pg.inner_text('#status') and len(pg.evaluate('window.__nf.tiles'))==4)
        pg.click('.ops button[data-op="×"]'); pg.click('#tiles button[data-i="1"]'); check(f'{vn} forge: after a refused move the first tile stays selected, then merge works (1x2 -> 2)',pg.evaluate('window.__nf.tiles')==[2,3,4],pg.evaluate('window.__nf.tiles'))
        pg.click('#undo'); check(f'{vn} forge: undo restores tiles',pg.evaluate('window.__nf.tiles')==[1,2,3,4])
        pg.click('#hint'); check(f'{vn} forge: hint gives a step and is counted','Hint: try' in pg.inner_text('#status') and pg.evaluate('window.__nf.hints')==1,pg.inner_text('#status'))
        pg.goto(U); M(0,'+',1); M(0,'+',1); M(0,'+',1); check(f'{vn} forge: wrong ending is explained','ended on 10' in pg.inner_text('#status') and not pg.evaluate('window.__nf.solved'),pg.inner_text('#status'))
        pg.goto(U); M(0,'×',1); M(0,'×',1); M(0,'×',1); s=pg.evaluate('window.__nf')
        check(f'{vn} forge: solving reaches target with 3 stars','Solved' in pg.inner_text('#status') and '⭐⭐⭐' in pg.inner_text('#status') and s['solved'],pg.inner_text('#status'))
        st=pg.evaluate("JSON.parse(localStorage.getItem('dc_forge_v1'))"); check(f'{vn} forge: solved count saved',st.get('solved')==1,st)
        pg.goto(B+'/games/number-forge/?test=1'); d=pg.evaluate('window.__nf'); check(f'{vn} forge: daily puzzle is always solvable',d['solvable'] and d['daily'] and d['target'] not in d['nums'],d)
    for vn,vp,touch in [('mobile',{'width':390,'height':844},True),('desktop',{'width':1280,'height':800},False)]:
        pg=b.new_context(viewport=vp,has_touch=touch).new_page()
        def want(): c=pg.evaluate('window.__cc.card'); return c['i'] if c['rule']=='ink' else c['w']
        def good(): pg.click(f'#btns button:nth-child({want()+1})')
        pg.goto(B+'/games/color-clash/?test=1&time=20'); pg.click('#start')
        for _ in range(3): good()
        s=pg.evaluate('window.__cc.state'); check(f'{vn} clash: 3 correct = 30 points, combo 3',s['score']==30 and s['streak']==3,s)
        w=(want()+1)%4; pg.click(f'#btns button:nth-child({w+1})'); s=pg.evaluate('window.__cc.state'); check(f'{vn} clash: wrong answer resets combo and costs 3s',s['streak']==0 and s['penalty']==3 and 'Wrong' in pg.inner_text('#status'),s)
        while pg.evaluate('window.__cc.state.correct')<8: good()
        check(f'{vn} clash: rule flips to "word" after 8 correct',pg.evaluate('window.__cc.card.rule')=='word' and 'word' in pg.inner_text('#rule').lower(),pg.inner_text('#rule'))
        good(); check(f'{vn} clash: the flipped rule is scored by the word',pg.evaluate('window.__cc.state.correct')==9)
        pg.goto(B+'/games/color-clash/?test=1&time=2'); pg.click('#start'); good(); pg.wait_for_timeout(2600); s=pg.evaluate('window.__cc.state'); st=pg.evaluate("JSON.parse(localStorage.getItem('dc_clash_v1'))")
        check(f'{vn} clash: round ends when time runs out and best is saved',s['over'] and st['best']==10 and st['plays']==1,[s,st])
        check(f'{vn} clash: answers disabled and replay offered',pg.locator('#btns button:disabled').count()==4 and pg.is_visible('#start') and pg.is_visible('#share'))
        pg.click('#start'); s=pg.evaluate('window.__cc.state'); check(f'{vn} clash: replay starts fresh',s['score']==0 and not s['over'] and s['correct']==0,s)
        pg.keyboard.press(str(want()+1)); check(f'{vn} clash: keyboard answer works',pg.evaluate('window.__cc.state.score')==10)
    # Leaderboard (client logic against a mocked Supabase; SQL itself is NOT tested here)
    import json as J
    posts=[]
    def mk(on):
        c=b.new_context(viewport={'width':390,'height':844}); pg=c.new_page(); reqs=[]
        if on:
            pg.route('**/leaderboard-config.js',lambda r:r.fulfill(content_type='application/javascript',body='window.DC_CONFIG={supabaseUrl:"https://mock.supabase.co",anonKey:"anon"};'))
        def h(r):
            reqs.append(r.request.method)
            if r.request.method=='POST': posts.append(J.loads(r.request.post_data))
            r.fulfill(status=201 if r.request.method=='POST' else 200,content_type='application/json',body='[{"nickname":"Ace","score":9}]' if r.request.method=='GET' else '')
        pg.route('https://mock.supabase.co/**',h); return pg,reqs
    pg,reqs=mk(False); pg.goto(B+'/games/tower-stack/?test=1'); check('board hidden and no network when not configured',pg.is_hidden('#board') and not reqs,reqs)
    pg,reqs=mk(True); pg.goto(B+'/games/tower-stack/?test=1'); pg.wait_for_timeout(300)
    check('board visible and lists top scores when configured',pg.is_visible('#board') and 'Ace' in pg.inner_text('#board'))
    pg.fill('#nick','x'); pg.click('#board .save'); check('bad nickname rejected',('Nickname:' in pg.inner_text('#board .msg')))
    pg.fill('#nick','Player One'); pg.click('#board .save')
    pg.evaluate('window.__ts.setX(85)'); pg.click('#drop'); pg.evaluate('window.__ts.setX(0)'); pg.click('#drop'); pg.evaluate('window.__ts.setX(300)'); pg.click('#drop'); pg.wait_for_timeout(400)
    check('score posted after game over',len(posts)==1 and posts[0]['game']=='tower-stack' and posts[0]['score']==2 and posts[0]['nickname']=='Player One' and 'player_id' in posts[0],posts)
    # Lobby chat against a mocked Supabase
    def lob(enabled):
        c=b.new_context(viewport={'width':390,'height':844}); pg=c.new_page(); log={'get':[],'post':[]}
        if enabled: pg.route('**/leaderboard-config.js',lambda r:r.fulfill(content_type='application/javascript',body='window.DC_CONFIG={supabaseUrl:"https://mock.supabase.co",anonKey:"anon",chatEnabled:true};'))
        def h(r):
            q=r.request
            if q.method=='GET': log['get'].append(q.url); r.fulfill(status=200,content_type='application/json',body=J.dumps([{'id':2,'nickname':'Bad Guy','body':'hi','player_id':'bbbbbbbb-0000-4000-8000-000000000002'},{'id':1,'nickname':'Ace','body':'hello <img src=x onerror=alert(1)>','player_id':'aaaaaaaa-0000-4000-8000-000000000001'}]))
            else: log['post'].append((q.url.split('/')[-1],J.loads(q.post_data))); r.fulfill(status=201,content_type='application/json',body='')
        pg.route('https://mock.supabase.co/**',h); return pg,log
    pg,log=lob(False); pg.goto(B+'/lobby/'); pg.wait_for_timeout(300); check('lobby disabled: shows opening-soon, no network',pg.is_visible('#off') and pg.is_hidden('#on') and not log['get'] and not log['post'])
    pg,log=lob(True); pg.goto(B+'/lobby/'); pg.wait_for_timeout(500)
    check('lobby enabled: lists messages, rendered as text (no HTML injection)',pg.is_visible('#on') and 'Ace' in pg.inner_text('#list') and pg.locator('#list img').count()==0)
    pg.fill('#body','hello friends'); pg.click('#send'); check('lobby: refuses to send without a nickname','nickname first' in pg.inner_text('#msg') and not log['post'])
    pg.fill('#nick','Tester One'); pg.click('#savenick'); pg.fill('#body','visit evil.com now'); pg.click('#send'); check('lobby: blocks links before sending','not allowed' in pg.inner_text('#msg') and not log['post'])
    pg.fill('#body','call 9876543210'); pg.click('#send'); check('lobby: blocks phone numbers before sending','not allowed' in pg.inner_text('#msg') and not log['post'])
    pg.fill('#body','hello friends'); pg.click('#send'); pg.wait_for_timeout(300); p=[x for x in log['post'] if x[0]=='messages']
    check('lobby: posts a valid message with room, nickname and player id',len(p)==1 and p[0][1]['body']=='hello friends' and p[0][1]['room']=='lobby' and p[0][1]['nickname']=='Tester One' and 'player_id' in p[0][1],p)
    pg.fill('#body','again quickly'); pg.click('#send'); check('lobby: client-side slow-down between messages','Slow down' in pg.inner_text('#msg'))
    pg.locator('#list .m').nth(0).locator('button',has_text='Report').click(); pg.wait_for_timeout(300); r=[x for x in log['post'] if x[0]=='reports']
    check('lobby: Report sends the message id',len(r)==1 and r[0][1]['message_id'] in (1,2),r)
    n0=pg.locator('#list .m').count(); pg.locator('#list .m').nth(0).locator('button',has_text='Block').click(); check('lobby: Block hides that player',pg.locator('#list .m').count()==n0-1)
    pg.reload(); pg.wait_for_timeout(500); check('lobby: block persists after reload',pg.locator('#list .m').count()==n0-1)
    pg.select_option('#room','neon-drift'); pg.wait_for_timeout(300); check('lobby: switching room loads that room',any('room=eq.neon-drift' in u for u in log['get']))
    b.close()
print('FAILED: '+', '.join(fails) if fails else 'ALL PASSED'); sys.exit(1 if fails else 0)
