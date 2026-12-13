# قالب ٤: المشروع الكامل

**الهدف:** من موضوع فاضي لفيديو نهائي بترجمة محروقة ونسخة عمودية.

**الوقت المتوقع:** ٤٥ دقيقة لـ ٢ ساعة، حسب جهازك.

## الخطوات بالترتيب

**١) التخطيط والكتابة** → اتبع `01-idea-to-script.md`.

**٢) الصوت** → اتبع `02-voiceover.md` لحد ما يبقى عندك `voice.wav` و`voice.srt`.

**٣) المرئيات** → اتبع `03-visuals.md`.

**٤) اكتب ملف المشروع** `projects/اسم-المشروع/project.json` (القالب في `workflows/templates/project.json`):

```json
{
  "project": "اسم المشروع",
  "resolution": [1080, 1920],
  "fps": 30,
  "audio": "voice.wav",
  "subtitles": "voice.srt",
  "scenes": [
    { "type": "image", "path": "images/01.jpg", "duration": 4, "zoom": true },
    { "type": "video", "path": "clips/broll_01.mp4", "start": 1, "duration": 5 },
    { "type": "color", "color": [10, 10, 12], "duration": 1.5 }
  ],
  "output": "output/final.mp4"
}
```

**٥) معاينة سريعة:**

```bash
python Video_Automation/build_video.py projects/اسم-المشروع/project.json --preview
```

**٦) النسخة النهائية:**

```bash
python Video_Automation/build_video.py projects/اسم-المشروع/project.json
```

**٧) حرق الترجمة (آخر خطوة):**

```bash
bash Video_Automation/burn_subs.sh projects/اسم-المشروع/output/final.mp4 \
  projects/اسم-المشروع/voice.srt projects/اسم-المشروع/output/final_subs.mp4
```

**٨) نسخة عمودية لو محتاجها:**

```bash
bash Video_Automation/vertical_export.sh projects/اسم-المشروع/output/final_subs.mp4 \
  projects/اسم-المشروع/output/final_9x16.mp4
```

## تشغيل كله بأمر واحد

```bash
bash workflows/templates/run_pipeline.sh projects/اسم-المشروع
```

## قائمة تحقق قبل الرفع

- [ ] الصوت واضح ومفيش وشوشة
- [ ] الترجمة مراجعة يدويًا (الأسماء صح)
- [ ] أول ٣ ثواني فيهم Hook
- [ ] مفيش موسيقى بحقوق غير مرخّصة
- [ ] الغلاف جاهز
- [ ] الوصف والهاشتاجات من `hooks.md`
