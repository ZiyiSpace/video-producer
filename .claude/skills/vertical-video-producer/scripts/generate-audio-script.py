#!/usr/bin/env python3
"""
⚠️  已弃用 - DEPRECATED

此脚本已被 generate-audio-from-selected.py 替代

新流程：
1. Phase 2: 生成三个版本剧本（version-a.md, version-b.md, version-c.md）
2. 用户选择版本（SELECT=A/B/C）
3. Phase 2e: 使用 generate-audio-from-selected.py 从选定剧本生成音频配置

此脚本保留作为备用，但不再在标准工作流中使用。

---
原始功能说明：
自动从 timeline.md 生成 generate-audio.py 脚本
"""

import re
import sys
import argparse
from pathlib import Path
from typing import List, Dict

# 读取模板文件
TEMPLATE_PATH = Path(__file__).parent.parent / "templates" / "generate-audio.py.tpl"


def extract_narration_text(narration: str) -> str:
    """从 Narration 中提取纯文本，去掉标签"""
    # 去掉所有标签 [TAG]...[/TAG]
    text = re.sub(r'\[/?\w+\]', '', narration)
    # 去掉多余空白
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def parse_timeline_scene(content: str) -> Dict[str, str]:
    """解析单个 Scene 块"""
    result = {}

    # 提取 Time
    time_match = re.search(r'\*\*Time:\*\*\s*([\d.]+)\s*seconds', content)
    if time_match:
        result['time'] = float(time_match.group(1))

    # 提取 Narration
    narration_match = re.search(r'\*\*Narration:\*\*\s*(.+?)(?=\n\*\*|\n###|$)', content, re.DOTALL)
    if narration_match:
        result['narration'] = narration_match.group(1).strip()
        result['text'] = extract_narration_text(result['narration'])

    return result


def parse_timeline(timeline_path: Path) -> List[Dict]:
    """解析 timeline.md"""
    content = timeline_path.read_text(encoding='utf-8')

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


def parse_scene_block(content: str) -> Dict:
    """解析场景块内容"""
    result = {}

    # 提取 Time
    time_match = re.search(r'\*\*Time:\*\*\s*([\d.]+)\s*seconds', content)
    if time_match:
        result['expected'] = float(time_match.group(1))

    # 提取 Narration
    narration_match = re.search(r'\*\*Narration:\*\*\s*(.+?)(?=\n\*\*|\n###|$)', content, re.DOTALL)
    if narration_match:
        narration = narration_match.group(1).strip()
        result['narration'] = narration
        result['text'] = extract_narration_text(narration)

    if 'expected' not in result:
        result['expected'] = 6.0  # 默认 6 秒
    if 'text' not in result:
        result['text'] = ""

    return result


def generate_audio_script(scenes: List[Dict], output_path: Path):
    """生成 generate-audio.py"""
    # 读取模板
    template = TEMPLATE_PATH.read_text(encoding='utf-8')

    # 生成 SCENES 列表
    scenes_list = []
    for scene in scenes:
        scene_dict = {
            'id': scene['id'],
            'expected': scene.get('expected', 6.0),
            'text': scene.get('text', ''),
        }
        scenes_list.append(scene_dict)

    # 构建 SCENES Python 代码
    scenes_code = "SCENES = [\n"
    for s in scenes_list:
        scenes_code += f'    {{"id": "{s["id"]}", "expected": {s["expected"]}, "text": "{s["text"]}"}},\n'
    scenes_code += "]\n"

    # 替换模板中的 SCENES 部分
    # 找到 SCENES = [ 开始，到对应的 ] 结束
    pattern = r'(SCENES = \[).*?(\])'
    replacement = r'\1\n' + ',\n'.join(f'    {{"id": "{s["id"]}", "expected": {s["expected"]}, "text": "{s["text"]}"}}'
                                       for s in scenes_list) + '\n]'
    new_content = re.sub(pattern, replacement, template, flags=re.DOTALL)

    output_path.write_text(new_content, encoding='utf-8')

    return len(scenes_list)


def main():
    parser = argparse.ArgumentParser(description='Generate generate-audio.py from timeline.md')
    parser.add_argument('timeline', type=str, help='Path to timeline.md')
    parser.add_argument('-o', '--output', type=str, help='Output path (default: {Skill}/03-production/generate-audio.py)')

    args = parser.parse_args()

    timeline_path = Path(args.timeline)
    if not timeline_path.exists():
        print(f"❌ Error: {timeline_path} not found")
        sys.exit(1)

    # 解析 timeline
    scenes = parse_timeline(timeline_path)
    print(f"📋 Found {len(scenes)} scenes in timeline.md")

    # 确定输出路径
    if args.output:
        output_path = Path(args.output)
    else:
        skill_dir = timeline_path.parent.parent
        output_path = skill_dir / "03-production" / "generate-audio.py"

    # 生成脚本
    count = generate_audio_script(scenes, output_path)

    print(f"✅ Generated: {output_path}")
    print(f"📊 {count} scenes configured")

    print("\nNext steps:")
    print(f"  1. cd {output_path.parent}")
    print("  2. python3 generate-audio.py  # Generate audio files")


if __name__ == '__main__':
    main()
