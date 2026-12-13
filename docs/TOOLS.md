# جدول الأدوات: إيه اللي بنستخدمه وليه

كل الأدوات هنا **مجانية ومفتوحة المصدر** بالكامل. التراخيص والروابط اتأكدنا منها من GitHub مباشرة يوم ١٣ ديسمبر ٢٠٢٦.

## ١. الفكرة والبحث والكتابة (`Scripts/`)

| الأداة | الترخيص | بتعمل إيه | بنستخدمها فين |
|---|---|---|---|
| [Ollama](https://github.com/ollama/ollama) | MIT | بيشغّل نماذج لغوية على جهازك (مجانًا، بدون إنترنت بعد التنزيل) | توليد أفكار، مخطط فيديو، تحويل المخطط لسكريبت |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | MIT | نفس الفكرة بس على المعالج (CPU) من غير كارت شاشة | الأجهزة الضعيفة |
| [transformers](https://github.com/huggingface/transformers) | Apache-2.0 | مكتبة نماذج جاهزة | لو حبيت تستخدم نموذج معيّن بالكود |

**ملاحظة:** النماذج نفسها ليها رخص منفصلة (Llama 3.1، Qwen، Mistral...). النماذج اللي بنستخدمها في القوالب مسموح استخدامها تجاريًا، وبنسجل اسم الرخصة في ملف المشروع.

## ٢. الصوت (`Audio/`)

| الأداة | الترخيص | بتعمل إيه | ملاحظة |
|---|---|---|---|
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | MIT | تفريغ الصوت لنص مع توقيتات | الخيار الافتراضي عندنا: أسرع من Whisper الأصلي وأخف على الذاكرة |
| [Whisper](https://github.com/openai/whisper) | MIT | تفريغ صوت لنص | الأصل، دقة عالية |
| [WhisperX](https://github.com/m-bain/whisperX) | BSD-2-Clause | تفريغ بتوقيت على مستوى الكلمة | للترجمة اللي بتظهر كلمة كلمة |
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | GPL-3.0 | تعليق صوتي محلي سريع | خفيف جدًا، بيشتغل على أي جهاز |
| [Kokoro](https://github.com/hexgrad/kokoro) | Apache-2.0 | تعليق صوتي محلي بجودة أعلى | محتاج ذاكرة أكتر |
| [Coqui TTS](https://github.com/coqui-ai/TTS) | MPL-2.0 | تعليق صوتي واستنساخ صوت | المشروع توقف عن التطوير (آخر تحديث ٢٠٢٤)؛ بنستخدمه كخيار تاني بس |
| [Demucs](https://github.com/facebookresearch/demucs) | MIT | فصل الصوت عن الموسيقى | المستودع مؤرشف لكنه شغال |
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | LGPL-2.1+ (أو GPL حسب البناء) | تنقية الصوت، تسوية الصوت، تحويل الصيغ | العمود الفقري لكل حاجة صوت وفيديو |

## ٣. المرئيات (`Visuals/`)

| الأداة | الترخيص | بتعمل إيه | ملاحظة |
|---|---|---|---|
| [ComfyUI](https://github.com/Comfy-Org/ComfyUI) | GPL-3.0 | توليد صور محلي (Stable Diffusion / FLUX) | بيشتغل على كارت شاشة أو CPU ببطء |
| [Stable Diffusion WebUI](https://github.com/AUTOMATIC1111/stable-diffusion-webui) | AGPL-3.0 | واجهة سهلة لتوليد الصور | أبسط للمبتدئ |
| [rembg](https://github.com/danielgatis/rembg) | MIT | إزالة الخلفية من الصور | بديل مجاني لمواقع إزالة الخلفية |
| [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | BSD-3-Clause | تحسين دقة الصور | تكبير صور المنتجات من غير ما تتبكسل |
| [Pillow](https://github.com/python-pillow/Pillow) | MIT-CMU | معالجة الصور بالكود | كتابة نص على صورة، قص، تحجيم |
| [OpenCV](https://github.com/opencv/opencv) | Apache-2.0 | معالجة صور وفيديو بالكود | كشف الوش، تثبيت الاهتزاز، تحليل الإطارات |

## ٤. المونتاج وإنتاج الفيديو (`Video_Automation/`)

| الأداة | الترخيص | بتعمل إيه | ملاحظة |
|---|---|---|---|
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | LGPL-2.1+ / GPL | قص، دمج، حرق ترجمة، تصدير 9:16 | أسرع وأدق من أي برنامج |
| [MoviePy](https://github.com/Zulko/moviepy) | MIT | مونتاج بالكود (تركيب مشاهد + صوت) | اللي بيبني الفيديو من `project.json` |
| [auto-editor](https://github.com/WyattBlue/auto-editor) | Unlicense | بيقطع الصمت تلقائيًا | بيقصّر الفيديو من غير مونتاج يدوي |
| [LosslessCut](https://github.com/mifi/lossless-cut) | GPL-2.0 | قص بدون إعادة ترميز | سريع جدًا، بدون فقدان جودة |
| [Kdenlive](https://github.com/KDE/kdenlive) | GPL-3.0 | مونتاج بواجهة رسومية | بديل مجاني لبرامج المونتاج المدفوعة |
| [Shotcut](https://github.com/mltframework/shotcut) | GPL-3.0 | مونتاج بواجهة رسومية | خفيف على الأجهزة الضعيفة |
| [OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO) | Apache-2.0 | نقل التايم لاين بين البرامج | لو حبيت تسلّم الشغل لمونتير بعدين |

---

## أدوات مستبعدة بقصد

| الأداة | ليه مستبعدة |
|---|---|
| DaVinci Resolve (النسخة المجانية) | مجانية لكن **مش مفتوحة المصدر**، وبتطلب تسجيل بيانات |
| CapCut | شروط استخدام بتحبس المحتوى، وفيها ميزات مدفوعة |
| Canva | اشتراك، ومش مفتوحة المصدر |
| ElevenLabs / HeyGen / Runway | مجانية بحد صغير وبعدين اشتراك |
| أي أداة "مجانية" بتطلب كارت بنكي | بتتحول لمدفوع تلقائيًا |

القاعدة: لو الأداة مش مفتوحة المصدر، أو بتحوّل لمدفوع، مش بتدخل المستودع ده.
