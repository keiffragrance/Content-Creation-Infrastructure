#!/usr/bin/env python3
"""كتابة نص عربي على صورة (غلاف) بخط متصل صح ومن اليمين للشمال.

مثال:
    python Visuals/add_text_to_image.py cover.jpg "٣ أخطاء في تصوير المنتجات" --out cover_final.jpg
"""

from __future__ import annotations

import argparse
import pathlib
import sys


def prepare_arabic(text: str) -> str:
    """تجهيز النص العربي للرسم.

    لو Pillow مبني مع libraqm، هو بيعمل توصيل الحروف واتجاه RTL بنفسه، فبنمرر النص زي ما هو.
    لو مش موجود، بنستخدم arabic-reshaper + python-bidi.
    """
    try:
        from PIL import features
    except ImportError:
        features = None

    if features is not None and features.check("raqm"):
        return text

    try:
        import arabic_reshaper
        from bidi.algorithm import get_display
    except ImportError:
        sys.exit(
            "نسخة Pillow عندك مش فيها دعم تشكيل الحروف العربية (libraqm).\n"
            "الحل: pip install arabic-reshaper python-bidi\n"
            "أو ثبّت Pillow من wheel بيحتوي libraqm."
        )
    return get_display(arabic_reshaper.reshape(text))


def main() -> None:
    parser = argparse.ArgumentParser(description="كتابة نص عربي على صورة باستخدام Pillow")
    parser.add_argument("image", help="مسار الصورة")
    parser.add_argument("text", help="النص المطلوب")
    parser.add_argument("--out", default=None, help="مسار المخرج (افتراضي: <name>_text.jpg)")
    parser.add_argument("--font", default=None, help="مسار ملف خط .ttf (لازم خط بيدعم العربي)")
    parser.add_argument("--size", type=int, default=72, help="حجم الخط (افتراضي 72)")
    parser.add_argument("--position", default="bottom", choices=["top", "center", "bottom"], help="مكان النص")
    parser.add_argument("--color", default="#FFFFFF", help="لون النص HEX")
    parser.add_argument("--stroke", type=int, default=4, help="سُمك الحد الأسود حوالين النص")
    args = parser.parse_args()

    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        sys.exit("محتاج تثبيت المكتبات: pip install -r Visuals/requirements.txt")

    shaped = prepare_arabic(args.text)

    image_path = pathlib.Path(args.image)
    if not image_path.exists():
        sys.exit(f"الصورة مش موجودة: {image_path}")

    out_path = pathlib.Path(args.out) if args.out else image_path.with_name(image_path.stem + "_text.jpg")

    font_path = args.font
    if font_path is None:
        candidates = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
            "C:/Windows/Fonts/arialbd.ttf",
        ]
        for candidate in candidates:
            if pathlib.Path(candidate).exists():
                font_path = candidate
                break
    if font_path is None or not pathlib.Path(font_path).exists():
        sys.exit("محتاج خط عربي: نزّل خط زي Cairo أو Tajawal وحطه بـ --font \"path/font.ttf\"")

    image = Image.open(image_path).convert("RGB")
    draw = ImageDraw.Draw(image)
    font = ImageFont.truetype(font_path, args.size)

    box = draw.textbbox((0, 0), shaped, font=font, stroke_width=args.stroke)
    text_width = box[2] - box[0]
    text_height = box[3] - box[1]

    margin = 40
    if args.position == "top":
        y = margin
    elif args.position == "center":
        y = (image.height - text_height) // 2
    else:
        y = image.height - text_height - margin - 20
    x = (image.width - text_width) // 2

    draw.text(
        (x, y),
        shaped,
        font=font,
        fill=args.color,
        stroke_width=args.stroke,
        stroke_fill="#000000",
    )
    image.save(out_path, quality=92)
    print(f"اتحفظ: {out_path}")


if __name__ == "__main__":
    main()
