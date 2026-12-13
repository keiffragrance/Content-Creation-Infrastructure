# قالب ٥: نسخة عمودية قصيرة

**الهدف:** فيديو ١٥-٦٠ ثانية جاهز للريلز / تيك توك / شورتس.

## القواعد اللي بنشتغل بيها

1. **٩:١٦ من الأول**، مش قص من نسخة أفقية.
2. **الهوك في أول ثانية**، مفيش مقدمة ولا لوجو.
3. **جملة واحدة لكل مشهد**، ومشهد جديد كل ٢-٣ ثواني.
4. **الترجمة كبيرة ومقروءة** (حجم 26-30).
5. **موسيقى واطية** تحت الصوت (0.1 من مستوى التعليق).

## الخطوات

**١) اعمل سكريبت قصير** (٦٠-٩٠ كلمة):

```bash
python Scripts/write_with_local_ai.py --stage hooks --topic "الموضوع" \
  --in projects/اسم-المشروع/script.md --out projects/اسم-المشروع/short_hooks.md
```

اختار Hook واحد، واكتب ٤-٦ جمل تحته.

**٢) سجّل الصوت** ونضّفه بـ `Audio/clean_audio.sh`.

**٣) الترجمة:**

```bash
python Audio/transcribe.py projects/اسم-المشروع/short_voice.wav --model small --lang ar
```

**٤) فيديو عمودي من صور أو مقاطع:**

```bash
python Video_Automation/build_video.py projects/اسم-المشروع/short_project.json
bash Video_Automation/burn_subs.sh projects/اسم-المشروع/output/short.mp4 \
  projects/اسم-المشروع/short_voice.srt projects/اسم-المشروع/output/short_subs.mp4 --size 28
```

**٥) لو عندك فيديو أفقي وعايز نسخة عمودية سريعة:**

```bash
bash Video_Automation/vertical_export.sh projects/اسم-المشروع/output/final.mp4 \
  projects/اسم-المشروع/output/final_9x16.mp4
```

## ترشيد

- القصير أسرع تنتجه وأعلى وصول. اعمل ٣ نسخ قصيرة من فيديو طويل واحد بدل ما تعمل ٤ فيديوهات من الأول.
- نفس الأصول (صور وصوت) تتستخدم في الطويل والقصير.
