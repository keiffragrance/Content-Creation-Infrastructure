#!/usr/bin/env python3
"""تفريغ صوت/فيديو لنص + ملف ترجمة SRT باستخدام faster-whisper (MIT، مجاني، محلي).

مثال:
    python Audio/transcribe.py "projects/voice.wav" --model small --lang ar
"""

from __future__ import annotations

import argparse
import pathlib
import sys


def format_timestamp(seconds: float, sep: str = ",") -> str:
    if seconds < 0:
        seconds = 0.0
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int(round((seconds - int(seconds)) * 1000))
    if millis == 1000:
        millis = 0
        secs += 1
    return f"{hours:02d}:{minutes:02d}:{secs:02d}{sep}{millis:03d}"


def write_srt(segments, out_path: pathlib.Path) -> None:
    lines = []
    for index, segment in enumerate(segments, start=1):
        text = segment.text.strip()
        if not text:
            continue
        lines.append(str(index))
        lines.append(
            f"{format_timestamp(segment.start)} --> {format_timestamp(segment.end)}"
        )
        lines.append(text)
        lines.append("")
    out_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="تفريغ صوت لنص + SRT (faster-whisper)")
    parser.add_argument("audio", help="ملف الصوت أو الفيديو")
    parser.add_argument("--model", default="small", help="tiny/base/small/medium/large-v3 (افتراضي small)")
    parser.add_argument("--lang", default=None, help="كود اللغة مثل ar أو en (اتركه فاضي للكشف التلقائي)")
    parser.add_argument("--out-dir", default=None, help="مجلد المخرجات (افتراضي: جانب الملف الأصلي)")
    parser.add_argument("--device", default="cpu", help="cpu أو cuda")
    parser.add_argument("--compute-type", default="int8", help="int8 للـ CPU، float16 للـ GPU")
    args = parser.parse_args()

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("محتاج تثبيت المكتبة: pip install -r Audio/requirements.txt")

    audio_path = pathlib.Path(args.audio)
    if not audio_path.exists():
        sys.exit(f"الملف مش موجود: {audio_path}")

    out_dir = pathlib.Path(args.out_dir) if args.out_dir else audio_path.parent
    out_dir.mkdir(parents=True, exist_ok=True)

    print(f"بتحميل النموذج {args.model} على {args.device} ...")
    model = WhisperModel(args.model, device=args.device, compute_type=args.compute_type)

    print("بتفريغ الصوت ...")
    segments, info = model.transcribe(
        str(audio_path),
        language=args.lang,
        vad_filter=True,
        beam_size=5,
    )
    segments = list(segments)

    if not segments:
        sys.exit("مفيش كلام اتعرّف عليه في الملف. اتأكد من الصوت أو جرّب نموذج أكبر.")

    text = " ".join(segment.text.strip() for segment in segments).strip()
    txt_path = out_dir / (audio_path.stem + ".txt")
    srt_path = out_dir / (audio_path.stem + ".srt")
    txt_path.write_text(text + "\n", encoding="utf-8")
    write_srt(segments, srt_path)

    duration = getattr(info, "duration", 0) or 0
    print(f"اللغة: {info.language} (ثقة {getattr(info, 'language_probability', 0):.2f})")
    print(f"المدة: {duration:.1f} ثانية | عدد المقاطع: {len(segments)}")
    print(f"اتحفظ: {txt_path}")
    print(f"اتحفظ: {srt_path}")


if __name__ == "__main__":
    main()
