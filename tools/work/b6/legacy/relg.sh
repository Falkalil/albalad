set -e
cd /home/claude/albalad-g
python3 - <<'P'
import re
o=open('index.html').read();n=open('/home/claude/work/b6/index.html').read()
a=o.index('<meta name="description"');b=o.index('\n',o.index('twitter:image'));m=o[a:b+1]
n=n.replace('https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js','three.min.js').replace('<title>مشوار في البلد</title>\n','<title>مشوار في البلد</title>\n'+m,1)
assert 'three.min.js' in n and 'og:image' in n;open('index.html','w').write(n)
P
rm -rf d g; cp -r /home/claude/work/b6/g g; rm -rf t; for f in basis.js sw.js world.js ring.js green.js ow-*.js; do [ -f /home/claude/work/b6/$f ] && cp /home/claude/work/b6/$f .; done; cp /home/claude/work/b6/ow-*.js .
git add -A; git -c user.name=Falkalil -c user.email=Falkalil@users.noreply.github.com commit -qm "$1"; git push -q -u origin graphics; git log --oneline | head -1; du -sh g
