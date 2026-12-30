# مشوار في البلد

لعبة عالم مفتوح ثلاثية الأبعاد في جدة التاريخية، Three.js r128 بلا أدوات بناء خارجية. منشورة من فرع `main` على https://falkalil.github.io/albalad/

## أين كل شيء
- `src/` كود اللعبة. **عدّل هنا فقط، ولا تعدّل `index.html` بيدك.**
  - `page/` هيكل الصفحة، `ui/` التنسيق والواجهة والخريطة والتحكم والتصوير
  - `characters/` الشخصيات والأطفال والقطط والأحاديث، `cars/` السيارات والسكوتر والمرور والإشارات
  - `lighting/` السماء والإضاءة والمؤثرات، `buildings/` البيوت والمعالم والمحلات والغرف
  - `map/` الأرض والشوارع والأشجار والأماكن والمسارات
  - `modes/` المهمات والأوقات وجدة قديمًا والحج والعيد والكنوز والدرون
  - `core/` التحميل والتصادم والصوت والدورة والحفظ
  - `order.txt` ترتيب الدمج. كل الملفات نطاق واحد داخل `{ }`، والترتيب مهم. لا `import` ولا ملفات `script` منفصلة.
- `world.js` `ring.js` `green.js` بيانات الخريطة، `ow-*.js` القيادة والمرور والمهمات، `g/*.bin` النماذج والخامات المحزومة.
- `manifest.json` و`icon-*.png` للتثبيت على الشاشة الرئيسية، والأيقونة من `tools/icon.py`، والزر في `src/ui/install.js`.
- `tools/` البناء والاختبار ومصادر Blender. الناقص منها مذكور في `tools/SOURCES.md`.

## الأوامر
```
python3 tools/build.py              # src → index.html
python3 tools/build.py --check      # هل index.html مطابق لـ src؟
python3 tools/test/quick.py         # 4 مواقع وتقرير أخطاء، نحو 40 ثانية (--desk لمقاس الكمبيوتر)
python3 tools/test/quick.py --ios      # وضع ذاكرة الآيفون (THRIFT في core/base.js). ولتجربة محرك سفاري نفسه: tools/test/extra/safari.py
python3 tools/test/extra/who.py out     # الشخصيتان في كل الأوضاع، بعد أي تعديل في الشخصية
python3 tools/work/hum/essam.py && python3 tools/pack.py p_essam   # إعادة بناء عصام (بعد unpack.py)، والاختيار في characters/choose.js
python3 tools/test/extra/chase.py out   # مطاردات عصام بلاعب آلي (modes/chase.js، والحارس من tools/work/hum/guard.py)
python3 tools/work/hum/zaman_people.py && python3 tools/work/lm/zaman.py && python3 tools/pack.py lm_zaman p_zsaq p_zham p_zshk p_zsab p_zdrv   # ملابس جدة زمان ودوابها، والتوزيع في modes/zaman.js
python3 tools/test/extra/zaman.py out   # صور تفاصيل جدة زمان
python3 tools/work/lm/nasif_in.py nasif1 && python3 tools/pack.py lm_nasif   # غرف بيت نصيف (nasif وnasif1 وnasif3 وnasif4 وnasif5)، والأبواب بينها FLR_ في buildings/nasif-floors.js
python3 tools/work/lm/mall.py && python3 tools/pack.py lm_mall   # المحمل من الداخل (10 دقائق)، والحركة في buildings/mall-inside.js. الدور العلوي RF=3 فأكثر
(cd tools/work/lm && python3 balad.py 32) && python3 tools/pack.py lm_balad   # عمارة البلد (10 ثوانٍ)، والموضع ومسح شجر ممر المشاة في buildings/albalad-building.js. الخط من @fontsource/aref-ruqaa في /tmp/f أو RUQAA=ملف الخط
(cd tools/work/lm && python3 queen.py 32 && python3 queen_in.py) && python3 tools/pack.py lm_queen lm_qin   # عمارة الملكة: الواجهة والدور الأرضي ومقهى دارة القهوة (دقيقتان). البابان ROOMS.queen.es في buildings/queen-building.js، والخط @fontsource/lalezar في /tmp/f/lz
(cd tools/work/lm && python3 bugshan.py) && node tools/work/npm/lodlm.mjs && python3 tools/pack.py lm_bugshan   # عمارة بقشان على برحة قزاز، والموضع في buildings/bugshan-building.js. الخط من @fontsource/archivo-black في /tmp/f/ab، وmeshoptimizer في /tmp/npmx. جزء قزاز الملاصق في qazzaz.py
python3 tools/work/lm/corn_in.py && python3 tools/pack.py lm_corn   # مركز الكورنيش من الداخل
python3 tools/test/extra/inside.py out   # يمر بكل الأبواب والسلالم الداخلية ويمشي ويصوّر
python3 tools/test/extra/ride_cam.py out   # كاميرا السلالم داخل المركزين: هل يسدّها سقف أو عمود؟
python3 tools/test/extra/walls.py $PWD 2 0 60 walk   # هل تدخل الكاميرا أو اللاعب في الجدران؟ (walk أو scoot أو eye)
python3 tools/test/extra/flicker.py $PWD    # وميض الأرض واختفاء الشخصية
python3 tools/test/extra/smoothness.py $PWD scoot 600   # زمن كل إطار وما يُرفع لكرت الشاشة أثناء التنقل
python3 tools/test/extra/shots.py out "nasif;بيت نصيف;0;0;9"   # صور مستقرة للمقارنة: الاسم;المعلم;دوران;ميل;ساعة|...  (GAME=مجلد نسخة أخرى)
python3 tools/test/extra/close.py out "sedan|suv|face|tree"   # لقطات قريبة بكاميرا حرة (بلا قائمة: المجموعة كلها)، و--var لتجربة ضبطات ألوان على اللقطة نفسها، وGAME= لنسخة أخرى
(cd tools/work/lm && python3 carsx.py) && python3 tools/pack.py cars   # السيارات (25 ثانية)
python3 tools/work/veg/trees.py && python3 tools/pack.py veg   # الأشجار والنخيل
python3 tools/work/hum/gest_fbx.py && python3 tools/work/hum/gest.py && python3 tools/pack.py   # حركات الحديث والالتفات (RB=نسخة Microsoft-Rocketbox)، والاختيار في characters/gestures.js. أعدها بعد تغيير ترتيب رؤوس أي شخصية
python3 tools/work/ph2/height.py && python3 tools/pack.py   # خرائط ارتفاع الحجر والبلاط، بعد تغيير خامة ميل
bash tools/setup.sh blender         # مرة واحدة قبل سكربتات Blender
python3 tools/pack.py lm_era        # بعد تغيير نموذج في tools/work/b6/t/
python3 tools/work/b6/mkvox.py && python3 tools/build.py   # عوائق الكاميرا، بعد تحريك مظلات أو لوحات أو مبانٍ
bash tools/rel.sh "ما تغيّر"         # بناء واختبار ورفع الفرع الحالي
bash tools/rel.sh --main            # النشر، بعد موافقة فهد فقط
```
بروز الحجر وأشعة الشمس في الهواء يعملان في الوضوح العالي فقط (`POMU` في `buildings/materials.js` و`pomSet` في `core/frame-loop.js`)، وينطفئان وحدهما عند البطء.

الإحداثيات بالمتر: x شرقًا وy شمالًا، وفي three.js النقطة (x, ارتفاع, ‎-y) والاتجاه `rotation.y = a`.

## قواعد فهد الثابتة
- الرد بالعربية، قصير ويناسب الجوال. لا تسأل عند كل خطوة.
- العمل في فرع، ولا دمج في `main` إلا بموافقته.
- المستودع عام: لا صور شخصية ولا صور أرسلها فهد، ولا أرقام أو مفاتيح.
- لا رقم ولا اسم قناة مكتوبًا في اللعبة. أيقونة واتساب فقط بجانب «تصميم فهد الشيخي».
- لا بطاقات منبثقة مزعجة. الخيارات في الشريط السفلي الواحد.
- لا تكسر المهمات والقيادة والسكوتر والليل والنهار والصلاة ورمضان والخريطة والتصوير ودخول الأماكن واللمس وWASD.
- لا تعد البناء من الصفر، ولا تغيّر أشكال المباني ومواقعها وأسماء الشوارع، ولا تخترع أسماء.
- المباني والمعالم مجسمة ببروز حقيقي، لا صور مطبوعة. السيارات بلا علامات تجارية، وفي الشوارع المحيطة لا الأزقة.
- أدوات مجانية فقط، وكل أصل جديد برخصة حرة ويُسجّل في `CREDITS.md`.
- اختبر بعد كل تغيير، واذكر ما تغيّر والحجم وزمن الإطار وما تعذّر بصدق.
