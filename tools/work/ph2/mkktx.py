"""ضغط الخامات KTX2 (Basis ETC1S) مع كل مستويات التصغير، ونسخ أخف للجوال"""
import cv2,os,subprocess,numpy as np,sys
from concurrent.futures import ThreadPoolExecutor
B='/home/claude/work/b6/';T=B+'t/';K=B+'k/';os.makedirs(K+'s',exist_ok=True);X='/tmp/ktx/KTX-Software-4.4.0-Linux-x86_64';E=dict(os.environ,LD_LIBRARY_PATH=X+'/lib')
W=['w0','w1','w3','mA','mB','mC','mP','mQ','mK','mS','mO'];g=['g0'];o=['mG','mH','mJ'];J=[]
for k in W:J+=[(k,2048,1024,170),(k+'_n',1024,512,120),(k+'_e',1024,512,90),(k+'_o',1024,512,120)]
for k in g:J+=[(k,4096,512,170)]
for k in['g0','g1','g2']:J+=[(k+'_n',2048,256,120),(k+'_e',2048,256,90),(k+'_o',2048,256,120)]
for k in o:J+=[(k,2048,512,150),(k+'_n',1024,256,120),(k+'_e',1024,256,90),(k+'_o',1024,512,100)]
J+=[('queen',1024,512,150),('queen_n',512,256,120),('queen_e',512,256,90),('ros',1024,1024,170),('ros_n',1024,1024,150),('ros_e',512,512,90),('ros_o',512,512,120)]
for k in('dCoral','dPlas','dWood'):J+=[(k,2048,2048,235)]
J+=[('sett',2048,2048,190),('sett_n',2048,2048,190),('sett_o',1024,1024,120),('asph',2048,2048,170),('asph_n',2048,2048,170),('asph_o',1024,1024,120),('pave',2048,2048,170),('pave_n',1024,1024,170),('pave_o',1024,1024,120)]
for k in('conc','grass'):J+=[(k,1024,1024,170),(k+'_n',1024,1024,170)]+([(k+'_o',1024,1024,120)] if k!='grass' else [])
def src(k):
    for e in('.png','.jpg','.webp'):
        if os.path.exists(T+k+e):return cv2.imread(T+k+e,-1)
    return None
def enc(im,w,h,q,out):
    im=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA if w<=im.shape[1] else cv2.INTER_CUBIC);im=im[::-1];t='/tmp/ktx/i_%s.png'%os.path.basename(os.path.dirname(out)+out.replace('/','_'));cv2.imwrite(t,im)
    r=subprocess.run([X+'/bin/toktx','--t2','--encode','etc1s','--clevel','2','--qlevel',str(q),'--genmipmap','--assign_oetf','linear','--assign_primaries','none',out,t],env=E,capture_output=True,text=True);assert os.path.exists(out),(r.stderr,out);os.remove(t)
def go(j):
    k,w,h,q=j;im=src(k)
    if im is None:print('no',k);return
    enc(im,w,h,q,K+k+'.ktx2')
    if w>=1024 and not k.endswith('_e'):enc(im,w//2,h//2,q,K+'s/'+k+'.ktx2')
S=set(sys.argv[1:]);L=[j for j in J if not S or j[0] in S]
for n,c in(('k0',(180,196,207)),('k0_n',(255,128,128)),('k0_e',(0,0,0)),('k0_o',(255,255,255,220))):
    im=np.zeros((4,4,len(c)),'u1')+np.array(c,'u1');enc(im,4,4,128,K+n+'.ktx2')
with ThreadPoolExecutor(2) as ex:list(ex.map(go,L))
f=lambda d:sum(os.path.getsize(d+x) for x in os.listdir(d) if x.endswith('ktx2'));print(len(L),f(K)/1e6,f(K+'s/')/1e6)
