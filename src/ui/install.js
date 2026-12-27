/* التثبيت على الشاشة الرئيسية: نافذة المتصفح نفسه إن أتاحها، وإلا خطوات قصيرة. يختفي الزر إذا كانت اللعبة مثبتة أو مفتوحة منها، وفي غير الموقع المنشور */
let insE=null,insD=false;
const insOk=()=>PAGES&&!insD&&!navigator.standalone&&!matchMedia('(display-mode:standalone),(display-mode:fullscreen)').matches,insUI=()=>$('ins').hidden=!insOk();
const insTip=()=>/iPhone|iPad|iPod/.test(navigator.userAgent)||/Mac/.test(navigator.platform)&&navigator.maxTouchPoints>1?'افتح زر المشاركة في المتصفح، ثم اختر «إضافة إلى الشاشة الرئيسية».':'افتح قائمة المتصفح، ثم اختر «إضافة إلى الشاشة الرئيسية» أو «تثبيت التطبيق».';
async function insGo(){if(!insE){if($('start').hidden)show_('ثبّت اللعبة',insTip());else $('insT').textContent=insTip();return}const e=insE;insE=null;try{e.prompt();const c=await e.userChoice;if(c.outcome==='accepted'){insD=true;insUI()}}catch(x){}}
addEventListener('beforeinstallprompt',e=>{e.preventDefault();insE=e;insUI()});addEventListener('appinstalled',()=>{insD=true;insE=null;insUI()});
$('ins').onclick=insGo;insUI();

