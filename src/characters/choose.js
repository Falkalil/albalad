/* اختيار الشخصية: العم صالح أو عصام. نموذج عصام يُحمّل عند أول اختيار، ثم يبقى التبديل فوريًا */
const PLY={hero:{n:'العم صالح',cam:1.62,eye:1.68,t:'يا عم'},essam:{n:'عصام',cam:1.42,eye:1.33,t:'يا عصام'}},HRS={};let WK='hero',whoB=null;const who=()=>PLY[WK];
async function setWho(k){if(!PLY[k]||k===WK&&hero)return true;if(whoB)return false;whoB=k;whoUI();try{HRS[WK]=HRS[WK]||hero;
  if(!HRS[k]){const [d]=await Promise.all([get_('p_'+k+'.bin'),img_('p_'+k),img_('p_'+k+'_n')]);PPL[k]=d;await nap(0);const h=person(k,1,true);giHook();PPL[k]=null;HRS[k]=h}
  hero.m.count=0;if(hero.rg)hero.rg.visible=false;hero=HRS[k];WK=k;if(MS&&MS.now&&MS.now.m.who&&MS.now.m.who!==k){MS.now=null;tgt=null;clearRoute();chEnd()}try{localStorage.setItem(KEY+'-who',k)}catch(e){}return true}catch(e){console.warn('who',e&&e.message);return null}finally{whoB=null;whoUI()}}
function pickWho(k,say){setWho(k).then(r=>{const e=$('whoT');if(r===null){const m='تعذر تحميل الشخصية. تأكد من الإنترنت ثم اخترها مرة أخرى.';playing?toast(m):e.textContent=m;return}e.textContent='';if(say&&r&&playing)toast(WK==='essam'?'تلعب الآن بشخصية عصام. مطارداته في القائمة تحت «المهمات»':'تلعب الآن بشخصية '+who().n)})}
// صف الأزرار نفسه في شاشة البداية والقائمة
function whoRow(box,say){box.textContent='';const s=document.createElement('span');s.textContent='الشخصية';box.append(s);for(const k in PLY){const b=document.createElement('button');b.textContent=whoB===k?'لحظة…':PLY[k].n;b.dataset.who=k;b.setAttribute('aria-pressed',(whoB||WK)===k);b.onclick=()=>pickWho(k,say);box.append(b)}}
function whoUI(){whoRow($('who'),false);const m=$('who2');if(m)whoRow(m,true)}
function whoInit(){whoUI();let k=null;try{k=localStorage.getItem(KEY+'-who')}catch(e){}if(k&&k!==WK&&PLY[k])pickWho(k)}
