# ٢. الصوت

المرحلة دي بتغطي ٣ حاجات: **تفريغ صوت لنص**، **تعليق صوتي (TTS)**، **تنقية وتحسين الصوت**.

## الأدوات والملفات

| الملف | بيستخدم | بيعمل إيه |
|---|---|---|
| `transcribe.py` | faster-whisper (MIT) | يحوّل أي صوت/فيديو لـ نص + ملف ترجمة `.srt` |
| `clean_audio.sh` | FFmpeg (LGPL/GPL) | يشيل الهوا والوشوشة ويوحّد علو الصوت |
| `tts_local.md` | Piper (GPL-3.0) / Kokoro (Apache-2.0) | تعليق صوتي محلي مجاني |

## ١) تفريغ صوت لنص

```bash
pip install -r Audio/requirements.txt

python Audio/transcribe.py "projects/sample-video/voiceover.wav" --model small --lang ar
```

بيطلّع جانب الملف:

- `voiceover.txt` النص الكامل
- `voiceover.srt` الترجمة بالتوقيتات (جاهزة للحرق أو للرفع على يوتيوب)

| `--model` | الحجم | امتى تستخدمه |
|---|---|---|
| `tiny` / `base` | صغير جدًا | تجربة سريعة، تسجيل واضح |
| `small` | ٥٠٠ ميجا | **الافتراضي عندنا**: توازن كويس للعربي |
| `medium` | ١.٥ جيجا | لما تكون الدقة أهم من الوقت |
| `large-v3` | ٣ جيجا | أعلى دقة، محتاج جهاز قوي |

## ٢) تنقية الصوت

```bash
bash Audio/clean_audio.sh projects/sample-video/raw.wav projects/sample-video/clean.wav
```

بيعمل: قطع الترددات الواطية (الهوا) → تقليل الوشوشة → توحيد العلو على مستوى يوتيوب (-14 LUFS).

لو التسجيل نضيف أصلاً وعايز تسريع بس:

```bash
bash Audio/clean_audio.sh in.wav out.wav --no-denoise
```

## ٣) التعليق الصوتي

شوف `tts_local.md`. الخلاصة: **Piper** أسرع وأخف، **Kokoro** أجمد صوتًا وأثقل شوية.

## ترشيد

- فرّغ الصوت على أجزاء لو الملف أطول من ١٠ دقايق.
- متشغّلش `large-v3` إلا للنسخة النهائية.
- خلي ملفات الصوت الوسطية في مجلد `projects/` (مستثنى من Git) وامسحها بعد المشروع.
