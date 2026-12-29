# مصادر «مشوار في البلد» وتراخيصها

| العنصر | المصدر | الترخيص |
|---|---|---|
| محرك العرض three.js r128 | https://threejs.org | MIT |
| الشوارع ومخططات المباني | مساهمو OpenStreetMap — https://www.openstreetmap.org/copyright | ODbL |
| خامات الجدران والأرضيات والخشب | Poly Haven — https://polyhaven.com | CC0 |
| السماء والإضاءة المحيطة HDR: kloofendal_48d_partly_cloudy_puresky (نهار)، belfast_sunset_puresky (غروب)، kloppenheim_02_puresky (ليل) | Poly Haven — https://polyhaven.com/hdris | CC0 |
| الناس وحركتهم | Microsoft Rocketbox — https://github.com/microsoft/Microsoft-Rocketbox | MIT |
| إشارات الحديث والاستماع والالتفات (`g/j0.bin`) | مكتبة حركات Microsoft Rocketbox — https://github.com/microsoft/Microsoft-Rocketbox، منقولة بـ `tools/work/hum/gest.py` | MIT |
| حارس السوق | الجسم والرأس والحركة من Microsoft Rocketbox، والزي والقبعة مبنيان بالكود في `tools/work/hum/guard.py` | MIT |
| شخصية عصام | الرأس واليدان وهيئة الثوب من Microsoft Rocketbox، والعمامة والسديري وتطريزهما مبنية بالكود في `tools/work/hum/essam.py` | MIT |
| تفاصيل وجوه بعض الرجال: مسح رأس Lee Perry-Smith، أمثلة three.js | https://threejs.org — Infinite-Realities / Lee Perry-Smith | CC BY 3.0 |
| أجسام وملابس أساسية لبعض الشخصيات | MakeHuman — http://www.makehumancommunity.org | CC0 |
| حركة المشي والجري والوقوف | CMU Graphics Lab Motion Capture — http://mocap.cs.cmu.edu | استخدام حر |
| أصوات الكلام (dii وmiro) | OpenVoiceOS | CC BY-NC-SA 4.0 (غير تجاري) |
| فك الضغط fflate | https://github.com/101arrowz/fflate | MIT |
| تبسيط مجسمات البعيدين (أثناء البناء) | meshoptimizer — https://github.com/zeux/meshoptimizer | MIT |
| خامات 2048 القريبة: coral_fort_wall_02، white_rough_plaster، dark_wood، green_rough_planks، cobblestone_pavement، asphalt_02، granite_tile_04 | Poly Haven — https://polyhaven.com/textures | CC0 |
| ضغط الخامات KTX2 وفكها (Basis Universal transcoder) | https://github.com/BinomialLLC/basis_universal و https://github.com/KhronosGroup/KTX-Software | Apache-2.0 |
| إرشادات الرسم | مهارات CloudAI-X/threejs-skills وFreekHeijting/Three.js-Claude-Skill-Package وMuzaqil555/game-for-ai | MIT |

السيارات والرواشين وبيت نصيف وبقية المباني مجسمات مبنية خصيصًا للعبة.

- واجهة البصلي وفرن الشيخ ومحلات السمك ولحمة الراس والهريسة والمركاز وممرات الإنترلوك: نماذج مرسومة خصيصًا للعبة بالاعتماد على صور قدّمها صاحب اللعبة، بلا أصول خارجية.

- تفاصيل جدة زمان (الحمير وعربات الماء والسقّا والماعز والمرجيحة والبسطات وزاوية الجيلاني والسيارة القديمة): نماذج مولّدة بالكود (`tools/work/lm/zaman.py`)، وملابس أهلها مرسومة على أجسام MakeHuman وحركة CMU (`tools/work/hum/zaman_people.py`)، بالاعتماد على صور قدّمها صاحب اللعبة وليست في المستودع.

- بيت نصيف ومركز المحمل ومركز الكورنيش من الداخل: نماذج مرسومة خصيصًا للعبة (`tools/work/lm/nasif_in.py` و`mall.py` و`corn_in.py`) بضوء مخبوز في Blender، ونقوش السجاد والأقمشة مرسومة بالكود (`src/buildings/room-textiles.js`)، بالاعتماد على صور قدّمها صاحب اللعبة وليست في المستودع. أسماء المحلات عامة وليست علامات.

- أيقونة التطبيق `icon-*.png`: رسم أصلي بالكود (`tools/icon.py`).
- حروف «البلد» المجسمة على عمارة البلد: خط Aref Ruqaa لعبدالله عارف وخالد حسني، رخصة SIL OFL 1.1.
- الحروف المجسمة على عمارة الملكة ودارة القهوة: خط Lalezar لبرنا إيزدپناه، رخصة SIL OFL 1.1.
- عمارة بقشان: نموذج مرسوم خصيصًا للعبة بالكود (`tools/work/lm/bugshan.py`) اعتمادًا على صور قدّمها صاحب اللعبة وليست في المستودع. حروف السطح من خط Archivo Black، رخصة SIL OFL 1.1.
