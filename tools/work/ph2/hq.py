"""خامات 2048 القريبة: تفاصيل المصدر الأصلي (Poly Haven 2K) تضاف فوق الخامة المدرّجة نفسها"""
import cv2,numpy as np
P='/home/claude/work/tx/ph/';C='/home/claude/work/tx/g_concrete/coral_fort_wall_02/2k/';T='/home/claude/work/b6/t/'
rd=lambda f:cv2.imread(f,1).astype('f4')
import os,sys
bk='/home/claude/work/ph2/o1k/';os.makedirs(bk,exist_ok=True)
def old(k):
    for e in('.jpg','.png','.webp'):
        if os.path.exists(bk+k+e):return cv2.imread(bk+k+e,1).astype('f4')
        if os.path.exists(T+k+e):
            import shutil;shutil.copy(T+k+e,bk+k+e);return cv2.imread(T+k+e,1).astype('f4')
    raise Exception(k)
up=lambda x:cv2.resize(x,(2048,2048),interpolation=cv2.INTER_CUBIC)
hf=lambda x:x-up(cv2.resize(x,(1024,1024),interpolation=cv2.INTER_AREA))
def blur(x,s):
    p=int(s*3);return cv2.GaussianBlur(cv2.copyMakeBorder(x,p,p,p,p,cv2.BORDER_WRAP),(0,0),s)[p:-p,p:-p]
def save(k,x):
    for e in('.jpg','.png','.webp'):
        if os.path.exists(T+k+e):os.remove(T+k+e)
    cv2.imwrite(T+k+'.png',np.clip(x,0,255).astype('u1'));print(k)
g=lambda f:cv2.cvtColor(rd(f),cv2.COLOR_BGR2GRAY)
save('sett',up(old('sett'))+hf(rd(P+'cobblestone_pavement_diff_2k.jpg'))*1.0)
save('sett_n',up(old('sett_n'))+hf(rd(P+'cobblestone_pavement_nor_gl_2k.jpg')))
a=g(P+'asphalt_02_diff_2k.jpg');save('asph',up(old('asph'))+hf(a)[...,None]*.9)
save('asph_n',up(old('asph_n'))+hf(rd(P+'asphalt_02_nor_gl_2k.jpg'))*.8)
b=g(P+'granite_tile_04_diff_2k.jpg');save('pave',up(old('pave'))+hf(b)[...,None]*.7+(b-blur(b,6))[...,None]*.35)
for k,s,d in(('dCoral',C+'coral_fort_wall_02','coral'),('dPlas',P+'white_rough_plaster','pl')):
    o=up(old(k));l=g(s+'_diff_2k.jpg');n=rd(s+'_nor_gl_2k.jpg');ao=g(s+'_ao_2k.jpg')
    o[...,2]+=hf(l)*1.6+(ao-blur(ao,40))*.35;  # R لون+انسداد
    o[...,1]+=hf(n)[...,2]*1.4;o[...,0]+=hf(n)[...,1]*1.4;save(k,o)
# الخشب: عروق داكنة حقيقية + قشور طلاء متآكلة + نتوء مشتق من العروق
l=np.rot90(g(P+'dark_wood_diff_2k.jpg')).copy();l=l-blur(l,60);l/=l.std();gr=np.rot90(rd(P+'green_rough_planks_diff_2k.jpg')).copy()
ch=np.clip((gr.min(2)-125)/60,0,1);ch=ch*(blur(ch,3)>.12);h=l*.55-ch*1.6+0
hx=(np.roll(h,-1,1)-np.roll(h,1,1));hy=(np.roll(h,-1,0)-np.roll(h,1,0));o=np.zeros((2048,2048,3),'f4')
fine=blur(l,.8);o[...,2]=127.5+fine*27+ch*62;o[...,1]=127.5-hx*30;o[...,0]=127.5+hy*30;save('dWood',o)
