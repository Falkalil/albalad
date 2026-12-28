"""صور ومقاييس تفاصيل جدة زمان: python3 tools/test/extra/zaman.py المجلد_الناتج [--desk]"""
import os,sys,threading,http.server,functools,base64,time
from playwright.sync_api import sync_playwright as PW
R=os.path.abspath(__file__).split('/tools/test/')[0];O=sys.argv[1]+'/';os.makedirs(O,exist_ok=True);D='--desk' in sys.argv;E=[];only=[a for a in sys.argv[2:] if a[0]!='-']
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=S.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{S.server_port}/'
with PW() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_context(viewport=dict(width=1100,height=620) if D else dict(width=390,height=700),has_touch=not D,service_workers='block').new_page();g.set_default_timeout(400000)
    g.on('pageerror',lambda e:(E.append(1),print('خطأ',(e.stack or str(e))[:900])));g.on('console',lambda m:(E.append(1),print(m.type,m.text[:900])) if m.type in('error','warning') and not any(q in m.text for q in('ERR_FAILED','Canvas2D','GPU stall')) else None)
    g.route('**/*',lambda r:r.continue_() if r.request.url.startswith((U,'data:','blob:')) else r.abort());g.add_init_script("window.requestAnimationFrame=f=>0;window.__fast=1;window.__nd=1")
    g.goto(U+'index.html');g.wait_for_selector('#start:not([hidden])');g.wait_for_function('window.__late',polling=300);g.click('#go');ev=g.evaluate
    ev("__g.DAY.auto=false;__g.setHour(9.5);for(let i=0;i<20;i++)__g.tick(.05,i*.05)");t=time.time();ev("__g.goEra(1)");g.wait_for_function("__g.ERA===1",polling=200);print('دخول',round(time.time()-t,1));ev("for(let i=0;i<30;i++)__g.tick(.05,i*.05)")
    print(ev("({zam:Object.fromEntries(Object.entries(window.__zam).map(([k,v])=>[k,[v.length,...v.slice(0,3)]])),ZT:__g.ZT.map(z=>[z.kd,z.len|0,z.x|0,z.y|0]),zaw:__g.ZH.zaw,sw:__g.ZSW.map(s=>[s.x|0,s.y|0]),folk:Object.fromEntries(['zsaq','zham','zshk','zsab','zizr'].map(k=>[k,__g.folk.filter(f=>f.k===k).length]))})"))
    # كل لقطة: ما تتبعه الكاميرا، المسافة، زاوية الالتفاف
    ev("""()=>{window.SHOT=(o,d,a,pt)=>{const G=__g,P=G.P;let t=0;const pos=()=>typeof o==='function'?o():o;for(let i=0;i<26;i++){const q=pos();P.x=q[0]+Math.sin(a)*d-Math.cos(a)*.95;P.y=q[1]-Math.cos(a)*d-Math.sin(a)*.95;P.yaw=a;P.pitch=pt;G.tick(.05,i*.05)}G.POST_.cut();for(let i=0;i<3;i++)G.rend();const t0=performance.now();G.rend();const px=new Uint8Array(4),gl=G.renderer.getContext();gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);return {ms:Math.round(performance.now()-t0),c:G.renderer.info.render.calls,u:(G.rend(),G.renderer.domElement.toDataURL('image/jpeg',.92))}}
     window.near=k=>{const G=__g,L=G.folk.filter(f=>f.k===k&&!f.still&&!f.run);const f=L[0];return ()=>[f.x,f.y]}}""")
    sh=[('zaw',"[__g.ZH.zaw[0],__g.ZH.zaw[1]]",13,'__g.ZH.zaw[2]+.45',.05),('swing',"[__g.ZSW[0].x,__g.ZSW[0].y]",6.5,'__g.ZSW[0].a+.5',.02),('cart',"()=>[__g.ZT[0].cx,__g.ZT[0].cy]",5,'__g.ZT[0].a+.7',-.05),('ride',"()=>[__g.ZT[4].x,__g.ZT[4].y]",3.6,'__g.ZT[4].a+.6',-.02)]+[(k,f"near('{k}')",2.6,'2.2',0) for k in('zsaq','zham','zshk','zsab','zizr')]
    sh+=[('stall',"[window.__zam.stl0[1][0],window.__zam.stl0[1][1]]",5,'.6',0),('car',"[window.__zam.oldcar[0][0],window.__zam.oldcar[0][1]]",5.2,'.9',-.08),('goat',"[window.__zam.goat0[0][0],window.__zam.goat0[0][1]]",3.5,'1.2',-.1)]
    for k,o,d,a,pt in sh:
        if only and k not in only:continue
        r=ev(f"SHOT({o},{d},{a},{pt})");open(O+k+'.jpg','wb').write(base64.b64decode(r.pop('u').split(',')[1]));print(k,r,flush=True)
    b.close()
print('أخطاء:',len(E) or 'لا شيء')
