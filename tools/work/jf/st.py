import glob,math
from PIL import Image,ImageDraw,ImageEnhance
F=lambda k:Image.open(glob.glob(f'/tmp/claude-tool-results/*/mcp-remote-browser-blob-*{k}*')[0]).convert('RGB').crop((172,322,428,578))
O=Image.new('RGB',(512,512))
for i,k in enumerate(('g765gv','s606ur','qg03lv','6apucf')):O.paste(F(k),(i%2*256,i//2*256))
O.save('/home/claude/work/jf/sat.png')
n=2**19
def w(px,py):
    X=319211+px/256;Y=230081+py/256;lo=X/n*360-180;la=math.degrees(math.atan(math.sinh(math.pi*(1-2*Y/n))));return (lo-39.1876)*103590,(la-21.4855)*110700
print(w(0,0),w(512,512),(w(1,0)[0]-w(0,0)[0]))
c=O.crop((195,110,405,440)).resize((1260,1980),Image.LANCZOS);d=ImageDraw.Draw(c)
for g in range(0,210,20):d.line([(g*6,0),(g*6,1980)],fill=(255,0,0));d.text((g*6+2,2),str(195+g),fill=(255,255,0))
for g in range(0,330,20):d.line([(0,g*6),(1260,g*6)],fill=(255,0,0));d.text((2,g*6+2),str(110+g),fill=(255,255,0))
c.save('/home/claude/work/jf/z.jpg',quality=90)
