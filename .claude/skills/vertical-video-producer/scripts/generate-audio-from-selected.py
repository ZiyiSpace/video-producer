#!/usr/bin/env python3
"""
选择版本后，从选定剧本生成音频配置文件

在 Phase 2e（锁定选定剧本）时调用此脚本，
从 version-a.md / version-b.md / version-c.md 生成对应的音频配置
"""

import re
import sys
import argparse
from pathlib import Path
from typing import List, Dict

# 读取音频生成脚本模板
TEMPLATE_PATH = Path(__file__).parent.parent / "templates" / "generate-audio.py.tpl"


def extract_narration_text(narration: str) -> str:
    """从 Narration 中提取纯文本，去掉标签"""
    # 去掉所有标签 [TAG]...[/TAG]
    text = re.sub(r'\[/?\w+\]', '', narration)
    # 去掉多余空白
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def parse_scene_block(content: str) -> Dict:
    """解析场景块内容"""
    result = {}

    # 提取 Time
    time_match = re.search(r'\*\*Time:\*\*\s*([\d.]+)\s*seconds', content)
    if time_match:
        result['expected'] = float(time_match.group(1))
    else:
        result['expected'] = 6.0  # 默认 6 秒

    # 提取 Narration
    narration_match = re.search(r'\*\*Narration:\*\*\s*(.+?)(?=\n\*\*|\n###|$)', content, re.DOTALL)
    if narration_match:
        narration = narration_match.group(1).strip()
        result['narration'] = narration
        result['text'] = extract_narration_text(narration)
    else:
        result['narration'] = ""
        result['text'] = ""

    return result


def parse_version_script(script_path: Path) -> List[Dict]:
    """解析选定版本的剧本文件"""
    content = script_path.read_text(encoding='utf-8')

    # 分割场景块
    scene_blocks = re.split(r'\n###\s*Scene(\d{2,3}):', content)

    scenes = []
    for i in range(1, len(scene_blocks), 2):
        scene_no = scene_blocks[i].zfill(3)
        block_content = scene_blocks[i + 1] if i + 1 < len(scene_blocks) else ""

        scene_data = parse_scene_block(block_content)
        scene_data['id'] = scene_no
        scenes.append(scene_data)

    return scenes


def generate_audio_script(scenes: List[Dict], output_path: Path):
    """从剧本生成音频配置脚本"""

    # 读取模板
    template = TEMPLATE_PATH.read_text(encoding='utf-8')

    # 生成 SCENES 列表代码
    scenes_lines = []
    for scene in scenes:
        # 保持 3 位格式：001, 002, ..., 010, 011, ...
        scene_id = scene['id']  # 已经是 zfill(3) 格式
        # 转义文本中的特殊字符
        text = scene["text"].replace('"', '\\"')
        scenes_lines.append(
            f'    {{"id": "{scene_id}", "expected": {scene["expected"]}, "text": "{text}"}},'
        )

    scenes_code = "SCENES = [\n" + "\n".join(scenes_lines) + "\n]\n"

    # 替换模板中的 SCENES 部分
    pattern = r'(SCENES = \[).*?(\])'
    new_content = re.sub(pattern, scenes_code, template, flags=re.DOTALL)

    output_path.write_text(new_content, encoding='utf-8')

    return len(scenes)


def main():
    parser = argparse.ArgumentParser(description='Generate audio script from selected version')
    parser.add_argument('version_script', type=str, help='Path to selected version script (version-a.md, etc.)')
    parser.add_argument('-o', '--output', type=str, help='Output path (default: {Skill}/03-production/generate-audio.py)')

    args = parser.parse_args()

    script_path = Path(args.version_script)
    if not script_path.exists():
        print(f"❌ Error: {script_path} not found")
        sys.exit(1)

    # 解析剧本
    scenes = parse_version_script(script_path)
    print(f"📋 Found {len(scenes)} scenes in {script_path.name}")

    # 确定输出路径
    if args.output:
        output_path = Path(args.output)
    else:
        # 从 script_path 推断：{Skill}/02-timeline-script/versions/version-a.md
        # 输出到：{Skill}/03-production/generate-audio.py
        versions_dir = script_path.parent
        timeline_script_dir = versions_dir.parent
        skill_dir = timeline_script_dir.parent
        output_path = skill_dir / "03-production" / "generate-audio.py"

    # 确保输出目录存在
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # 生成音频脚本
    count = generate_audio_script(scenes, output_path)

    print(f"✅ Generated: {output_path}")
    print(f"📊 {count} scenes configured")

    print("\n📝 接下来运行音频生成：")
    print(f"  cd {output_path.parent}")
    print("  python3 generate-audio.py")


if __name__ == '__main__':
    main()
