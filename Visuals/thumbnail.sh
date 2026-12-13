#!/usr/bin/env bash
# سحب فريم من فيديو وتحويله لغلاف 1280x720 جاهز.
# الاستخدام: bash Visuals/thumbnail.sh video.mp4 cover.jpg [--time 00:00:03]
set -euo pipefail

if [ "$#" -lt 2 ]; then
  echo "الاستخدام: bash Visuals/thumbnail.sh <video> <out.jpg> [--time 00:00:03]" >&2
  exit 1
fi

IN="$1"; OUT="$2"; shift 2
TIME="00:00:03"
while [ "$#" -gt 0 ]; do
  case "$1" in
    --time) shift; TIME="${1:?وقت مطلوب}" ;;
    *) echo "خيار غير معروف: $1" >&2; exit 1 ;;
  esac
  shift
done

[ -f "$IN" ] || { echo "الفيديو مش موجود: $IN" >&2; exit 1; }
command -v ffmpeg >/dev/null 2>&1 || { echo "FFmpeg مش مثبت أو مش في PATH" >&2; exit 1; }
mkdir -p "$(dirname "$OUT")"

ffmpeg -hide_banner -loglevel error -y -ss "$TIME" -i "$IN" -frames:v 1 \
  -vf "scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720" \
  -q:v 2 "$OUT"

echo "خلص: $OUT"
