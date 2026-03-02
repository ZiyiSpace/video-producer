#!/usr/bin/env python3
"""
生成剧本版本对比表
读取 versions/ 目录下的三个版本，生成 comparison.md
"""

import re
import sys
import argparse
from pathlib import Path
from typing import Dict, List


def parse_version(version_path: Path) -> Dict:
    """解析单个版本文件"""
    content = version_path.read_text(encoding='utf-8')

    result = {
        'path': version_path,
        'content': content,
        'style': '',
        'total_time': 0,
        'scene_count': 0,
        'scenes': []
    }

    # 提取风格标记
    style_match = re.search(r'\[STYLE\]=(\w+)', content)
    if style_match:
        result['style'] = style_match.group(1)

    # 提取场景信息
    scene_blocks = re.split(r'\n###\s*Scene(\d{2,3}):', content)
    scene_count = 0
    total_time = 0

    for i in range(1, len(scene_blocks), 2):
        scene_no = scene_blocks[i].zfill(3)
        block_content = scene_blocks[i + 1] if i + 1 < len(scene_blocks) else ""

        # 提取时间
        time_match = re.search(r'\*\*Time:\*\*\s*([\d.]+)\s*seconds', block_content)
        if time_match:
            time_val = float(time_match.group(1))
            total_time += time_val

        # 提取口播摘要（第一行）
        narration_match = re.search(r'\*\*Narration:\*\*\s*(.+?)(?=\n\*\*|\n###|$)', block_content, re.DOTALL)
        narration_summary = ""
        if narration_match:
            narration_text = narration_match.group(1).strip()
            # 取前 40 个字符作为摘要
            narration_summary = narration_text[:40] + "..." if len(narration_text) > 40 else narration_text

        result['scenes'].append({
            'id': scene_no,
            'time': time_val if time_match else 0,
            'narration_summary': narration_summary
        })
        scene_count += 1

    result['scene_count'] = scene_count
    result['total_time'] = total_time

    return result


def generate_comparison(versions_dir: Path) -> str:
    """生成对比表内容"""

    # 读取三个版本
    version_files = {
        'A': versions_dir / "version-a.md",
        'B': versions_dir / "version-b.md",
        'C': versions_dir / "version-c.md"
    }

    versions = {}
    for key, path in version_files.items():
        if path.exists():
            versions[key] = parse_version(path)
        else:
            print(f"⚠️  Version file not found: {path}")

    if not versions:
        return ""

    # 风格描述
    style_desc = {
        'A': '功能派',
        'B': '场景派',
        'C': '效率派'
    }

    style_detail = {
        'A': '详细展示技术细节',
        'B': '聚焦使用场景',
        'C': '强调效率提升'
    }

    # 生成对比表
    comparison = "# 剧本版本对比\n\n"

    # 版本概览
    comparison += "## 版本概览\n\n"
    comparison += "| 版本 | 风格 | 总时长 | 场景数 | 核心特点 |\n"
    comparison += "|------|------|--------|--------|----------|\n"

    for key in ['A', 'B', 'C']:
        if key in versions:
            v = versions[key]
            comparison += f"| {key} | {style_desc[key]} | {v['total_time']:.1f}s | {v['scene_count']} | {style_detail[key]} |\n"

    comparison += "\n---\n\n"

    # 场景对比
    comparison += "## 场景对比\n\n"

    # 获取所有场景（以第一个版本为准）
    all_scenes = versions[list(versions.keys())[0]]['scenes']

    for scene in all_scenes:
        comparison += f"### {scene['id']}\n\n"
        comparison += "| | Version A | Version B | Version C |\n"
        comparison += "|---|-----------|-----------|-----------|\n"

        # 获取各版本该场景的时间
        for key in ['A', 'B', 'C']:
            if key in versions:
                # 查找对应场景
                scene_data = next((s for s in versions[key]['scenes'] if s['id'] == scene['id']), None)
                if scene_data:
                    time_str = f"{scene_data['time']:.1f}s"
                    narr_summary = scene_data['narration_summary']
                else:
                    time_str = "N/A"
                    narr_summary = "N/A"
            else:
                time_str = "N/A"
                narr_summary = "N/A"

            if key == 'A':
                comparison += f"| **时长** | {time_str} |"
            elif key == 'B':
                comparison += f" {time_str} |"
            else:  # C
                comparison += f" {time_str} |\n"

        # 口播摘要
        for key in ['A', 'B', 'C']:
            if key in versions:
                scene_data = next((s for s in versions[key]['scenes'] if s['id'] == scene['id']), None)
                narr_summary = scene_data['narration_summary'] if scene_data else "N/A"
            else:
                narr_summary = "N/A"

            if key == 'A':
                comparison += f"| **口播** | {narr_summary} |"
            elif key == 'B':
                comparison += f" {narr_summary} |"
            else:
                comparison += f" {narr_summary} |\n"

        comparison += "\n"

    comparison += "---\n\n"

    # 推荐建议
    comparison += "## 推荐建议\n\n"
    comparison += "**如果你：**\n"
    comparison += "- 目标用户是开发者 → 选择 **Version A**\n"
    comparison += "- 目标用户是业务人员 → 选择 **Version B**\n"
    comparison += "- 目标用户是新手/追求效率 → 选择 **Version C**\n\n"

    comparison += "---\n\n"

    # 选择方式
    comparison += "## 选择方式\n\n"
    comparison += "回复以下任一命令：\n"
    comparison += "- `SELECT=A` - 选择版本 A\n"
    comparison += "- `SELECT=B` - 选择版本 B\n"
    comparison += "- `SELECT=C` - 选择版本 C\n"
    comparison += "- `SHOW=version-a` - 查看版本 A 完整剧本\n"
    comparison += "- `SHOW=version-b` - 查看版本 B 完整剧本\n"
    comparison += "- `SHOW=version-c` - 查看版本 C 完整剧本\n"

    return comparison


def main():
    parser = argparse.ArgumentParser(description='Generate version comparison table')
    parser.add_argument('versions_dir', type=str, help='Path to versions directory')
    parser.add_argument('-o', '--output', type=str, help='Output file path (default: {versions-dir}/comparison.md)')

    args = parser.parse_args()

    versions_dir = Path(args.versions_dir)
    if not versions_dir.exists():
        print(f"❌ Error: {versions_dir} not found")
        sys.exit(1)

    # 生成对比表
    comparison_content = generate_comparison(versions_dir)

    if not comparison_content:
        print("❌ Error: No version files found")
        sys.exit(1)

    # 确定输出路径
    if args.output:
        output_path = Path(args.output)
    else:
        output_path = versions_dir / "comparison.md"

    # 写入文件
    output_path.write_text(comparison_content, encoding='utf-8')

    print(f"✅ Comparison table generated: {output_path}")

    # 输出对比摘要
    print("\n" + "="*50)
    print(comparison_content.split("## 推荐建议")[0].split("## 场景对比")[0])
    print("="*50)


if __name__ == '__main__':
    main()