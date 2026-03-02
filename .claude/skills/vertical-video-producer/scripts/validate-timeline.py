#!/usr/bin/env python3
"""
Timeline 校验脚本 - 动态时长模式
只检查格式，WPM 仅作参考提示，不强制
"""
import re
import sys
import math
from pathlib import Path

FPS = 30
# WPM 仅作参考，不强制校验
WPM_REFERENCE_MIN = 80
WPM_REFERENCE_MAX = 120  # 放宽上限

# Version detection and duration targets
VERSION_PATTERN = r"\[VERSION\]\s*=\s*(COMPACT|STANDARD|EXTENDED)"
DURATION_TARGETS = {
    "COMPACT": (30, 45),
    "STANDARD": (60, 75),
    "EXTENDED": (70, 90),
}
DEFAULT_VERSION = "STANDARD"  # For backward compatibility

def extract_version(md: str) -> str:
    """Extract VERSION from timeline.md, default to STANDARD"""
    m = re.search(VERSION_PATTERN, md)
    return m.group(1) if m else DEFAULT_VERSION

def approx_word_count(text: str) -> int:
    # 去掉多余空白
    t = re.sub(r"\s+", " ", text.strip())
    # 去掉标签本体，例如 [SERIES_OPEN] [/SERIES_OPEN]
    t = re.sub(r"\[\/?[A-Z_]+\]", "", t)
    t = re.sub(r"\{[^}]+\}", "", t)  # 去掉 {工具名} 这种占位符


    # 英文单词
    en_words = re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?", t)

    # 中文字符
    zh_chars = re.findall(r"[\u4e00-\u9fff]", t)
    zh_words = math.ceil(len(zh_chars) / 2)  # 2字≈1词（向上取整）

    # 命令/路径/数字段：把连续块当作1词
    cmd_like = re.findall(r"([`].+?[`])|(\S+\/\S+)|(\d+(?:\.\d+)?)|(--\w+)", t)
    cmd_blocks = sum(1 for _ in cmd_like)

    # 总词数：中文词 + 英文词 + 命令块（避免重复过多计数，命令块最多加到10）
    return zh_words + len(en_words) + min(cmd_blocks, 10)

def parse_timeline(md: str):
    # 期望格式：**Time:** 6.5 seconds (195 frames @ 30fps)
    scene_blocks = re.split(r"\n###\s*Scene0?(\d{2,3})\b", md)
    # split后结构：[前缀, sceneNo1, block1, sceneNo2, block2, ...]
    scenes = []
    for i in range(1, len(scene_blocks), 2):
        scene_no = scene_blocks[i]
        block = scene_blocks[i + 1]

        # Time
        m_time = re.search(r"\*\*Time:\*\*\s*([0-9.]+)\s*seconds?\s*\((\d+)\s*frames", block)
        if not m_time:
            raise ValueError(f"Scene{scene_no}: missing Time line. Expected '**Time:** X seconds (Y frames...)'")

        seconds = float(m_time.group(1))
        frames = int(m_time.group(2))

        # Narration - stop at any On-screen Text section (regardless of formatting variations)
        m_nar = re.search(
            r"\*\*Narration:\*\*\s*\n(.+?)(?:\n\*\*On-screen Text|\n\*\*Visual Design:\*\*|\n\*\*Visual\b|\n\*\*Animation\b|\Z)",
            block,
            re.S
        )

        if not m_nar:
            raise ValueError(f"Scene{scene_no}: missing Narration block under '**Narration:**'")

        narration = m_nar.group(1).strip()
        narration = re.sub(r"\n+", " ", narration).strip()

        scenes.append((scene_no.zfill(3), seconds, frames, narration))
    return scenes

def main():
    if len(sys.argv) < 2:
        print("Usage: python validate-timeline.py path/to/timeline.md")
        sys.exit(2)

    p = Path(sys.argv[1])
    if not p.exists():
        print(f"❌ Not found: {p}")
        sys.exit(2)

    md = p.read_text(encoding="utf-8")

    # Extract version for duration target
    version = extract_version(md)
    duration_min, duration_max = DURATION_TARGETS[version]

    scenes = parse_timeline(md)

    ok = True
    total_seconds = 0.0
    print(f"📄 Timeline: {p}")
    print(f"{'Scene':<8}{'Sec':>8}{'Frames':>10}{'Words':>10}{'WPM':>10}")
    print("-" * 46)

    for no, sec, fr, nar in scenes:
        words = approx_word_count(nar)
        wpm = words / (sec / 60.0)
        total_seconds += sec

        # 只检查格式，不检查 WPM
        print(f"{no:<8}{sec:>8.2f}{fr:>10d}{words:>10d}{wpm:>10.1f}")

    print("-" * 46)
    print(f"Version: {version}")
    print(f"Total seconds: {total_seconds:.2f} (参考范围 {duration_min}-{duration_max})")

    # WPM 仅作参考提示
    print(f"\n📊 WPM 参考: 80-120 为自然语速范围")
    print(f"💡 动态时长模式：视频时长将由音频实际时长决定")

    sys.exit(0)  # 总是返回成功

if __name__ == "__main__":
    main()
