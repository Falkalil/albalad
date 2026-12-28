#!/usr/bin/env python3
"""يحزم ما تغيّر فقط ثم يبني index.html.
  python3 tools/pack.py lm_era p_red     نماذج من tools/work/b6/t/<الاسم>.json
  python3 tools/pack.py                  إعادة تحزيم d/ كما هو (بعد وضع webp أو ktx2 جاهزة فيه)"""
import hashlib,json,os,shutil,subprocess,sys,zlib
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));B=R+'/tools/work/b6/';os.chdir(B)
if not os.path.isdir('d'):subprocess.run([sys.executable,R+'/tools/unpack.py'],check=True)
sys.path.insert(0,B);import mkpack as K
def core(name,early):
    """يحدّث core.bin: النموذج المبكر يُلحق بآخره، والمتأخر يُحدّث وصفه فقط"""
    raw=zlib.decompress(open('d/core.bin','rb').read(),31);n=int.from_bytes(raw[:4],'little');c=K.Pk();c.meta=json.loads(raw[8:8+n]);c.put(raw[8+n:]);k=name[3:] if name[:3]=='lm_' else name
    old=json.dumps(c.meta)
    if early:c.meta['lm'][k]=K.lm(c,K.J(name))
    else:c.meta['stub'][k]=K.strip(K.J(name))
    if json.dumps(c.meta)!=old:K.dump('core',c)
for name in sys.argv[1:]:
    if name.startswith('p_'):p=K.Pk();p.meta=K.people(p,K.J(name),2 if name in('p_hero','p_essam') else 3);K.dump(name,p)
    elif name=='cat':p=K.Pk();p.meta=K.generic(p,K.J(name));K.dump(name,p)
    elif name=='mods' or name in('lm_shafii','lm_mimar','lm_props','lm_front','lm_mast'):core(name,True)
    elif name.startswith('lm_'):
        p=K.Pk();p.meta=K.lm(p,K.J(name));K.dump(name,p)
        if name not in('lm_rooms','lm_zaman','lm_nasif','lm_mall','lm_corn'):core(name,False)
    else:sys.exit('غير معروف: '+name)
M={}
for r in('d/','d/s/','d/f/'):
    for f in sorted(os.listdir(r)):
        if os.path.isfile(r+f):b=open(r+f,'rb').read();M[(r+f)[2:]]=[len(b),hashlib.md5(b).hexdigest()[:6]]
json.dump(M,open('manifest.json','w'),separators=(',',':'));subprocess.run([sys.executable,'mkbun.py'],check=True)
for f in os.listdir('g'):
    a,b='g/'+f,R+'/g/'+f
    if not os.path.exists(b) or open(a,'rb').read()!=open(b,'rb').read():shutil.copy(a,b);print('تغيّر g/'+f)
shutil.rmtree('g');subprocess.run([sys.executable,R+'/tools/build.py'],check=True)
