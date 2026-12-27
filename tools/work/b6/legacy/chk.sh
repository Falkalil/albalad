python3 -c "
import re
h=open('index.html').read();open('/tmp/x.js','w').write(max(re.findall(r'<script(?![^>]*src)[^>]*>(.*?)</script>',h,re.S),key=len))"; node --check /tmp/x.js 2>&1 | cut -c1-600 | head -8
