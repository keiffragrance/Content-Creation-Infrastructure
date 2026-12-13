#!/usr/bin/env bash
# تنقية وتحسين الصوت بالكامل بـ FFmpeg: شيل الهوا، قلّل الوشوشة، وحّد العلو.
# الاستخدام:
#   bash Audio/clean_audio.sh input.wav output.wav
#   bash Audio/clean_audio.sh input.wav output.wav --no-denoise
set -euo pipefail

if [ "$#" -lt 2 ]; then
  echo "الاستخدام: bash Audio/clean_audio.sh <input> <output> [--no-denoise] [--lufs -14]" >&2
  exit 1
fi

IN="$1"
OUT="$2"
shift 2

DENOISE=1
LUFS="-14"
while [ "$#" -gt 0 ]; do
  case "$1" in
    --no-denoise) DENOISE=0 ;;
    --lufs) shift; LUFS="${1:?قيمة LUFS مطلوبة}" ;;
    *) echo "خيار غير معروف: $1" >&2; exit 1 ;;
  esac
  shift
done

if [ ! -f "$IN" ]; then
  echo "ملف المدخل مش موجود: $IN" >&2
  exit 1
fi
command -v ffmpeg >/dev/null 2>&1 || { echo "FFmpeg مش مثبت أو مش في PATH" >&2; exit 1; }

FILTERS="highpass=f=85"
if [ "$DENOISE" -eq 1 ]; then
  FILTERS="$FILTERS,afftdn=nf=-25"
fi
FILTERS="$FILTERS,loudnorm=I=${LUFS}:TP=-1.5:LRA=11"

echo "بمعالجة الصوت: $IN"
ffmpeg -hide_banner -loglevel error -y -i "$IN" -af "$FILTERS" -ar 48000 -ac 1 "$OUT"
echo "خلص: $OUT"
