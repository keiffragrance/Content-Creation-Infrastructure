# قالب ١: من الفكرة للسكريبت

**الهدف:** موضوع في دماغك → مخطط → سكريبت جاهز للقراءة.

**المدخلات:** موضوع الفيديو (سطر واحد).

**المخرجات:** `outline.md` و`script.md` و`hooks.md`.

## الخطوات

**١) اعمل مجلد المشروع:**

```bash
mkdir -p projects/اسم-المشروع
cp workflows/templates/project.json projects/اسم-المشروع/project.json
```

**٢) بحث سريع (اختياري):**

```bash
python Scripts/write_with_local_ai.py --stage research --topic "الموضوع" \
  --out projects/اسم-المشروع/research.md
```

**٣) المخطط:**

```bash
python Scripts/write_with_local_ai.py --stage outline --topic "الموضوع" \
  --out projects/اسم-المشروع/outline.md
```

**٤) السكريبت:**

```bash
python Scripts/write_with_local_ai.py --stage script --topic "الموضوع" \
  --in projects/اسم-المشروع/outline.md --out projects/اسم-المشروع/script.md
```

**٥) العناوين والافتتاحيات:**

```bash
python Scripts/write_with_local_ai.py --stage hooks --topic "الموضوع" \
  --in projects/اسم-المشروع/script.md --out projects/اسم-المشروع/hooks.md
```

**٦) اقرا السكريبت بصوت عالي.** لو لسانك اتلخبط في جملة، قصّرها. ده أهم تعديل في المرحلة دي.

## المخرج للمرحلة اللي بعدها

`script.md` جاهز للقراءة → `02-voiceover.md`

## ترشيد

- النموذج `llama3.1:8b` كافي. متستخدمش نماذج أكبر للكتابة، الفرق مش مستاهل الوقت.
- لو الجهاز بطيء، `qwen2.5:3b` بيطلّع نتيجة معقولة في ثلث الوقت.
