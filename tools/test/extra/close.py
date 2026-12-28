"""لقطات قريبة بكاميرا حرة: وجوه وقماش وسيارات وأشجار، للمقارنة قبل وبعد.
  python3 tools/test/extra/close.py out "الاسم;x,y أو معلم;ساعة;كود جافاسكربت يعيد [كاميرا xyz، هدف xyz، زاوية]"  (y شمالًا، z ارتفاع)
  أو بلا قائمة: المجموعة الافتراضية. GAME=مجلد نسخة أخرى"""
import os,sys,time,threading,http.server,functools,base64
from playwright.sync_api import sync_playwright as PW
R=os.path.abspath(__file__).split('/tools/test/')[0];R=os.environ.get('GAME',R);O=sys.argv[1]+'/';os.makedirs(O,exist_ok=True)
A=[a for a in sys.argv[2:] if not a.startswith('--')];W,Hh=map(int,next((a[5:] for a in sys.argv if a.startswith('--sz=')),'1100x620').split('x'));CQ=next((int(a[5:]) for a in sys.argv if a.startswith('--cq=')),-1)
CAR="const c=G.PARK.filter(c=>!c.gone).sort((a,b)=>Math.hypot(a.x-G.P.x,a.y-G.P.y)-Math.hypot(b.x-G.P.x,b.y-G.P.y))[%d];const C=Math.cos(c.a),S=Math.sin(c.a),at=(u,v)=>[c.x+C*u-S*v,c.y+S*u+C*v];const a=at(%s);G.P.x=c.x+30;return [[...a,1.35],[c.x,c.y,.75],46]"
TYP=lambda n,k,c,uv:(n,10,"const q=G.PARK.filter(c=>!c.gone).sort((a,b)=>Math.hypot(a.x-G.P.x,a.y-G.P.y)-Math.hypot(b.x-G.P.x,b.y-G.P.y))[0];q.type='%s';q.paint=q.paint.clone().set('%s').convertSRGBToLinear();"%(k,c)+(CAR%(0,uv)))
MAN="const f=G.hero;const a=G.HA.yaw+%s;return [[G.P.x-Math.sin(a)*%s,G.P.y+Math.cos(a)*%s,%s],[G.P.x,G.P.y,%s],%s]"
FOLK="const L=[];for(const o of [...G.folk]){const d=Math.hypot(o.x-G.P.x,o.y-G.P.y);if(d>1.5)L.push([d,o])}L.sort((a,b)=>a[0]-b[0]);const o=L[%d][1],a=(o.a||0);G.P.x+=0;return [[o.x-Math.sin(a)*%s,o.y+Math.cos(a)*%s,1.62],[o.x,o.y,1.5],34]"
D={'car1':('باب مكة',10,CAR%(0,'4.6,3.2')),'car2':('باب مكة',17.4,CAR%(2,'-4.6,3.0')),'car3':('باب مكة',21,CAR%(1,'4.8,-3.0')),
'face':('بيت نصيف',9,MAN%('3.45','.95','.95','1.64','1.58','30')),'body':('بيت نصيف',9,MAN%('2.7','3.2','3.2','1.5','.95','38')),'back':('بيت نصيف',16.5,MAN%('.5','2.6','2.6','1.6','1.15','38')),
'folk':('سوق العلوي',10,FOLK%(0,'1.8','1.8')),'tree':('شارع قابل',10,"return [[G.P.x+3,G.P.y+3,1.7],[G.P.x+16,G.P.y+20,4],50]")}
NEAR=lambda ks,n,ang,d,f:"const o=[...G.folk].filter(o=>%s.includes(o.k)&&!o.haj&&!o.e).map(o=>[Math.hypot(o.x-G.P.x,o.y-G.P.y),o]).sort((a,b)=>a[0]-b[0])[%d][1],a=(o.a||0)+%s;return [[o.x-Math.sin(a)*%s,o.y+Math.cos(a)*%s,1.6],[o.x,o.y,1.45],%s]"%(ks,n,ang,d,d,f)
PORT=lambda k,h=9:('بيت نصيف',h,"const o=[...G.folk].filter(o=>o.k==='%s'&&!o.haj&&!o.e&&!o.run).map(o=>[Math.hypot(o.x-G.P.x,o.y-G.P.y),o]).sort((a,b)=>a[0]-b[0])[0][1];Object.assign(o,{still:1,x:-2,y:-138,w:0,tk:.3,tz:0,tt:0,id:o.id||0.3,a0:0,a:0});const H=/boy|girl/.test(o.k)?1.22:1.6;if(window.__po)window.__po.x=window.__po.hx=9999;window.__po=o;o.hx=-2;o.hy=-138;G.P.x=-2.3;G.P.y=-139.4;G.ACT_();if(!G.ACT.includes(o))G.ACT.push(o);return [[-2.35,-139.36,H+.03],[-2,-138,H],21]"%k)
D.update({'q_'+k:PORT(k) for k in 'red white old bare boy girl abaya niqab taupe work casual hood'.split()})
GEST=lambda c,fr,ks:('بيت نصيف',9,"const K=%s;const ks=K.map(k=>[...G.folk].find(o=>o.k===k&&!o.haj&&!o.e&&!o.run&&o.still&&!o.sit));if(window.__gs)for(const o of window.__gs)o.x=o.hx=9999;window.__gs=ks;G.P.x=-2;G.P.y=-141.2;ks.forEach((o,i)=>{Object.assign(o,{x:-4.4+i*.95,y:-138,hx:-4.4+i*.95,hy:-138,a:0,a0:0,ph:0,gr:[0,0,1],shop:undefined,tag:1})});G.ACT_();for(const o of ks){if(!G.ACT.includes(o))G.ACT.push(o);const F=/abaya|niqab|taupe|girl/.test(o.k),n=(F?'f':'')+'%s',c=(G.GES.c[n]||G.GES.c['ftalk1']);o.gc=n;o.g0=c[0];o.gl=1e9;o.gf=c[1]*%s;o.gw=1;o.gx=0;o.gm='talk';}return [[-2,-142.4,1.5],[-2,-138,1.0],42]"%(ks,c,fr))
D.update({f'g_{c}_{int(fr*100)}':GEST(c,fr,ks) for c in('talk1','talk2','look1') for fr in(.2,.35,.6,.75) for ks in("['red','white','bare','abaya','taupe','work']",)})
D.update(g_phone=GEST('phone',.5,"['red','white','casual','bare','hood','work']"),g_kid=GEST('talk1',.35,"['boy','girl','old','niqab','casual','hood']"))
D.update(f2=('بيت نصيف',16,NEAR("['red','white','old']",1,.3,1.4,36)),f3=('شارع قابل',10,NEAR("['casual','work','boy']",0,.3,1.6,38)),sedan=TYP('باب مكة','sedan','#e9e9e6','4.6,3.2'),suv=TYP('باب مكة','suv','#24262a','4.6,3.2'),pick=TYP('باب مكة','pickup','#9da1a5','4.9,3.2'),van=TYP('باب مكة','van','#dcdcd8','4.6,3.2'),hatch=TYP('باب مكة','hatch','#7b2320','4.2,3.0'),classic=TYP('باب مكة','classic','#2f4a63','4.4,3.0'),sedanb=TYP('باب مكة','sedan','#131417','-4.4,3.2'),suvb=TYP('باب مكة','suv','#e9e9e6','-4.4,3.2'))
VAR=next((a[6:] for a in sys.argv if a.startswith('--var=')),'');L=[a.split(';',3) for a in A[0].split('|') if a] if A else []
L=[(q[0],*D[q[0]]) if len(q)==1 else q for q in L] or [(k,*v) for k,v in D.items()]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=S.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{S.server_port}/'
with PW() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_context(viewport=dict(width=W,height=Hh),service_workers='block').new_page();g.set_default_timeout(400000)
    g.on('pageerror',lambda e:print('خطأ',(e.stack or str(e))[:600]))
    def con(m):
        if m.type!='error' or 'ERR_FAILED' in m.text:return
        import re;n=[int(x) for x in re.findall(r'ERROR: 0:(\d+)',m.text)];print('\n'.join(l for l in m.text.split('\n') if 'ERROR' in l or any(l.startswith(f'{x+d}:') for x in n for d in(-1,0,1)))[:2500] or m.text[:600])
    g.on('console',con);g.route('**/*',lambda r:r.continue_() if r.request.url.startswith((U,'data:','blob:')) else r.abort())
    g.add_init_script("window.requestAnimationFrame=f=>0;window.__fast=1;window.__nd=1")
    g.goto(U+'index.html');g.wait_for_selector('#start:not([hidden])');g.wait_for_function('window.__late',polling=300);g.click('#go')
    if CQ>=0:g.evaluate('q=>__g.setCQ(q)',CQ)
    for k,w,h,js in L:
        t=time.time();r=g.evaluate("""([w,h,js,N])=>{const G=__g,F=new Function('G',js);G.DAY.auto=false;G.setHour(h);G.view(true);if(/^-?[\\d.]+,/.test(w)){const [x,y]=w.split(',').map(Number);G.P.x=x;G.P.y=y}else G.jump(G.lm.find(l=>l.n===w)||G.lm.find(l=>l.n.includes(w)));G.P.pitch=0;
          for(let i=0;i<16;i++)G.tick(.05,i*.05);let v;try{v=F(G)}catch(e){return {e:String(e)}}const c=G.cam,[a,t,f]=v;
          // ندير وجه اللاعب نحو الهدف حتى تُنتقى الأشياء المرئية، ثم نثبت الكاميرا
          G.P.x=a[0];G.P.y=a[1];const hx=G.HA.yaw;if(!js.includes('HA.yaw'))G.view(false);else{G.P.x=t[0];G.P.y=t[1]}
          G.P.yaw=Math.atan2(-(t[0]-a[0]),t[1]-a[1]);G.HA.yaw=hx;{const w=performance.now()+800;while(performance.now()<w);}for(let i=0;i<9;i++){G.tick(.03,1+i*.03);G.recull()}window.__fov=f;
          c.position.set(a[0],a[2],-a[1]);c.lookAt(t[0],t[2],-t[1]);c.fov=f;c.updateProjectionMatrix();c.updateMatrixWorld(true);G.POST_.cut();for(let i=0;i<N;i++)G.rend();G.info.autoReset=false;G.info.reset();G.rend();G.info.autoReset=true;return {err:G.renderer.getContext().getError(),calls:G.info.render.calls,tri:G.info.render.triangles,v,u:G.renderer.domElement.toDataURL('image/jpeg',.93)}}""",[w,float(h),js,8])
        for n,q in enumerate(VAR.split('||') if VAR else []):
            open(f'{O}{k}_{n}.jpg','wb').write(base64.b64decode(g.evaluate("q=>{const G=__g,C=G.POST_.C,GI=G.GIC_;(new Function('G','C','GI',q))(G,C,GI);G.POST_.cut();for(let i=0;i<4;i++)G.rend();return G.renderer.domElement.toDataURL('image/jpeg',.93)}",q).split(',')[1]))
        if 'u' in r:open(O+k+'.jpg','wb').write(base64.b64decode(r.pop('u').split(',')[1]))
        print(k,r,round(time.time()-t,1),flush=True)
    b.close()
