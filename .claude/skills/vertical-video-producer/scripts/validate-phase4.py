#!/usr/bin/env python3
"""
Phase 4 完成验证脚本
检查 Remotion 项目结构和输出视频文件是否存在
"""

import sys
import os
import json
from pathlib import Path

# 必需的 Remotion 项目文件
REQUIRED_REMOTION_FILES = [
    "package.json",
    "src/Root.tsx",
    "src/design.ts",
    "src/components/SceneBase.tsx",
]

# 必需的输出
REQUIRED_OUTPUTS = [
    "output",  # 目录
]


def check_remonition_project(project_dir: Path) -> tuple[bool, list[str]]:
    """检查 Remotion 项目结构"""
    errors = []

    for file in REQUIRED_REMOTION_FILES:
        file_path = project_dir / file
        if not file_path.exists():
            errors.append(f"Missing required file: {file}")

    # 检查是否至少有一个场景组件
    scenes_dir = project_dir / "src" / "scenes"
    if scenes_dir.exists():
        scene_files = list(scenes_dir.glob("Scene*.tsx"))
        if len(scene_files) == 0:
            errors.append("No Scene components found in src/scenes/")
    else:
        errors.append("src/scenes/ directory not found")

    # 检查是否有 Full 组件
    full_files = list((project_dir / "src").glob("*Full.tsx"))
    if len(full_files) == 0:
        errors.append("No *Full.tsx component found")

    return len(errors) == 0, errors


def check_audio_files(project_dir: Path) -> tuple[bool, list[str]]:
    """检查音频文件是否存在"""
    errors = []
    audio_dir = project_dir / "public" / "audio"

    if not audio_dir.exists():
        errors.append("public/audio/ directory not found")
        return False, errors

    audio_files = list(audio_dir.glob("scene_*.wav"))
    if len(audio_files) == 0:
        errors.append("No audio files found in public/audio/")

    return len(errors) == 0, errors


def check_output_video(skill_dir: Path) -> tuple[bool, list[str]]:
    """检查输出视频文件是否存在"""
    errors = []

    output_dir = skill_dir / "04-composition" / "output"
    if not output_dir.exists():
        errors.append("04-composition/output/ directory not found")
        return False, errors

    video_files = list(output_dir.glob("*-final.mp4"))
    if len(video_files) == 0:
        errors.append("No final video file (*-final.mp4) found in output/")
    else:
        print(f"✅ Found output video: {video_files[0].name}")

    return len(errors) == 0, errors


def main():
    if len(sys.argv) < 2:
        print("Usage: python validate-phase4.py <SkillName>")
        print("Example: python validate-phase4.py n8n-workflows")
        sys.exit(2)

    skill_name = sys.argv[1]
    current_dir = Path.cwd()

    # 检查 Remotion 项目目录
    remotion_dir = current_dir / f"{skill_name}/04-composition/remotion"
    if not remotion_dir.exists():
        print(f"❌ Remotion project not found: {remotion_dir}")
        print(f"   Expected structure: {{SkillName}}/04-composition/remotion/")
        sys.exit(1)

    print(f"📋 Validating Phase 4 for: {skill_name}")
    print(f"📁 Project directory: {remotion_dir}")
    print()

    ok = True
    all_errors = []

    # 1. 检查 Remotion 项目结构
    print("1️⃣ Checking Remotion project structure...")
    project_ok, project_errors = check_remonition_project(remotion_dir)
    if project_ok:
        print("   ✅ Remotion project structure OK")
    else:
        ok = False
        print("   ❌ Remotion project structure issues:")
        for err in project_errors:
            print(f"      - {err}")
    print()

    # 2. 检查音频文件
    print("2️⃣ Checking audio files...")
    audio_ok, audio_errors = check_audio_files(remotion_dir)
    if audio_ok:
        audio_dir = remotion_dir / "public" / "audio"
        audio_count = len(list(audio_dir.glob("scene_*.wav")))
        print(f"   ✅ Audio files OK ({audio_count} files)")
    else:
        print("   ⚠️  Audio files issues (non-blocking):")
        for err in audio_errors:
            print(f"      - {err}")
    print()

    # 3. 检查输出视频
    print("3️⃣ Checking output video...")
    output_ok, output_errors = check_output_video(current_dir / skill_name)
    if output_ok:
        print("   ✅ Output video exists")
    else:
        ok = False
        print("   ❌ Output video issues:")
        for err in output_errors:
            print(f"      - {err}")
        print()
        print("   💡 To render the video:")
        print(f"      cd {remotion_dir}")
        print("      npm install")
        print("      npm start  # Preview first")
        print(f"      npx remotion render <SkillName>Full ../output/{skill_name}-final.mp4 --codec=h264 --pixel-format=yuv420p --audio-codec=aac --audio-bitrate=192k")

    print()
    print("=" * 60)
    if ok:
        print("✅ Phase 4 validation PASSED")
        print(f"🎉 Ready to use: {skill_name}/04-composition/output/{skill_name}-final.mp4")
        sys.exit(0)
    else:
        print("❌ Phase 4 validation FAILED")
        print("   Please fix the issues above and re-run.")
        sys.exit(1)


if __name__ == '__main__':
    main()
