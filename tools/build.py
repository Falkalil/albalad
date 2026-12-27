#!/usr/bin/env python3
"""يدمج src/ نصيًا حسب src/order.txt في index.html.
  python3 tools/build.py            بناء
  python3 tools/build.py --check    يتأكد أن index.html مطابق لما ينتجه src/ (لا يكتب شيئًا)
العلامتان @BUNDLE@ و@CAM@ تُملآن من tools/work/b6/bundle.json وبصمة g/cam.bin."""
import hashlib,os,re,shutil,subprocess,sys,tempfile
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));rd=lambda p:open(os.path.join(R,p),encoding='utf-8',newline='').read()
L=[l for l in rd('src/order.txt').split('\n') if l and l[0]!='#']
have={os.path.relpath(os.path.join(d,f),os.path.join(R,'src')) for d,_,F in os.walk(os.path.join(R,'src')) for f in F if f.endswith(('.js','.css','.html'))}
if have!=set(L) or len(L)!=len(set(L)):sys.exit('src/order.txt لا يطابق الملفات: '+str(sorted(have^set(L))))
s=''.join(rd('src/'+p) for p in L)
for k,v in(('@BUNDLE@',rd('tools/work/b6/bundle.json')),('@CAM@',hashlib.md5(open(os.path.join(R,'g/cam.bin'),'rb').read()).hexdigest()[:6])):
    if s.count(k)!=1:sys.exit(f'{k} يجب أن تظهر مرة واحدة، وجدت {s.count(k)}')
    s=s.replace(k,v)
# فحص الصياغة قبل الكتابة
if shutil.which('node'):
    with tempfile.NamedTemporaryFile('w',suffix='.js',encoding='utf-8',delete=False) as f:f.write(max(re.findall(r'<script>(.*?)</script>',s,re.S),key=len))
    r=subprocess.run(['node','--check',f.name],capture_output=True,text=True);os.unlink(f.name)
    if r.returncode:sys.exit('خطأ صياغة:\n'+'\n'.join(l[:300] for l in r.stderr.split('\n')[:8]))
p=os.path.join(R,'index.html');h=hashlib.md5(s.encode()).hexdigest()
if '--check' in sys.argv:
    ok=os.path.exists(p) and rd('index.html')==s;print('مطابق حرفيًا' if ok else 'index.html مختلف عن src/. شغّل tools/build.py',h);sys.exit(not ok)
open(p,'w',encoding='utf-8',newline='').write(s);print('index.html',len(s.encode()),h,len(L),'ملفًا')
