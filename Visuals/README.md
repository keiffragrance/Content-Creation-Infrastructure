# ٣. المرئيات

المرحلة دي بتغطي: **توليد الصور**، **إزالة الخلفية**، **تحسين الدقة**، **عمل الغلاف (Thumbnail)**.

| الملف | بيستخدم | بيعمل إيه |
|---|---|---|
| `remove_background.py` | rembg (MIT) | يشيل خلفية صورة أو مجلد صور كامل |
| `thumbnail.sh` | FFmpeg | يسحب فريم من الفيديو ويعمله غلاف 1280x720 |
| `add_text_to_image.py` | Pillow (MIT-CMU) | يكتب نص عربي على الصورة (بعربي متصل صح) |
| `image_prompts_ar.md` | — | برومبتات جاهزة لتوليد صور المنتجات والمشاهد |

## ١) إزالة الخلفية

```bash
pip install -r Visuals/requirements.txt
python Visuals/remove_background.py "projects/sample-video/صور" --out-dir "projects/sample-video/بدون-خلفية"
```

- بيشتغل على صورة واحدة أو مجلد كامل.
- أول مرة بينزّل النموذج (حوالي ١٧٠ ميجا) وبيبقى على الجهاز بعد كده.
- `--alpha` بيحفظ الشفافية، ومن غيره بيحط خلفية بيضا.

## ٢) الغلاف (Thumbnail)

```bash
bash Visuals/thumbnail.sh projects/sample-video/final.mp4 projects/sample-video/cover.jpg --time 00:00:03
python Visuals/add_text_to_image.py projects/sample-video/cover.jpg "٣ أخطاء في تصوير المنتجات" --out projects/sample-video/cover_final.jpg
```

`add_text_to_image.py` بيكتب العربي صح بطريقتين: لو نسخة Pillow عندك فيها دعم `libraqm` (الافتراضي في النسخ الحديثة) بيتولّى التوصيل والاتجاه لوحده، ولو مش موجودة بيرجع لمكتبتي `arabic-reshaper` و`python-bidi`. الاتنين متسجلين في `requirements.txt` عشان يشتغل على أي جهاز.

**الخط مهم:** استخدم خط عربي حقيقي زي **Noto Naskh Arabic** أو **Cairo** أو **Tajawal**. خطوط زي Arial القديمة بتطلع حروف مقطّعة. مرّر مسار الخط بـ `--font`.

## ٣) توليد الصور محليًا

شوف `image_prompts_ar.md` للبرومبتات، و`docs/TOOLS.md` لخطوات تثبيت ComfyUI.

القاعدة الاقتصادية: **ولّد على دقة صغيرة الأول** (مثلاً 512x512) لحد ما تعجبك الفكرة، وبعدين كبّر النسخة النهائية مرة واحدة.

## ٤) تحسين الدقة

Real-ESRGAN (BSD-3-Clause) للتكبير من غير بكسلة. بيشتغل من سطر أوامر:

```bash
python inference_realesrgan.py -n RealESRGAN_x4plus -i input.png -o output/
```

(لازم تنزّله من مستودعه: https://github.com/xinntao/Real-ESRGAN)
