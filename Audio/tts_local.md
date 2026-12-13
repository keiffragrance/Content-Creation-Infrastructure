# تعليق صوتي محلي مجاني (TTS)

فيه اختيارين مفتوحين المصدر، والاتنين من غير اشتراك ومن غير إنترنت بعد التنزيل.

## الخيار ١: Piper (الأسرع والأخف)

- الرخصة: GPL-3.0
- الرابط: https://github.com/OHF-Voice/piper1-gpl
- بيشتغل أسرع من الوقت الحقيقي على المعالج العادي.

```bash
pip install piper-tts
# نزّل صوت عربي من صفحة الأصوات في المستودع، وبعدين:
piper --model ar_JO-kareem-medium.onnx --output_file out.wav < script.txt
```

بيتحكم في سرعة الكلام والوقفات من إعدادات الصوت. مناسب للسكريبتات الطويلة.

## الخيار ٢: Kokoro (جودة أعلى)

- الرخصة: Apache-2.0
- الرابط: https://github.com/hexgrad/kokoro
- جودة أعلى وطبيعية أكتر، ومحتاج ذاكرة أكبر ووقت أطول.

```bash
pip install kokoro soundfile
```

```python
from kokoro import KPipeline
import soundfile as sf

pipeline = KPipeline(lang_code="a")  # a = إنجليزي أمريكي
text = "اكتب هنا النص"
for i, (gs, ps, audio) in enumerate(pipeline(text, voice="af_heart")):
    sf.write(f"part_{i}.wav", audio, 24000)
```

> لو الصوت العربي مش متاح في نسختك، استخدم Piper بالصوت العربي، أو سجّل صوتك انت. ده أرخص وأصدق حل.

## بعد ما تطلّع الصوت

1. نضّفه: `bash Audio/clean_audio.sh voice_raw.wav voice_clean.wav`
2. لو محتاج ترجمة من الصوت: `python Audio/transcribe.py voice_clean.wav --model small --lang ar`

## ملاحظات

- متستخدمش أصوات ناس مش بتاعتك من غير إذن.
- سجّل في `project.json` اسم الأداة والصوت اللي استخدمته، عشان لو حد سأل تبقى عارف.
