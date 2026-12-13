#!/usr/bin/env bash
# تشغيل مراحل المشروع كلها بأمر واحد. كل خطوة بتتخطى لو مدخلاتها مش موجودة.
# الاستخدام: bash workflows/templates/run_pipeline.sh projects/اسم-المشروع
set -euo pipefail

DIR="${1:?الاستخدام: bash workflows/templates/run_pipeline.sh <مجلد-المشروع>}"
cd "$(dirname "$0")/../.."   # جذر المستودع

[ -d "$DIR" ] || { echo "المجلد مش موجود: $DIR" >&2; exit 1; }
[ -f "$DIR/project.json" ] || { echo "محتاج $DIR/project.json (انسخه من workflows/templates/project.json)" >&2; exit 1; }

TOPIC=$(python3 -c "import json,sys; print(json.load(open('$DIR/project.json', encoding='utf-8')).get('project',''))" 2>/dev/null || echo "")

echo "== ١) المخطط =="
if [ ! -f "$DIR/outline.md" ]; then
  python3 Scripts/write_with_local_ai.py --stage outline --topic "$TOPIC" --out "$DIR/outline.md"
else
  echo "موجود: $DIR/outline.md (اتخطى)"
fi

echo "== ٢) السكريبت =="
if [ ! -f "$DIR/script.md" ]; then
  python3 Scripts/write_with_local_ai.py --stage script --topic "$TOPIC" --in "$DIR/outline.md" --out "$DIR/script.md"
else
  echo "موجود: $DIR/script.md (اتخطى)"
fi

echo "== ٣) تنقية الصوت =="
if [ -f "$DIR/voice_raw.wav" ] && [ ! -f "$DIR/voice.wav" ]; then
  bash Audio/clean_audio.sh "$DIR/voice_raw.wav" "$DIR/voice.wav"
elif [ -f "$DIR/voice.wav" ]; then
  echo "موجود: $DIR/voice.wav (اتخطى)"
else
  echo "مفيش voice_raw.wav — سجّل الصوت أو ولّده، وبعدين شغّل السكربت تاني."
fi

echo "== ٤) الترجمة =="
if [ -f "$DIR/voice.wav" ] && [ ! -f "$DIR/voice.srt" ]; then
  python3 Audio/transcribe.py "$DIR/voice.wav" --model small --lang ar
elif [ -f "$DIR/voice.srt" ]; then
  echo "موجود: $DIR/voice.srt (اتخطى)"
fi

echo "== ٥) بناء الفيديو =="
python3 Video_Automation/build_video.py "$DIR/project.json"

echo "== ٦) حرق الترجمة =="
if [ -f "$DIR/voice.srt" ] && [ -f "$DIR/output/final.mp4" ]; then
  bash Video_Automation/burn_subs.sh "$DIR/output/final.mp4" "$DIR/voice.srt" "$DIR/output/final_subs.mp4"
else
  echo "اتخطى: محتاج voice.srt و output/final.mp4"
fi

echo "== ٧) نسخة 9:16 =="
if [ -f "$DIR/output/final_subs.mp4" ]; then
  bash Video_Automation/vertical_export.sh "$DIR/output/final_subs.mp4" "$DIR/output/final_9x16.mp4"
else
  echo "اتخطى: محتاج output/final_subs.mp4"
fi

echo
echo "خلص. المخرجات في $DIR/output/"
