#!/usr/bin/env bash
# تصدير نسخة عمودية 1080x1920 (ريلز / تيك توك / شورتس) بخلفية مموّهة من نفس الفيديو.
# الاستخدام: bash Video_Automation/vertical_export.sh in.mp4 out_9x16.mp4 [--crf 20]
set -euo pipefail

if [ "$#" -lt 2 ]; then
  echo "الاستخدام: bash Video_Automation/vertical_export.sh <in.mp4> <out.mp4> [--crf 20]" >&2
  exit 1
fi

IN="$1"; OUT="$2"; shift 2
CRF="20"
while [ "$#" -gt 0 ]; do
  case "$1" in
    --crf) shift; CRF="${1:?قيمة مطلوبة}" ;;
    *) echo "خيار غير معروف: $1" >&2; exit 1 ;;
  esac
  shift
done

[ -f "$IN" ] || { echo "الفيديو مش موجود: $IN" >&2; exit 1; }
command -v ffmpeg >/dev/null 2>&1 || { echo "FFmpeg مش مثبت أو مش في PATH" >&2; exit 1; }
mkdir -p "$(dirname "$OUT")"

echo "بتصدير نسخة 9:16 ..."
ffmpeg -hide_banner -loglevel error -y -i "$IN" -filter_complex "\
[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=25[bg];\
[0:v]scale=1080:-2:force_original_aspect_ratio=decrease[fg];\
[bg][fg]overlay=(W-w)/2:(H-h)/2,format=yuv420p[v]" \
  -map "[v]" -map 0:a? \
  -c:v libx264 -preset medium -crf "$CRF" -c:a aac -b:a 192k -movflags +faststart \
  "$OUT"

echo "خلص: $OUT"
