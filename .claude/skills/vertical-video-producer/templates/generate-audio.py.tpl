#!/usr/bin/env python3
"""
音频生成脚本 - 动态时长模式
- 统一使用 +10% rate，保证语速一致
- 不迭代调整，直接生成
- 记录实际时长供 Remotion 使用
"""
import asyncio
import json
import subprocess
from pathlib import Path

from edge_tts import Communicate

# ========== 配置 ==========
VOICE = "zh-CN-XiaoxiaoNeural"
RATE = "+10%"  # 统一语速

# 场景口播文案（从 timeline.md 复制）
SCENES = [
    {"id": "001", "text": "（把Scene001口播贴这里）"},
    {"id": "002", "text": "（把Scene002口播贴这里）"},
    {"id": "003", "text": "（...）"},
    {"id": "004", "text": "（...）"},
    {"id": "005", "text": "（...）"},
    {"id": "006", "text": "（...）"},
    {"id": "007", "text": "（...）"},
    {"id": "008", "text": "（...）"},
    {"id": "009", "text": "（...）"},
    {"id": "010", "text": "（...）"},
]

# 输出路径
OUT_DIR = Path("03-production/taska-audio")
META_OUT = Path("03-production/audio-durations.json")


def ffprobe_duration(path: Path) -> float:
    """获取音频实际时长"""
    r = subprocess.run(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        capture_output=True, text=True,
    )
    if r.returncode != 0:
        raise RuntimeError(r.stderr)
    return float(r.stdout.strip())


async def synth_to_wav(text: str, wav_path: Path):
    """生成 WAV 音频"""
    wav_path.parent.mkdir(parents=True, exist_ok=True)

    # 使用 edge-tts 生成
    communicate = Communicate(text=text, voice=VOICE, rate=RATE)
    mp3_path = wav_path.with_suffix(".mp3")
    await communicate.save(str(mp3_path))

    # 转码为 WAV: PCM16 / 48kHz / 2ch
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", str(mp3_path),
            "-ar", "48000", "-ac", "2",
            "-c:a", "pcm_s16le",
            str(wav_path),
        ],
        capture_output=True,
    )

    # 删除临时 mp3
    mp3_path.unlink(missing_ok=True)


async def generate_one(scene: dict) -> dict:
    """生成单个场景音频"""
    sid = scene["id"]
    text = scene["text"].strip()

    if not text:
        raise ValueError(f"Scene {sid}: empty text")

    wav_path = OUT_DIR / f"scene_{sid}.wav"
    await synth_to_wav(text, wav_path)

    actual_duration = ffprobe_duration(wav_path)

    print(f"✅ scene_{sid}: {actual_duration:.2f}s")

    return {
        "id": sid,
        "duration": round(actual_duration, 2),
    }


async def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    print(f"🎙️  Voice: {VOICE}")
    print(f"⚡ Rate: {RATE}")
    print(f"📁 Output: {OUT_DIR}\n")

    results = []
    for s in SCENES:
        results.append(await generate_one(s))

    total_duration = sum(r["duration"] for r in results)

    # 生成 audio-durations.json
    durations_dict = {f"scene_{r['id']}": r["duration"] for r in results}

    META_OUT.parent.mkdir(parents=True, exist_ok=True)
    META_OUT.write_text(
        json.dumps(durations_dict, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print(f"\n📊 Total: {total_duration:.2f}s")
    print(f"📝 Saved: {META_OUT}")


if __name__ == "__main__":
    asyncio.run(main())
