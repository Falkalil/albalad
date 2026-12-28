"""مطاردات عصام: لاعب آلي يكمل المهمات الثلاث، ويتأكد من الإمساك والإعادة والقفل.  python3 tools/test/extra/chase.py المجلد_الناتج"""
import os,sys,threading,http.server,functools
from playwright.sync_api import sync_playwright as PW
R=os.path.abspath(__file__).split('/tools/test/')[0];O=sys.argv[1]+'/';os.makedirs(O,exist_ok=True);E=[]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=S.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{S.server_port}/'
JS="""window.BOT=(()=>{const G=__g,R=()=>{G.POST_.cut();for(let i=0;i<8;i++)G.rend()};let tt=0;const T=(n,d=.05)=>{for(let i=0;i<n;i++){tt+=d;G.tick(d,tt)}};
 const face=(x,y)=>{G.P.yaw=Math.atan2(-(x-G.P.x),y-G.P.y)};
 // يهرب: كل ثانيتين يختار نقطة بعيدة عنه وبعيدة عن الحراس
 let F=null,ft=0,goal=null;const flee=()=>{ft-=.05;if(ft<=0||!goal||Math.hypot(goal[0]-G.P.x,goal[1]-G.P.y)<2){ft=3;const A=G.fld(G.P.x,G.P.y,60);let b=null,bs=-1e9;for(let i=0;i<260;i++){const c=A.q[Math.random()*A.m|0],d=A.D[c];if(d<25)continue;const x=c%A.n+A.x0-1076+.5,y=(c/A.n|0)+A.y0-976+.5;let m=1e9;for(const g of G.GD.L)m=Math.min(m,Math.hypot(g.x-x,g.y-y));const g0=G.GD.L[0],s=m+(G.eyeLine(G.P.x,G.P.y,x,y)?-20:0)-d*.2;if(s>bs){bs=s;b=[x,y]}}goal=b;F=b&&G.fld(b[0],b[1],110)}const n=F&&G.fNext(F,G.P.x,G.P.y);if(n)face(...n);G.I.my=1;G.I.run=true};
 const to=(x,y)=>{if(!to.F||to.k!==x+','+y||G.fAt(to.F,G.P.x,G.P.y)<0){to.k=x+','+y;to.F=G.fld(x,y,520)}const n=G.fNext(to.F,G.P.x,G.P.y);if(n)face(...n);G.I.my=1;G.I.run=true};
 return {R,T,flee,to,talk:()=>!document.getElementById('talk').hidden,ok:()=>document.getElementById('ty').click(),no:()=>document.getElementById('tx').click(),title:()=>document.getElementById('tn').textContent}})()"""
with PW() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_context(viewport=dict(width=390,height=780),has_touch=True,service_workers='block').new_page();g.set_default_timeout(200000)
    g.on('pageerror',lambda e:E.append((e.stack or str(e))[:500]));g.on('console',lambda m:E.append(m.text[:900]) if (m.type=='error' or 'guard' in m.text) and 'ERR_FAILED' not in m.text else None)
    g.route('**/*',lambda r:r.continue_() if r.request.url.startswith((U,'data:','blob:')) else r.abort())
    g.add_init_script("window.requestAnimationFrame=f=>0;window.__fast=1;window.__nd=1")
    J=lambda s:g.evaluate("async()=>{const G=__g,B=window.BOT,GD=G.GD,z=ms=>new Promise(r=>setTimeout(r,ms));"+s+"}")
    shot=lambda k:g.screenshot(path=O+k+'.png')
    g.goto(U+'index.html');g.wait_for_selector('#start:not([hidden])');g.wait_for_function('window.__late',polling=300);g.click('#go');g.evaluate(JS)
    J("G.DAY.auto=false;G.setHour(16);document.getElementById('bMis').click()");print('العم صالح يرى مهمات عصام؟',J("return document.getElementById('ml').textContent.includes('الكرة الطائشة')"));J("document.getElementById('mq').click();await G.setWho('essam');document.getElementById('bMis').click()");J("document.getElementById('ml').firstElementChild.scrollIntoView()");shot('0menu');J("document.getElementById('mq').click()")
    print('بداية 1',J("await G.chGo('ess1');return G.MS.now&&G.MS.text()"))
    J("const s=G.MS.now.m.steps[0];G.P.x=s.x+9;G.P.y=s.y;B.T(5);for(let i=0;i<200&&G.MS.now&&G.MS.now.i===0;i++){B.to(s.x,s.y);B.T(1)}G.I.my=0;B.T(8);B.R()");shot('1spot');print('حراس',J("return GD.L.map(g=>[g.st,+Math.hypot(g.x-G.P.x,g.y-G.P.y).toFixed(1)])"))
    print('واقف: ',J("let t=0;while(!B.talk()&&t<60){B.T(1);t+=.05}return {t:+t.toFixed(1),title:B.title()}"));J("B.R()");shot('2caught')
    # الأمام: صورة للحراس وهم يركضون
    J("B.ok();await z(300);G.I.my=0;B.T(22);const g=GD.L[0];if(g){G.P.yaw=Math.atan2(-(g.x-G.P.x),g.y-G.P.y);G.P.pitch=0;B.T(1);G.HA.yaw=G.P.yaw+Math.PI;B.R()}");shot('3run')
    r=J("""const o=[];for(let k=0;k<8;k++){B.ok();await z(50);if(!G.MS.now)await G.chGo('ess1',{i:1,x:G.MS.list.find(m=>m.id==='ess1').steps[0].x,y:G.MS.list.find(m=>m.id==='ess1').steps[0].y});let t=0,mn=99;while(!B.talk()&&G.MS.now&&G.MS.now.i===1&&t<150){B.flee();B.T(1);t+=.05;mn=Math.min(mn,GD.mn||99)}o.push([B.talk()?'أُمسك':t>=150?'طال':'أفلت',+t.toFixed(0),+mn.toFixed(1)]);if(G.MS.now){G.MS.now=null;B.T(2)}}return o""");print('هروب آلي',r)
    def play(id):
        return J("const id='"+id+"'"+""";B.ok();await z(30);if(G.MS.now){G.MS.now=null;B.T(2)}await G.chGo(id);let t=0,c=0;const log=[];let li=-1;while(t<900){t+=.05;if(B.talk()){if(B.title().includes('أكملت')){return {ok:1,t:t|0,c,pts:G.MS.points,log}}c++;if(c>12)break;B.ok();await z(20);continue}const N=G.MS.now;if(!N){B.T(1);await z(5);continue}if(N.i!==li){li=N.i;log.push([li,t|0])}const s=N.m.steps[N.i],q=G.MS.target(G.P);if(GD.hot&&(s.do==='lose'||s.hid))B.flee();else if(q)B.to(q.x,q.y);else B.flee();B.T(1);if(!(Math.round(t*20)%1200))log.push([N.i,t|0,GD.hot,GD.seen,G.P.x|0,G.P.y|0,+G.V.sp.toFixed(1),GD.L.map(g=>g.st[0]+(Math.hypot(g.x-G.P.x,g.y-G.P.y)|0)).join()])}return {ok:0,t:t|0,c,now:G.MS.now&&[G.MS.now.i,G.MS.now.got.size],d:G.MS.now&&G.MS.target(G.P)&&Math.hypot(G.MS.target(G.P).x-G.P.x,G.MS.target(G.P).y-G.P.y),log}""")
    print('مهمة 1',play('ess1'));shot('4pass')
    print('مهمة 2',play('ess2'))
    # صورة التسلل ليلًا
    J("B.no();if(B.talk())B.ok();await z(30);if(G.MS.now){G.MS.now=null;B.T(2)}const h=G.lm.find(l=>l.n==='بيت باخش');G.P.x=h.s[0];G.P.y=h.s[1];await G.chGo('ess2');G.GDV.see=0;G.GDV.near=0;const s=G.MS.now.m.steps[0].points[0];let b=null;B.T(60);const g=GD.L[0];{const A=G.fld(g.x,g.y,9);for(let i=A.m-1;i>0;i--){const c=A.q[i],x=c%A.n+A.x0-1076+.5,y=(c/A.n|0)+A.y0-976+.5;if(G.eyeLine(x,y,g.x,g.y)){G.P.x=x;G.P.y=y;break}}}g.wt=9;g.a=Math.atan2(G.P.x-g.x,-(G.P.y-g.y))+.5;g.F=null;G.P.yaw=Math.atan2(-(g.x-G.P.x),g.y-G.P.y);G.P.pitch=.0;B.T(4);G.P.yaw=Math.atan2(-(g.x-G.P.x),g.y-G.P.y);B.T(1);B.R()");shot('5night')
    J("const g=GD.L[0],c=G.cam;c.position.set(g.x+Math.sin(g.a+.35)*2.3,1.5,-g.y+Math.cos(g.a+.35)*2.3);c.lookAt(g.x,1.15,-g.y);B.R();G.GDV.see=32;G.GDV.near=4.2");shot('6guard')
    print('مهمة 3',play('ess3'));shot('7end')
    print('إعادة بلا مكافأة',J("B.no();if(B.talk())B.ok();await z(20);if(G.MS.now){G.MS.now=null;B.T(2)}const p=G.MS.points;await G.chGo('ess1');G.MS.now.i=2;G.MS.next();return [p,G.MS.points,[...G.MS.done]]"))
    print('زمن المطاردة لكل خطوة (مللي)',J("B.ok();await z(20);if(G.MS.now){G.MS.now=null;B.T(2)}await G.chGo('ess3');GD.hot=true;for(const g of GD.L)g.st='chase';GD.lk=[G.P.x,G.P.y];const t=performance.now();for(let i=0;i<200;i++){GD.hid=0;G.chTick(.016)}return +((performance.now()-t)/200).toFixed(2)"))
    J("await G.setWho('hero');B.T(3)");print('التبديل يلغي المطاردة',J("return [!G.MS.now,GD.L.length]"))
    b.close()
print('أخطاء:',E or 'لا شيء');sys.exit(bool(E))
