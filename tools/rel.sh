#!/bin/bash
# النشر:  bash tools/rel.sh "رسالة"   يبني ويختبر ويرفع الفرع الحالي (ليس main)
#         bash tools/rel.sh --main     يدمج الفرع الحالي في main وينشره. بعد موافقة فهد فقط
set -e; cd "$(dirname "$0")/.."; B=$(git branch --show-current); G="git -c user.name=Falkalil -c user.email=Falkalil@users.noreply.github.com"
if [ "$1" = --main ]; then
  [ "$B" != main ] && [ -z "$(git status --porcelain)" ] || { echo "احفظ التغييرات في فرع غير main أولًا"; exit 1; }
  python3 tools/build.py --check; python3 tools/test/quick.py; git fetch -q origin
  git merge-base --is-ancestor origin/main HEAD || { echo "main متقدم على الفرع، ادمجه أولًا"; exit 1; }
  git push origin "HEAD:main"; exit
fi
[ -n "$1" ] || { echo 'اكتب رسالة: bash tools/rel.sh "ما تغيّر"'; exit 1; }
[ "$B" != main ] || { echo "اعمل في فرع، لا في main مباشرة"; exit 1; }
python3 tools/build.py; python3 tools/test/quick.py; git add -A
if git diff --cached --name-only | grep -iE '(p_hero|uploads/|private/|\.heic$|\.(jpe?g|png)$)' | grep -vE '^(og\.jpg|icon-(180|192|512|mask)\.png)$'; then echo "صور ضمن الرفع. راجعها أولًا"; git reset -q; exit 1; fi
$G commit -qm "$1"; git push -u origin "$B"; git log --oneline -1
