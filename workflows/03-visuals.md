# قالب ٣: المرئيات

**الهدف:** صور ومشاهد وأغلفة للفيديو.

**المدخلات:** قائمة اللقطات اللي في آخر `script.md`.

**المخرجات:** `images/` و`clips/` و`cover.jpg`.

## الخطوات

**١) ولّد أو صوّر المشاهد.** من `Visuals/image_prompts_ar.md`، أو صوّر المنتج بنفسك (أسرع وأصدق).

**٢) شيل خلفية الصور اللي محتاجة:**

```bash
python Visuals/remove_background.py projects/اسم-المشروع/images \
  --out-dir projects/اسم-المشروع/images_no_bg --alpha
```

**٣) اعمل الغلاف:**

```bash
bash Visuals/thumbnail.sh projects/اسم-المشروع/output/final.mp4 projects/اسم-المشروع/cover.jpg --time 00:00:03
python Visuals/add_text_to_image.py projects/اسم-المشروع/cover.jpg "عنوان قصير" \
  --out projects/اسم-المشروع/cover_final.jpg --font "C:/Windows/Fonts/arialbd.ttf"
```

**٤) رتّب الملفات بالأسماء اللي هتستخدمها في `project.json`:**

```
images/01.jpg
images/02.jpg
clips/broll_01.mp4
```

## قواعد

- كل صورة لازم تكون بنفس مقاس الفيديو أو أكبر، وإلا هتبان مبكسلة.
- صور المنتجات: خلفية نضيفة وإضاءة واحدة. الـ AI بيتوه في التفاصيل الصغيرة زي الكتابة على العبوة.
- سجّل البرومبت اللي نجح في `project.json` تحت `prompts`.

## ترشيد

- ولّد بدقة صغيرة لحد ما تعجبك الفكرة، وبعدين كبّر النسخة النهائية مرة واحدة.
- متولّدش ٥٠ صورة عشان تختار ٥. حدد ٦-٨ صور مطلوبة من السكريبت وولّدها.
