import sys,json,time
from core import *
import corniche,ncb,museum,props,front,juffali,bay
import importlib.util as _u;_s=_u.spec_from_file_location('signal_','sigmast.py');signal_=_u.module_from_spec(_s);_s.loader.exec_module(signal_)
W=json.load(open('../ring/w5.json'));OUT='../b5/t/'
def go(name,m,rot=0,pos=(0,0),dist=4,maxe=9,am=.32,ground=True,ang=40):
    t=time.time();d=smooth(bake(m,dist,40,maxe,ground),ang);o=pack(d,rot,pos,am);json.dump(o,open(f'{OUT}lm_{name}.json','w'),separators=(',',':'));print(name,len(d['co'])//3,'tri',len(json.dumps(o))//1024,'KB',round(time.time()-t,1),'s',flush=True);return o
want=sys.argv[1:]
def w(n):return not want or n in want
if w('corniche'):p=W['b'][195][0];go('corniche',corniche.corniche(),math.atan2(p[3]-p[1],p[2]-p[0]),(p[0],p[1]),5,14)
if w('ncb'):
    A,B,C=Vector((-600.5,307.4)),Vector((-532,305)),Vector((-569.5,250.2));c0=(A+B+C)/3
    go('ncb',ncb.ncb(A-c0,B-c0,C-c0),0,tuple(c0),10,16)
if w('garage'):go('garage',ncb.garage(),0,(-628,260.5),4,9)
if w('museum'):go('museum',museum.museum(),math.radians(90-3),(-479,-264.5),1.6,9)
if w('shafii'):go('shafii',museum.shafii(),0,(0,0),1.2,4)
if w('mimar'):go('mimar',museum.mimar(),0,(0,0),1.2,4)
if w('props'):
    P={}
    for n in('lamp4','lamp1','street','bench','table','guide','bin_','flood'):
        d=smooth(bake(getattr(props,n)(),.5,48,2,n not in('flood',)));P[n]=pack(d,0,(0,0),.35);print(n,len(d['co'])//3,flush=True)
    json.dump(P,open(OUT+'lm_props.json','w'),separators=(',',':'));print(len(json.dumps(P))//1024,'KB')

if w('front'):
    P={k:pack(smooth(bake(front.front(k),.5,48,1.2,False)),0,(0,0),.42) for k in 'cr'};json.dump(P,open(OUT+'lm_front.json','w'),separators=(',',':'));print({k:sum(len(g['i']) for g in v['g']) for k,v in P.items()},len(json.dumps(P))//1024,'KB')

if w('juffali'):go('juffali',juffali.juffali(),math.radians(-7),(-229.0,758.2),2.2,5,.45)

if w('bay'):
    P={}
    for n,d,r in(('fountain',1.2,40),('lantern',1.2,40),('merlon',.6,40),('pole',1,40),('vault',.8,60)):P[n]=pack(smooth(bake(getattr(bay,n)(),d,48,3)),0,(0,0),.42)
    json.dump(P,open(OUT+'lm_bay.json','w'),separators=(',',':'));print({k:sum(len(g['i']) for g in v['g'])//8 for k,v in P.items()},len(json.dumps(P))//1024,'KB')

if w('mast'):go('mast',signal_.mast(),0,(0,0),1,3,.42)
if w('kiosk'):
    import kiosk
    P={}
    for n in('balila','potato','liver','turban'):
        t=time.time();d=smooth(bake(getattr(kiosk,n)(),.7 if n!='turban' else .1,40,1.2,n!='turban'),42);P[n]=pack(d,0,(0,0),.38);print(n,len(d['co'])//3,round(time.time()-t,1),flush=True)
    json.dump(P,open(OUT+'lm_kiosk.json','w'),separators=(',',':'));print(len(json.dumps(P))//1024,'KB')
if w('gate'):
    import gate
    t=time.time();d=smooth(bake(gate.gate(),1.2,32,9,True),38);o=pack(d,0,(0,0),.30);json.dump(o,open(OUT+'lm_gate.json','w'),separators=(',',':'));print('gate',len(d['co'])//3,len(json.dumps(o))//1024,'KB',round(time.time()-t,1))
if w('ittihad'):
    import ittihad
    t=time.time();d=smooth(bake(ittihad.museum(),.8,32,1.2,True),40);o=pack(d,0,(0,0),.42);json.dump(o,open(OUT+'lm_ittihad.json','w'),separators=(',',':'));print('ittihad',len(d['co'])//3,len(json.dumps(o))//1024,'KB',round(time.time()-t,1))
if w('falah'):
    import falah
    P={}
    for n in('falah','evegate','asadgate','grave'):
        d=smooth(bake(getattr(falah,n)(),1.6 if n=='falah' else .8,40,1.3 if n=='falah' else 2.2,True),38);P[n]=pack(d,0,(0,0),.60 if n=='falah' else .42);print(n,len(d['co'])//3,flush=True)
    json.dump(P,open(OUT+'lm_falah.json','w'),separators=(',',':'));print(len(json.dumps(P))//1024,'KB')
if w('mahmal'):
    import mahmal
    P={}
    for n in('mahmal','naghi','qabil'):
        t=time.time();d=smooth(bake(getattr(mahmal,n)(),3 if n=='mahmal' else 1.4,32,{'mahmal':12,'naghi':2.4,'qabil':9}[n],True),35);P[n]=pack(d,0,(0,0),.62);print(n,len(d['co'])//3,round(time.time()-t,1),flush=True)
    json.dump(P,open(OUT+'lm_mahmal.json','w'),separators=(',',':'));print(len(json.dumps(P))//1024,'KB')
if w('qazzaz'):
    import qazzaz
    P={}
    for n,a in(('store',()),('gate',()),('zeer',()),('marash',()),('font8',()),('booth0',(0,)),('booth1',(1,)),('booth2',(2,)),('fanoos',())):
        t=time.time();d=smooth(bake(getattr(qazzaz,n.rstrip('0123') if n!='font8' else n)(*a),2.4 if n in('store','gate') else .9,32,{'store':7,'gate':7}.get(n,1.5),True),35);P[n]=pack(d,0,(0,0),.60);print(n,len(d['co'])//3,round(time.time()-t,1),flush=True)
    json.dump(P,open(OUT+'lm_qazzaz.json','w'),separators=(',',':'));print(len(json.dumps(P))//1024,'KB')
if w('rooms'):
    import rooms
    P={}
    for n in('nasif','mosque','rest','perfume'):t=time.time();P[n]=rooms.build(getattr(rooms,n));print(n,round(time.time()-t,1),flush=True)
    json.dump(P,open(OUT+'lm_rooms.json','w'),separators=(',',':'));print(len(json.dumps(P))//1024,'KB')
