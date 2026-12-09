"""Runs the Supabase schemas on a local Postgres 16 and tests every safety rule as the anon role. Needs: postgres installed, run as root: python3 tests/sql_safety_test.py"""
import subprocess,uuid
def sh(sql,role=None):
    pre=f"set role {role};" if role else ""
    r=subprocess.run(['su','postgres','-c','psql -X -q -d dc -v ON_ERROR_STOP=1 -At'],input=pre+sql,capture_output=True,text=True); return r.returncode==0,(r.stdout+r.stderr).strip()
subprocess.run(['su','postgres','-c','dropdb --if-exists dc; createdb dc'],capture_output=True)
sh("create role anon nologin;") if False else subprocess.run(['su','postgres','-c','psql -X -q -c "create role anon nologin"'],capture_output=True)
res=[]
def T(name,ok): res.append((name,ok)); print(('PASS ' if ok else 'FAIL ')+name)
for f in ['supabase/schema.sql','supabase/chat_schema.sql']:
    ok,out=sh(open(f).read()); T(f'{f} runs without errors',ok); 
    if not ok: print(out)
P=lambda: str(uuid.uuid4())
p1=P()
ins=lambda room,nick,body,pid,extra='':f"insert into public.messages(room,nickname,body,player_id{extra}) values('{room}','{nick}',$q${body}$q$,'{pid}'{',true' if extra else ''});"
ok,o=sh(ins('lobby','Player One','gg wp everyone!',p1),'anon'); T('valid message accepted',ok); print('   ',o) if not ok else None
for name,body in [('link blocked','check https://evil.example/x'),('www blocked','go to www.site'),('domain blocked','visit nice.io now'),('email blocked','mail me a@b.co'),('7-digit number blocked','call 9876543'),('201 chars blocked','x'*201),('empty blocked','')]:
    ok,o=sh(ins('lobby','Player One',body,P()),'anon'); T(name,(not ok) and 'check constraint' in o)
ok,_=sh(ins('lobby','Player One','normal score 1234 is ok',P()),'anon'); T('short numbers and plain text allowed',ok)
ok,o=sh(ins('lobby','x!','hello there',P()),'anon'); T('bad nickname rejected',(not ok) and 'check constraint' in o)
ok,o=sh(ins('badroom','Player One','hello there',P()),'anon'); T('unknown room rejected',(not ok) and 'check constraint' in o)
ok,_=sh(ins('lobby','Player One','hidden attempt',P(),',hidden'),'anon') if False else sh("insert into public.messages(room,nickname,body,player_id,hidden) values('lobby','Player One','sneaky',gen_random_uuid(),true);",'anon'); T('player cannot insert a pre-hidden row',(not ok) and 'row-level security' in _)
p2=P(); rr=[sh(ins('lobby','Spammer One',f'msg number {i}',p2),'anon') for i in range(7)]; T('rate limit: 6th message in 30s rejected',[x[0] for x in rr[:5]]==[True]*5 and (not rr[5][0]) and 'slow down' in rr[5][1])
p3=P(); a=sh(ins('lobby','Dup Player','same text here',p3),'anon')[0]; b=sh(ins('lobby','Dup Player','same text here',p3),'anon'); T('duplicate message in 60s rejected',a and (not b[0]) and 'duplicate' in b[1])
sh("insert into public.blocked_words values('zzbadword');"); ok,o=sh(ins('lobby','Player One','you zzbadword you',P()),'anon'); T('blocked-word list enforced',(not ok) and 'not allowed' in o)
ok,out=sh("select count(*) from public.messages;",'anon'); T('public can read visible messages',ok and int(out)>=1)
ok,_=sh("select * from public.reports;",'anon'); T('public cannot read reports',not ok)
ok,_=sh("update public.messages set hidden=true;",'anon'); T('public cannot edit messages',not ok)
ok,_=sh("delete from public.messages;",'anon'); T('public cannot delete messages',not ok)
ok,_=sh("select * from public.blocked_words;",'anon'); T('public cannot read the blocked-word list',not ok)
ok,mid=sh("select id from public.messages where body='gg wp everyone!';"); mid=int(mid)
rp=[P(),P(),P()]
ok1,_=sh(f"insert into public.reports(message_id,reporter_id) values({mid},'{rp[0]}');",'anon'); ok2,_=sh(f"insert into public.reports(message_id,reporter_id) values({mid},'{rp[0]}');",'anon'); T('same person cannot report twice',ok1 and not ok2)
_,n=sh(f"select count(*) from public.messages where id={mid} and not hidden;",'anon'); T('1 report: message still visible',n=='1')
sh(f"insert into public.reports(message_id,reporter_id) values({mid},'{rp[1]}');",'anon'); sh(f"insert into public.reports(message_id,reporter_id) values({mid},'{rp[2]}');",'anon')
_,n=sh(f"select count(*) from public.messages where id={mid} and not hidden;",'anon'); T('3 different reporters: message auto-hidden',n=='0')
ok,out=sh("select count(*) from public.scores;"); ok,_=sh("insert into public.scores(game,nickname,score,player_id) values('tower-stack','Ace Player',12,gen_random_uuid());",'anon'); T('leaderboard: valid score accepted',ok)
ok,o=sh("insert into public.scores(game,nickname,score,player_id) values('tower-stack','Ace Player',9999,gen_random_uuid());",'anon'); T('leaderboard: impossible score rejected',(not ok) and 'check constraint' in o)
ok,o=sh("update public.scores set score=1;",'anon'); T('leaderboard: public cannot edit scores',not ok)
print('FAILED:',[n for n,o in res if not o] or 'none')
