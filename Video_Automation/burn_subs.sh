#!/usr/bin/env bash
# حرق ملف ترجمة SRT جوه الفيديو باستخدام FFmpeg + libass (بيوصّل الحروف العربية صح).
# الاستخدام:
#   bash Video_Automation/burn_subs.sh video.mp4 subs.srt out.mp4
#   bash Video_Automation/burn_subs.sh video.mp4 subs.srt out.mp4 --font "Cairo" --size 26
set -euo pipefail

if [ "$#" -lt 3 ]; then
  echo "الاستخدام: bash Video_Automation/burn_subs.sh <video> <subs.srt> <out.mp4> [--font NAME] [--size N]" >&2
  exit 1
fi

IN="$1"; SRT="$2"; OUT="$3"; shift 3
FONT="DejaVu Sans"
SIZE="24"
while [ "$#" -gt 0 ]; do
  case "$1" in
    --font) shift; FONT="${1:?اسم خط مطلوب}" ;;
    --size) shift; SIZE="${1:?حجم مطلوب}" ;;
    *) echo "خيار غير معروف: $1" >&2; exit 1 ;;
  esac
  shift
done

[ -f "$IN" ] || { echo "الفيديو مش موجود: $IN" >&2; exit 1; }
[ -f "$SRT" ] || { echo "ملف الترجمة مش موجود: $SRT" >&2; exit 1; }
command -v ffmpeg >/dev/null 2>&1 || { echo "FFmpeg مش مثبت أو مش في PATH" >&2; exit 1; }
mkdir -p "$(dirname "$OUT")"

# libass بيقرأ مسار الملف من الفلتر، فبنهرّب النقطتين والشرطة المائلة العكسية
ESCAPED_SRT=$(printf '%s' "$SRT" | sed -e 's/\\/\\\\/g' -e "s/:/\\\\:/g" -e "s/'/\\\\'/g")

STYLE="FontName=${FONT},FontSize=${SIZE},PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=70"

echo "بحرق الترجمة ..."
ffmpeg -hide_banner -loglevel error -y -i "$IN" \
  -vf "subtitles=${ESCAPED_SRT}:force_style='${STYLE}'" \
  -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p \
  -c:a copy "$OUT"

echo "خلص: $OUT"
