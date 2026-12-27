import numpy as np,glob,os
from PIL import Image
def L(p,f=0):
    a=np.asarray(Image.open(p).convert('RGB').resize((128,128),Image.LANCZOS),float)[...,:2].copy();a-=a.mean((0,1));return a/np.linalg.norm(a)
R={os.path.basename(p)[:-14]:L(p) for p in glob.glob('/home/claude/work/tx/ph/*_nor_gl_2k.jpg')+glob.glob('/home/claude/work/tx/g_*/*/2k/*_nor_gl_2k.jpg')}
for k in('asph','pave','conc','grass','sett','slab'):
    b=L(f'/home/claude/work/b5/d/{k}_n.webp');print(k,sorted([(round(float((b*v).sum()),2),n) for n,v in R.items()])[-3:])
