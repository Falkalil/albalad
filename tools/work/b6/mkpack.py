"""يحوّل t/ إلى d/ : نماذج ثنائية مضغوطة وصور webp، مع قائمة بالأحجام والبصمات"""
import json,gzip,zlib,base64,os,hashlib,subprocess,sys,shutil,numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
T='t/';D='d/'
KEY={'p':'2p','n':'1n','c':'1c','e':'1e','u':'2u','i':'i'}
def enc2(a,w):  # فروق متتالية ثم فصل البايتين
    a=a.reshape(-1,w).astype(np.int32);d=np.diff(a,axis=0,prepend=a[:1]*0).astype(np.int16);z=((d.astype(np.int32)<<1)^(d.astype(np.int32)>>15)).astype(np.uint16).T.reshape(-1);return np.concatenate([(z&255).astype('u1'),(z>>8).astype('u1')]).tobytes()
def enc1(a,w):return a.reshape(-1,w).T.reshape(-1).tobytes()
def enci(a):
    d=np.diff(a.astype(np.int64),prepend=0);z=((d<<1)^(d>>63)).astype(np.uint32);return b''.join(((z>>(8*k))&255).astype('u1').tobytes() for k in range(3))
def reorder(g):
    """ترتيب الرؤوس حسب أول ظهور في الأوجه"""
    raw=lambda k,t:np.frombuffer(base64.b64decode(g[k]),t)
    i=raw('i','<u4' if g['w'] else '<u2').astype(np.int64);al=np.concatenate([i,raw('j','<u4' if g['w'] else '<u2').astype(np.int64)]) if g.get('j') else i;_,f=np.unique(al,return_index=True);o=al[np.sort(f)];inv=np.empty(al.max()+1,np.int64);inv[o]=np.arange(len(o));p=raw('p','<u2').reshape(-1,3)[o];r=dict(m=g['m'],w=g['w'],N=len(o),I=len(i),i=inv[i],p=p,n=raw('n','i1').reshape(-1,3)[o],c=raw('c','u1').reshape(-1,3)[o],u=raw('u','<i2').reshape(-1,2)[o]);r['e']=raw('e','u1').reshape(-1,3)[o] if g.get('e') else None;r['j']=inv[raw('j','<u4' if g['w'] else '<u2').astype(np.int64)] if g.get('j') else None;return r
class Pk:
    def __init__(s):s.b=[];s.n=0;s.meta={}
    def put(s,b):o=s.n;s.b.append(b);s.n+=len(b);return o
def model(pk,M):
    out={k:v for k,v in M.items() if k!='g'};out['g']=[]
    for g in M['g']:
        r=reorder(g);h=dict(m=r['m'],w=int(r['N']>65535),N=r['N'],I=r['I']);h['o']=[pk.put(enc2(r['p'],3)),pk.put(enc1(r['n'].view('u1') if r['n'].flags['C_CONTIGUOUS'] else r['n'].copy().view('u1'),3)),pk.put(enc1(r['c'],3)),pk.put(enc1(r['e'],3)) if r['e'] is not None else -1,pk.put(enc2(r['u'],2)),pk.put(enci(r['i']))]+([pk.put(enci(r['j']))] if r['j'] is not None else []);h.update(J=len(r['j'])) if r['j'] is not None else None;out['g'].append(h)
    return out
def people(pk,d,bits=3):
    o={k:v for k,v in d.items() if not isinstance(v,str)};F,v=d['f'],d['v'];q=np.frombuffer(base64.b64decode(d['pos']),'<u2').reshape(F,v,3)
    ix=np.frombuffer(base64.b64decode(d['idx']),'<u2').astype(np.int64);uv=np.frombuffer(base64.b64decode(d['uv']),'<u2').reshape(-1,2)
    if len(uv)==v and not d.get('rv'):
        _,f=np.unique(ix,return_index=True);od=ix[np.sort(f)];rest=np.setdiff1d(np.arange(v),od);od=np.concatenate([od,rest]);inv=np.empty(v,np.int64);inv[od]=np.arange(v);ix=inv[ix];q=q[:,od];uv=uv[od]
    q=((q.astype(np.int32)+(1<<bits>>1))>>bits).clip(0,(65536>>bits)-1);d0=np.diff(q[0],axis=0,prepend=q[0][:1]*0);dt=np.diff(q,axis=0);dt=np.concatenate([d0[None],np.concatenate([dt[:,:1],np.diff(dt,axis=1)],1)]).astype(np.int32)
    z=((dt<<1)^(dt>>31)).astype(np.uint16).transpose(0,2,1).reshape(-1);o['pos']=pk.put(np.concatenate([(z&255).astype('u1'),(z>>8).astype('u1')]).tobytes());o['bits']=bits;o['uv']=pk.put(enc2(uv,2));o['idx']=pk.put(enci(ix));o['U']=len(uv);o['X']=len(ix)
    if 'lidx' in d and len(uv)==v and not d.get('rv'):d=dict(d,lidx=base64.b64encode(inv[np.frombuffer(base64.b64decode(d['lidx']),'<u2')].astype('<u2').tobytes()).decode())
    for k,x in d.items():
        if isinstance(x,str) and k not in('pos','uv','idx'):b=base64.b64decode(x);o[k]={'$':[pk.put(b),len(b)]}
    return o
def generic(pk,x):
    """أي بنية: السلاسل الطويلة تصبح مواضع"""
    if isinstance(x,str) and len(x)>200:
        b=base64.b64decode(x);return {'$':[pk.put(b),len(b)]}
    if isinstance(x,dict):return {k:generic(pk,v) for k,v in x.items()}
    if isinstance(x,list):return [generic(pk,v) for v in x]
    return x
def ismodel(x):return isinstance(x,dict) and 'lo' in x and 'g' in x and isinstance(x['g'],list)
def lm(pk,x):return model(pk,x) if ismodel(x) else {k:model(pk,v) for k,v in x.items()}
def dump(name,pk):
    h=json.dumps(pk.meta,separators=(',',':'),ensure_ascii=False).encode();h+=b' '*(-len(h)%8);raw=len(h).to_bytes(4,'little')+b'\0\0\0\0'+h+b''.join(pk.b);z=zlib.compressobj(9,zlib.DEFLATED,31);b=z.compress(raw)+z.flush();open(D+name+'.bin','wb').write(b);print(name,round(len(raw)/1e6,2),'->',round(len(b)/1e6,2));return len(b)
J=lambda f:json.load(open(T+f+'.json'))
def strip(x):return dict({k:v for k,v in x.items() if k!='g'},g=[dict(m=g['m'],w=g['w']) for g in x['g']]) if ismodel(x) else {k:strip(v) for k,v in x.items()}
if __name__=='__main__':
    shutil.rmtree(D,ignore_errors=True);os.makedirs(D);os.makedirs(D+'s')
    EARLY_LM=['mods','shafii','mimar','props','front','mast'];LATE_LM=['cafe','souq','qazzaz','mahmal','balad','queen','bugshan','kiosk','bay','ittihad','museum','gate','juffali','falah','ncb','garage','corniche','era']
    EP=['hero','white','old','bare','abaya','red'];LP=['sred','sbare','swhite','sold','scasual','boy','niqab','taupe','work','casual','hood','girl','ihram']
    c=Pk();c.meta=dict(lm={},pp={},stub={})
    for k in EARLY_LM:c.meta['lm'][k]=lm(c,J('lm_'+k if k!='mods' else k))
    c.meta['veg']=generic(c,J('veg'));c.meta['cars']=generic(c,J('cars'))
    for k in LATE_LM:c.meta['stub'][k]=strip(J('lm_'+k))
    dump('core',c)
    for k in EP:p=Pk();p.meta=people(p,J('p_'+k),2 if k=='hero' else 3);dump('p_'+k,p)
    p=Pk();p.meta=generic(p,J('cat'));dump('cat',p)
    for k in LP:p=Pk();p.meta=people(p,J('p_'+k));dump('p_'+k,p)
    for k in LATE_LM:p=Pk();p.meta=lm(p,J('lm_'+k));dump('lm_'+k,p)
    p=Pk();p.meta=lm(p,J('lm_rooms'));dump('lm_rooms',p)
    def img(f):
        im=Image.open(T+f);n=f.rsplit('.',1)[0];im=im.convert('RGBA' if im.mode in('RGBA','LA','P') and f.endswith(('png','webp')) and 'A' in im.convert('RGBA').getbands() and np.asarray(im.convert('RGBA'))[...,3].min()<255 else 'RGB');isn=n.endswith('_n') or n in('grain','dCoral','dPlas','dWood','dCloth','gia','gib','gic')
        if n in('gia','gib','gic','skh') :shutil.copy(T+f,D+n+'.webp')
        else:im.save(D+n+'.webp',quality=84 if isn else 80,method=6,alpha_quality=90)
        if max(im.size)>=1024 and n.startswith(('sky','p_','car_','cat','m','veg')):im.resize((im.width//2,im.height//2),Image.LANCZOS).save(D+'s/'+n+'.webp',quality=84,method=6,alpha_quality=90)
    KT={f[:-5] for f in os.listdir('k') if f.endswith('ktx2')}
    F=[f for f in os.listdir(T) if f.endswith(('jpg','png','webp')) and f.rsplit('.',1)[0] not in KT]
    for a in('','s/'):
        for f in os.listdir('k/'+a):
            if f.endswith('ktx2'):shutil.copy('k/'+a+f,D+a+f)
    os.makedirs(D+'f',exist_ok=True);import cv2
    for k in KT:
        c=next((T+k+e for e in('.png','.jpg','.webp') if os.path.exists(T+k+e)),None)
        im=cv2.imread(c,-1) if c else {'k0':0}.get(k)
        if c:h,w=im.shape[:2];f=min(1,768/max(w,h));im=cv2.resize(im,(round(w*f),round(h*f)),interpolation=cv2.INTER_AREA)
        else:
            import numpy as np;im=np.zeros((4,4,4 if k=='k0_o' else 3),'u1')+np.array({'k0':(180,196,207),'k0_n':(255,128,128),'k0_e':(0,0,0),'k0_o':(255,255,255,220)}[k],'u1')
        cv2.imwrite(D+'f/'+k+'.webp',im,[cv2.IMWRITE_WEBP_QUALITY,45])
    open(D+'basis.wasm','wb').write(gzip.compress(open(T+'basis.wasm','rb').read(),9))
    with ThreadPoolExecutor(2) as ex:list(ex.map(img,F))
    for f in('vo.mp3','amb.mp3'):shutil.copy(T+f,D+f)
    M={}
    for r in(D,D+'s/',D+'f/'):
        for f in sorted(os.listdir(r)):
            if os.path.isfile(r+f):b=open(r+f,'rb').read();M[(r+f)[2:]]=[len(b),hashlib.md5(b).hexdigest()[:6]]
    json.dump(M,open('manifest.json','w'),separators=(',',':'));tot=sum(v[0] for k,v in M.items() if k[:2]!='s/');print('total',tot/1e6,'bins',sum(v[0] for k,v in M.items() if k.endswith('bin'))/1e6)
