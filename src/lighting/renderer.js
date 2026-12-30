/* ---------- المشهد ---------- */
let renderer;try{renderer=new T.WebGLRenderer({canvas:$('c'),antialias:!LITE&&devicePixelRatio<2,powerPreference:'high-performance'})}catch(e){$('hs').textContent='هذا الجهاز لا يدعم الرسم ثلاثي الأبعاد.';throw e}
if(!renderer.capabilities.isWebGL2){const m='متصفحك قديم على هذه اللعبة. حدّث نظام الجهاز ثم أعد فتحها.';$('hs').textContent=m;throw new Error(m)}
T.ShaderChunk.map_fragment=T.ShaderChunk.map_fragment.replace('texture2D( map, vUv )','texture2D( map, vUv, -.5 )'); // خامات أحدّ، والتنعيم الزمني يمنع لمعانها
aniso=Math.min(LITE?2:8,renderer.capabilities.getMaxAnisotropy());
renderer.debug.checkShaderErrors=!!window.__fast; // فحصها ينتظر كرت الشاشة ويقطّع الحركة، فيُترك للاختبار فقط
renderer.outputEncoding=T.LinearEncoding;renderer.toneMapping=T.NoToneMapping;T.ShaderChunk.tonemapping_pars_fragment=T.ShaderChunk.tonemapping_pars_fragment.replace('vec3 CustomToneMapping( vec3 color ) { return color; }',`vec3 CustomToneMapping( vec3 x ){x*=toneMappingExposure;float l=dot(x,vec3(.2126,.7152,.0722));x=mix(vec3(l),x,.93);x=max(x,0.);
  vec3 c=(x*(.46*x+.105))/(x*(.415*x+.30)+.125);return clamp(pow(c,vec3(.94))*vec3(1.012,1.,.985),0.,1.);}`);renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFSoftShadowMap;
