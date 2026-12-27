t0=time.time()
while time.time()-t0<240:
    s=E("return [window.__er||'',document.querySelector('#start')&&!document.querySelector('#start').hidden].join(' ~ ')")
    if 'true' in str(s):break
    time.sleep(3)
print('boot',round(time.time()-t0),str(s)[:800]);E("document.querySelector('#go').click()");t0=time.time()
while time.time()-t0<250:
    s=E("return [window.__late|0,(window.__er||'').slice(0,1500)].join(' ~ ')")
    if str(s)[:1]=='1':break
    time.sleep(4)
print('late',round(time.time()-t0),s)
X=lambda n,js:print(n,E("try{const G=__g,g=G.renderer.getContext();G.DAY.auto=false;"+js+";for(let i=0;i<3;i++)G.POST_.render();return [G.LV,g.getError(),G.info.render.calls,(window.__er||'').slice(0,900)].join(' ~ ')}catch(e){return 'ERR '+e+' '+e.stack}"))
def shot(n):
    p=R('GET',S+'/screenshot');open(out.replace('.png',f'_{n}.png'),'wb').write(base64.b64decode(p)) if isinstance(p,str) else print(p)
T='for(let i=0;i<20;i++)G.tick(.05,i*.05)'
A=lambda js,w=6:(E("window.__ok=0;(async()=>{"+js+"})().then(()=>window.__ok=1,e=>window.__er=(window.__er||'')+e)"),[time.sleep(1) for _ in range(60) if not E("return window.__ok")])
GE="const gl=__g.renderer.getContext();const er=()=>{let r=[],e;while((e=gl.getError()))r.push(e);return r.join('+')||'0'};"
N='for(let i=0;i<4;i++)__g.POST_.render();'
print('night today',E(GE+"__g.DAY.auto=false;er();__g.setHour(20.3);__g.jump({s:[-362,-49],x:-362,y:-20,t:1});"+T.replace('G.','__g.')+';'+N+"const a=er();"+N+"return a+' then '+er()"))
A("await __g.goEid();await new Promise(r=>setTimeout(r,2500))")
print('eid',E(GE+"const z=er();"+T.replace('G.','__g.')+';'+N+"const a=er();"+N+"return z+' '+a+' then '+er()"))
print('hide',E(GE+"const S=__g.scene.children,n=S.length,o=[];for(let i=n-1;i>n-60;i--){const m=S[i];const v=m.visible;m.visible=false;er();__g.POST_.render();const e=er();if(e==='0'){o.push([i-n,m.type,m.material&&m.material.type]);m.visible=v;break}}return JSON.stringify(o)"))
