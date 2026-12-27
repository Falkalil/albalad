# مرور على كل الأماكن بالأوقات الثلاثة للتأكد من خلو الرسم من الأخطاء
import json,subprocess
J="(()=>{let n=0;for(const t of [0,1,2]){__g.light(t);for(const l of __g.lm){__g.jump(l);__g.view(n%2>0);__g.tick(.016,n);n++}}for(let x=-1000;x<1250;x+=150)for(let y=-900;y<900;y+=150){__g.jump({s:[x,y],x:x+9,y:y+5,t:1});__g.P.yaw=n;__g.tick(.016,n);n++}return n+' ok '+(performance.memory.usedJSHeapSize/1e6|0)+' geo '+__g.info.memory.geometries})()"
o=subprocess.run(['python3','shot.py',json.dumps([dict(js="__g.begin();0"),dict(js=J)]),'300','400'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True).stdout;i=o.find('Error: ');print(o[i:i+400] if i>=0 else [l for l in o.split('\n') if l[:2]=='1 '])
