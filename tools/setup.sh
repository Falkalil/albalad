#!/bin/bash
# سكربتات Blender والخبز تستخدم المسار /home/claude/work ، فيُربط بمجلد tools/work
set -e; R="$(cd "$(dirname "$0")/.." && pwd)"; mkdir -p "$R/tools/work/b6/t" "$R/tools/work/b6/k"
if [ ! -e /home/claude/work ]; then mkdir -p /home/claude; ln -s "$R/tools/work" /home/claude/work; fi
[ -e "$R/tools/work/b5" ] || ln -s b6 "$R/tools/work/b5"
python3 -c "import playwright" 2>/dev/null || pip install -q --break-system-packages playwright
[ "$1" = blender ] && { python3 -c "import bpy" 2>/dev/null || pip install -q --break-system-packages bpy numpy scipy opencv-python-headless pillow; }
echo "جاهز. العمل في $R"
