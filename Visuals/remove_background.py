#!/usr/bin/env python3
"""إزالة خلفية الصور باستخدام rembg (MIT، مجاني، محلي).

مثال:
    python Visuals/remove_background.py image.jpg
    python Visuals/remove_background.py "projects/sample-video/صور" --out-dir "projects/sample-video/بدون-خلفية"
"""

from __future__ import annotations

import argparse
import pathlib
import sys

SUPPORTED = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def main() -> None:
    parser = argparse.ArgumentParser(description="إزالة خلفية صورة أو مجلد صور (rembg)")
    parser.add_argument("input", help="صورة أو مجلد")
    parser.add_argument("--out-dir", default=None, help="مجلد المخرجات (افتراضي: مجلد _no_bg جانب المدخل)")
    parser.add_argument("--alpha", action="store_true", help="حفظ الشفافية بدل الخلفية البيضا")
    parser.add_argument("--model", default="u2net", help="اسم النموذج في rembg (افتراضي u2net)")
    args = parser.parse_args()

    try:
        from rembg import remove
        from PIL import Image
    except ImportError:
        sys.exit("محتاج تثبيت المكتبات: pip install -r Visuals/requirements.txt")

    source = pathlib.Path(args.input)
    if not source.exists():
        sys.exit(f"المسار مش موجود: {source}")

    if source.is_dir():
        files = sorted(p for p in source.iterdir() if p.suffix.lower() in SUPPORTED)
        out_dir = pathlib.Path(args.out_dir) if args.out_dir else source.parent / (source.name + "_no_bg")
    else:
        files = [source]
        out_dir = pathlib.Path(args.out_dir) if args.out_dir else source.parent / (source.stem + "_no_bg")

    if not files:
        sys.exit("مفيش صور مدعومة في المسار ده.")

    out_dir.mkdir(parents=True, exist_ok=True)
    done = 0
    for path in files:
        try:
            image = Image.open(path)
            result = remove(image, model_name=args.model)
            if not args.alpha:
                background = Image.new("RGB", result.size, (255, 255, 255))
                if result.mode in ("RGBA", "LA"):
                    background.paste(result, mask=result.split()[-1])
                else:
                    background.paste(result)
                result = background
                target = out_dir / (path.stem + ".jpg")
            else:
                target = out_dir / (path.stem + ".png")
            result.save(target)
            done += 1
            print(f"تم: {target}")
        except Exception as error:  # noqa: BLE001
            print(f"فشل على {path}: {error}", file=sys.stderr)

    print(f"خلص: {done} من {len(files)} صورة.")
    if done == 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
