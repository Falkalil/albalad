import os;ROOT=os.path.abspath(__file__).split('/tools/test/')[0]
import re,sys
s=open(ROOT+'/index.html').read()
h="""<script>window.__er="";addEventListener("error",e=>{window.__er+="E:"+(e.message||e.target.src||"")+" "+e.lineno+"\\n"},true);addEventListener("unhandledrejection",e=>{window.__er+="R:"+(e.reason&&(e.reason.stack||e.reason))+"\\n"});for(const k of["error","warn"]){const o=console[k];console[k]=(...a)=>{window.__er+=k+":"+a.map(String).join(" ").slice(0,400)+"\\n";o.apply(console,a)}}window.requestAnimationFrame=f=>0;window.__fast=1</script>"""
if len(sys.argv)>1:
    ua={'iphone':'Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1','ipad':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Safari/605.1.15'}[sys.argv[1]]
    h+='<script>Object.defineProperty(navigator,"userAgent",{get:()=>"%s"});Object.defineProperty(navigator,"maxTouchPoints",{get:()=>5});{const o=matchMedia.bind(window);window.matchMedia=q=>/coarse|hover: ?none/.test(q)?{matches:true,addEventListener(){},addListener(){}}:o(q)}</script>'%ua
s=re.sub(r'<link[^>]*fonts\.g[^>]*>','',s);s=s.replace('<meta charset="utf-8">','<meta charset="utf-8">'+h,1);s=re.sub(r'https://[^"\']*three\.min\.js','three.min.js',s)
s=re.sub(r' integrity="[^"]*"','',s)
open(ROOT+'/wk.html','w').write(s)
