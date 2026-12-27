import subprocess,time,json
from playwright.sync_api import sync_playwright as PW
s=subprocess.Popen(['python3','-m','http.server','8129'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(.7)
try:
  with PW() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);x=b.new_context(viewport=dict(width=390,height=844),has_touch=True,is_mobile=True);g=x.new_page();g.on('pageerror',lambda e:print('ERR',e))
    g.route('**/three.min.js',lambda r:r.fulfill(path='three.min.js',content_type='text/javascript'));g.route('**/fonts.g*/**',lambda r:r.abort());g.add_init_script("window.__q=[];window.requestAnimationFrame=f=>{window.__q.push(f);return 0};window.__fast=1")
    def op():g.goto('http://localhost:8129/index.html');g.wait_for_selector('#start:not([hidden])',timeout=200000);g.click('#go')
    op();E=lambda s,*a:g.evaluate(s,*a);T="const T=(n,d=.033)=>{window.__nd=n>25;for(let i=0;i<n;i++)__g.tick(d,i*d);window.__nd=0;__g.tick(.001,n*d)},Q=s=>document.querySelector(s),B=t=>{const l=[...document.querySelectorAll('#tc button')],b=l.find(b=>b.textContent.includes(t));if(!b)throw Error(t+' / '+Q('#tn').textContent+': '+Q('#tt').textContent+' / '+l.map(b=>b.textContent).join(','));return b};"
    # بائع في البرحة
    print('buy',E("()=>{"+T+"const b=__g.BOOTH[0],f=b.ry?1:-1;__g.jump({s:[b.x-.2,b.y+f*2.4]});T(12);__g.P.yaw=b.ry?Math.PI:0;T(12);const o=[Q('#bAct').textContent];__g.act_();o.push(Q('#tn').textContent,Q('#tc').textContent);if(!B('إيش عندك'))return o.join(' | ')+' '+[__g.P.x,__g.P.y,b.x,b.y];B('إيش عندك').click();B('هات').click();o.push(Q('#tt').textContent,__g.MS.points);B('أمان').click();return o.join(' | ')}"))
    print('haggle',E("()=>{"+T+"const o=[];const f={shop:6,k:'red',x:1,y:1};__g.MS.points=300;__g.home_(f);B('إيش عندك').click();B('كم سعره').click();B('نزّل').click();o.push(Q('#tt').textContent);B('آخذها').click();o.push(Q('#tt').textContent,JSON.stringify(__g.BAG));B('أمان').click();return o.join(' | ')}"))
    print('quiz',E("()=>{"+T+"const l=__g.lm.find(l=>l.n==='باب مكة');__g.jump(l);T(20);const o=[Q('#card').hidden,Q('#cq').hidden];Q('#cq').click();o.push(Q('#tt').textContent);const p=__g.MS.points;B('الشرق').click();o.push(__g.MS.points-p,[...__g.QDONE].join());return o.join(' | ')}"))
    print('time',E("()=>{"+T+"const o=[];__g.jump({s:[__g.BOOTH[0].x,-117]});T(5);const n=()=>__g.ACT_().filter(f=>f.shop!==undefined).length;o.push(n());__g.setHour(12.3);T(100);o.push(Q('#clk').textContent,__g.PRAY>0,n());T(620,.1);o.push(__g.PRAY,n(),Q('#clk').textContent);return o.join(' | ')}"))
    E("()=>{"+T+"Q('#bMis').click()}");g.screenshot(path='l0.png')
    print('ram',E("()=>{"+T+"const a=__g.ACT_().length;[...document.querySelectorAll('#mo button')].find(b=>b.textContent.includes('رمضان')).click();Q('#mq').click();return a}"));g.wait_for_timeout(700)
    print(E("()=>{"+T+"__g.setHour(20);T(30);__g.jump({s:[-486,-117.5]});__g.P.yaw=-1.5;T(20);return [__g.ACT_().length,Q('#clk').textContent].join(' | ')}"));g.screenshot(path='l1.png')
    # المرشد
    print('guide',E("()=>{"+T+"const o=[],M=__g.MS;M.now=null;__g.setHour(9);M.start('guide');for(let i=0;i<4;i++){const t=M.target(__g.P);if(t)__g.jump({s:[t.x,t.y]});T(6)}o.push(M.done.has('guide'),M.points,Q('#tt').textContent);Q('#ty').click();return o.join(' | ')}"));g.wait_for_timeout(500);E("()=>{"+T+"T(2);const e=document.querySelector('#tc .bye');if(e&&!Q('#talk').hidden)e.click()}")
    # المصور
    print('lens',E("async()=>{window.__cn=1;window.__cmx=400;"+T+"const M=__g.MS;M.now=null;if(!M.start('lens'))return 'nostart';const o=[];window.__q=[];let ms=1e6;for(let i=0;i<8&&M.now;i++){const t=M.target(__g.P);if(!t)break;__g.jump({s:[t.x,t.y]});__g.P.yaw=Math.atan2(-(t.bx-__g.P.x),t.by-__g.P.y);T(10);const y=__g.P.yaw;__g.shoot();__g.frame_(ms+=20);await new Promise(r=>{const q=()=>window.__cine?(window.__cine=0,r()):setTimeout(q,50);q()});T(3);o.push(M.now?M.text():'done')}return o.join(' | ')+' alb='+__g.ALB.length+' done='+M.done.has('lens')}"));
    E("()=>{const Q=s=>document.querySelector(s);Q('#talk').hidden=true;Q('#bMis').click();[...document.querySelectorAll('#mo button')].find(b=>b.textContent.includes('ألبومي')).click()}");g.screenshot(path='l2.png');E("()=>{document.querySelector('#alb').hidden=true}")
    E("k=>{__g.jump({s:__g.ROOMS[k].d});__g.enter(k)}",'rest');g.wait_for_timeout(2500);E("()=>{"+T+"T(10);__g.jumpIn(0,1.7);T(12)}");g.screenshot(path='l3.png')
    print('in',E("()=>{"+T+"T(120);__g.save();return localStorage.getItem('balad3d-2').slice(0,260)}"))
    op();print('reload',E("()=>[__g.P.x,__g.P.y,__g.MS.points,__g.DAY.ram,[...__g.QDONE].join(),!!__g.INS].join(' | ')"));b.close()
finally:s.kill()
from PIL import Image
O=Image.new('RGB',(1560,844))
for i in range(4):O.paste(Image.open(f'l{i}.png').convert('RGB').resize((390,844)),(i*390,0))
O.save('lf.jpg',quality=86)
