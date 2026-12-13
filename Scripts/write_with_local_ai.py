#!/usr/bin/env python3
"""توليد أفكار ومخططات وسكريبتات فيديو بنموذج لغوي محلي عبر Ollama.

كل حاجة محلية ومجانية: مفيش API keys ومفيش استهلاك إنترنت بعد تنزيل النموذج.

أمثلة:
    python Scripts/write_with_local_ai.py --stage outline --topic "موضوع الفيديو"
    python Scripts/write_with_local_ai.py --stage script --topic "الموضوع" --in projects/x/outline.md --out projects/x/script.md
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import sys
import urllib.error
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
PROMPTS = HERE / "prompts"

STAGES = {
    "research": "research_ar.md",
    "outline": "outline_ar.md",
    "script": "script_ar.md",
    "hooks": "hooks_ar.md",
}

DEFAULT_MODEL = os.environ.get("OLLAMA_MODEL", "llama3.1:8b")
DEFAULT_HOST = os.environ.get("OLLAMA_HOST", "http://127.0.0.1:11434")


def build_prompt(stage: str, topic: str, source_text: str) -> str:
    template_path = PROMPTS / STAGES[stage]
    if not template_path.exists():
        sys.exit(f"ملف البرومبت مش موجود: {template_path}")
    template = template_path.read_text(encoding="utf-8")
    prompt = template.replace("{{TOPIC}}", topic)
    prompt = prompt.replace("{{INPUT}}", source_text.strip() or "(مفيش مدخل، اعتمد على الموضوع)")
    return prompt


def call_ollama(host: str, model: str, prompt: str, temperature: float) -> str:
    url = host.rstrip("/") + "/api/generate"
    payload = json.dumps(
        {"model": model, "prompt": prompt, "stream": False, "options": {"temperature": temperature}}
    ).encode("utf-8")
    request = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=600) as response:
            data = json.loads(response.read().decode("utf-8"))
    except urllib.error.URLError as error:
        sys.exit(
            "مش قادر أوصل لـ Ollama على "
            f"{host}.\n"
            "١) اتأكد إن Ollama مفتوح (شغّل: ollama serve).\n"
            "٢) اتأكد إن النموذج متحمّل: ollama pull " + model + "\n"
            f"تفاصيل الخطأ: {error}"
        )
    text = (data.get("response") or "").strip()
    if not text:
        sys.exit("النموذج رجّع رد فاضي. جرّب نموذج تاني بـ --model.")
    return text


def main() -> None:
    parser = argparse.ArgumentParser(description="كتابة محتوى بنموذج محلي مجاني (Ollama)")
    parser.add_argument("--stage", required=True, choices=sorted(STAGES), help="مرحلة الشغل")
    parser.add_argument("--topic", required=True, help="موضوع الفيديو")
    parser.add_argument("--in", dest="source", help="ملف مدخل (مخطط أو سكريبت) للمراحل اللي بعدها")
    parser.add_argument("--out", help="ملف المخرج (لو مش موجود بيطبع على الشاشة)")
    parser.add_argument("--model", default=DEFAULT_MODEL, help=f"اسم النموذج (افتراضي: {DEFAULT_MODEL})")
    parser.add_argument("--host", default=DEFAULT_HOST, help=f"عنوان Ollama (افتراضي: {DEFAULT_HOST})")
    parser.add_argument("--temperature", type=float, default=0.7, help="درجة الإبداع 0.0 - 1.0")
    args = parser.parse_args()

    source_text = ""
    if args.source:
        source_path = pathlib.Path(args.source)
        if not source_path.exists():
            sys.exit(f"ملف المدخل مش موجود: {source_path}")
        source_text = source_path.read_text(encoding="utf-8")

    prompt = build_prompt(args.stage, args.topic, source_text)
    result = call_ollama(args.host, args.model, prompt, args.temperature)

    if args.out:
        out_path = pathlib.Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(result + "\n", encoding="utf-8")
        print(f"اتحفظ: {out_path}")
    else:
        print(result)


if __name__ == "__main__":
    main()
