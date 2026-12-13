#!/usr/bin/env python3
"""بناء فيديو كامل من ملف مشروع JSON باستخدام MoviePy (MIT).

الاستخدام:
    python Video_Automation/build_video.py workflows/templates/project.json
    python Video_Automation/build_video.py project.json --preview

المخطط بيوصف المشاهد بالترتيب: صورة، أو مقطع فيديو، أو لون سادة.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import sys


def _need_moviepy():
    try:
        import moviepy  # noqa: F401
    except ImportError:
        sys.exit("محتاج تثبيت MoviePy: pip install -r Video_Automation/requirements.txt")


def _set_duration(clip, duration):
    if hasattr(clip, "with_duration"):
        return clip.with_duration(duration)
    return clip.set_duration(duration)


def _subclip(clip, start, end):
    if hasattr(clip, "subclipped"):
        return clip.subclipped(start, end)
    return clip.subclip(start, end)


def _resize(clip, factor):
    if hasattr(clip, "resized"):
        return clip.resized(factor)
    return clip.resize(factor)


def _crop(clip, x1, y1, x2, y2):
    if hasattr(clip, "cropped"):
        return clip.cropped(x1=x1, y1=y1, x2=x2, y2=y2)
    return clip.crop(x1=x1, y1=y1, x2=x2, y2=y2)


def _with_audio(clip, audio):
    if hasattr(clip, "with_audio"):
        return clip.with_audio(audio)
    return clip.set_audio(audio)


def _volume(clip, factor):
    if hasattr(clip, "with_volume_scaled"):
        return clip.with_volume_scaled(factor)
    return clip.volumex(factor)


def fit_to_frame(clip, width: int, height: int):
    """تكبير/قص الفيديو عشان يغطي المقاس المطلوب من غير تشويه."""
    scale = max(width / clip.w, height / clip.h)
    if abs(scale - 1.0) > 0.001:
        clip = _resize(clip, scale)
    x_center, y_center = clip.w / 2, clip.h / 2
    return _crop(
        clip,
        x_center - width / 2,
        y_center - height / 2,
        x_center + width / 2,
        y_center + height / 2,
    )


def build_scene(scene: dict, base_dir: pathlib.Path, width: int, height: int, fps: int):
    from moviepy import ColorClip, ImageClip, VideoFileClip

    kind = scene.get("type", "image")
    duration = float(scene.get("duration", 3))

    if kind == "color":
        color = tuple(scene.get("color", [0, 0, 0]))
        return _set_duration(ColorClip(size=(width, height), color=color), duration)

    path_value = scene.get("path")
    if not path_value:
        sys.exit(f"المشهد ناقصه المسار (path): {scene}")
    path = (base_dir / path_value).resolve()
    if not path.exists():
        sys.exit(f"ملف المشهد مش موجود: {path}")

    if kind == "image":
        clip = _set_duration(ImageClip(str(path)), duration)
        clip = fit_to_frame(clip, width, height)
        if scene.get("zoom"):
            # زووم بطيء (Ken Burns) بنسبة ٣٪ على مدة المشهد
            zoom_to = 1.03

            def zoom(t):
                return 1 + (zoom_to - 1) * (t / max(duration, 0.001))

            clip = _resize(clip, zoom)
            clip = _crop(
                clip,
                (clip.w - width) / 2,
                (clip.h - height) / 2,
                (clip.w + width) / 2,
                (clip.h + height) / 2,
            )
        return clip

    if kind == "video":
        clip = VideoFileClip(str(path))
        start = float(scene.get("start", 0))
        end = start + duration
        if end > clip.duration:
            end = clip.duration
        clip = _subclip(clip, start, end)
        clip = fit_to_frame(clip, width, height)
        return clip

    sys.exit(f"نوع مشهد غير معروف: {kind}")


def main() -> None:
    parser = argparse.ArgumentParser(description="بناء فيديو من ملف مشروع JSON (MoviePy)")
    parser.add_argument("project", help="مسار ملف project.json")
    parser.add_argument("--preview", action="store_true", help="تصدير سريع بجودة منخفضة للمعاينة")
    parser.add_argument("--out", default=None, help="مسار المخرج (يتخطى output في الملف)")
    args = parser.parse_args()

    _need_moviepy()
    from moviepy import (
        AudioFileClip,
        CompositeAudioClip,
        concatenate_audioclips,
        concatenate_videoclips,
    )

    project_path = pathlib.Path(args.project)
    if not project_path.exists():
        sys.exit(f"ملف المشروع مش موجود: {project_path}")

    data = json.loads(project_path.read_text(encoding="utf-8"))
    base_dir = project_path.parent

    width, height = data.get("resolution", [1080, 1920])
    fps = int(data.get("fps", 30))
    scenes = data.get("scenes") or []
    if not scenes:
        sys.exit("ملف المشروع مفيهوش مشاهد (scenes).")

    print(f"ببناء {len(scenes)} مشهد بمقاس {width}x{height} ...")
    clips = [build_scene(scene, base_dir, width, height, fps) for scene in scenes]
    video = concatenate_videoclips(clips, method="compose")

    audio_tracks = []
    voice = data.get("audio")
    if voice:
        voice_path = (base_dir / voice).resolve()
        if voice_path.exists():
            audio_tracks.append(AudioFileClip(str(voice_path)))
        else:
            print(f"تحذير: التعليق الصوتي مش موجود: {voice_path}", file=sys.stderr)

    music = data.get("music")
    if music:
        music_path = (base_dir / music).resolve()
        if music_path.exists():
            music_clip = _volume(AudioFileClip(str(music_path)), float(data.get("music_volume", 0.12)))
            if music_clip.duration < video.duration:
                repeats = int(video.duration // music_clip.duration) + 1
                music_clip = concatenate_audioclips([music_clip] * repeats)
            audio_tracks.append(_subclip(music_clip, 0, min(music_clip.duration, video.duration)))
        else:
            print(f"تحذير: ملف الموسيقى مش موجود: {music_path}", file=sys.stderr)

    if audio_tracks:
        if voice and audio_tracks[0].duration > video.duration + 0.05:
            print(
                "تحذير: الصوت أطول من مجموع المشاهد "
                f"({audio_tracks[0].duration:.1f} ثانية مقابل {video.duration:.1f} ثانية). "
                "زوّد مدد المشاهد أو قصّر الصوت، وإلا آخر الفيديو هيبقى صوت بدون صورة.",
                file=sys.stderr,
            )
        video = _with_audio(video, CompositeAudioClip(audio_tracks))

    out_value = args.out or data.get("output") or "output/final.mp4"
    out_path = pathlib.Path(out_value)
    if not out_path.is_absolute():
        out_path = (base_dir / out_path).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)

    preset = "ultrafast" if args.preview else "medium"
    crf = 30 if args.preview else 20

    print(f"بالتصدير إلى {out_path} (preset={preset}, crf={crf}) ...")
    video.write_videofile(
        str(out_path),
        fps=fps,
        codec="libx264",
        audio_codec="aac",
        audio_bitrate="192k",
        preset=preset,
        ffmpeg_params=["-crf", str(crf), "-pix_fmt", "yuv420p"],
        threads=4,
    )
    print(f"خلص: {out_path}")
    if data.get("subtitles"):
        print(
            "الخطوة الجاية (لو عايز ترجمة محروقة):\n"
            f"  bash Video_Automation/burn_subs.sh \"{out_path}\" \"{(base_dir / data['subtitles']).resolve()}\" output/final_subs.mp4"
        )


if __name__ == "__main__":
    main()
