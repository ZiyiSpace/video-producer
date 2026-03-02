#!/usr/bin/env python3
"""
生成多风格剧本框架
这个脚本为 AI 创作提供框架和风格指导
"""

import re
import sys
import argparse
from pathlib import Path
from typing import Dict, List

# 风格模板路径
STYLE_TEMPLATES_DIR = Path(__file__).parent.parent / "references" / "script-templates"


def parse_timeline(timeline_path: Path) -> List[Dict]:
    """解析 timeline.md，提取场景信息"""
    content = timeline_path.read_text(encoding='utf-8')

    # 分割场景块
    scene_blocks = re.split(r'\n###\s*Scene(\d{2,3}):', content)

    scenes = []
    for i in range(1, len(scene_blocks), 2):
        scene_no = scene_blocks[i].zfill(3)
        scene_title = scene_blocks[i].strip() if i < len(scene_blocks) else f"Scene{scene_no}"
        block_content = scene_blocks[i + 1] if i + 1 < len(scene_blocks) else ""

        scene_data = parse_scene_block(block_content)
        scene_data['id'] = scene_no
        scene_data['title'] = scene_title
        scenes.append(scene_data)

    return scenes


def parse_scene_block(content: str) -> Dict:
    """解析场景块内容"""
    result = {}

    # 提取 Time
    time_match = re.search(r'\*\*Time:\*\*\s*([\d.]+)\s*seconds', content)
    if time_match:
        result['time'] = float(time_match.group(1))
    else:
        result['time'] = 6.0

    # 提取 Narration
    narration_match = re.search(r'\*\*Narration:\*\*\s*(.+?)(?=\n\*\*|\n###|$)', content, re.DOTALL)
    if narration_match:
        result['narration_raw'] = narration_match.group(1).strip()

    # 提取 On-screen Text
    ost_match = re.search(r'\*\*On-screen Text:\*\*\s*(.+?)(?=\n\*\*|\n###|$)', content, re.DOTALL)
    if ost_match:
        result['ost_raw'] = ost_match.group(1).strip()

    # 提取 Visual Design
    visual_match = re.search(r'\*\*Visual Design:\*\*\s*(.+?)(?=\n###|\n---|$)', content, re.DOTALL)
    if visual_match:
        result['visual_raw'] = visual_match.group(1).strip()

    # 提取 Animation Timing
    anim_match = re.search(r'\*\*Animation Timing:\*\*\s*(.+?)(?=\n###|\n---|$)', content, re.DOTALL)
    if anim_match:
        result['anim_raw'] = anim_match.group(1).strip()

    return result


def read_style_template(style: str) -> str:
    """读取风格模板"""
    template_map = {
        'a': 'style-a-functional.md',
        'b': 'style-b-scenario.md',
        'c': 'style-c-efficiency.md',
    }

    template_file = STYLE_TEMPLATES_DIR / template_map.get(style, 'style-a-functional.md')

    if not template_file.exists():
        print(f"⚠️  Template not found: {template_file}")
        return ""

    return template_file.read_text(encoding='utf-8')


def generate_version_framework(scenes: List[Dict], style: str, skill_info: Dict) -> str:
    """生成风格化剧本框架（AI 将填充内容）"""

    style_template = read_style_template(style)
    version_type = skill_info.get('version', 'STANDARD')

    # 风格名称和描述
    style_names = {
        'a': ('功能派', '详细展示核心功能、技术细节'),
        'b': ('场景派', '具体使用场景、实际案例'),
        'c': ('效率派', '快速上手、立竿见影的效果')
    }

    style_name, style_desc = style_names.get(style, ('未知', ''))

    script_content = f"""# {skill_info['name']} 视频分镜脚本 - {style_name.upper()}

[VERSION]={version_type}
[STYLE]={style.upper()}

## 风格说明
**风格定位**: {style_desc}

---

## 风格创作指南

**本剧本采用 {style_name} 风格，请遵循以下创作原则：**

{style_template}

---

## 详细分镜

"""

    # 为每个场景生成框架
    for scene in scenes:
        scene_function = determine_scene_function(scene['id'], len(scenes))
        script_content += generate_scene_framework(scene, style, scene_function)
        script_content += "\n---\n\n"

    return script_content


def determine_scene_function(scene_id: str, total_scenes: int) -> str:
    """根据场景编号确定功能类型"""
    scene_num = int(scene_id)

    if scene_num == total_scenes:
        return "CTA"

    function_map = {
        1: "钩子",
        2: "痛点",
        3: "方案",
        4: "演示",
        5: "效果",
        6: "功能详解",
        7: "场景举例",
        8: "对比优势",
        9: "配置说明",
        10: "CTA",
        11: "补充场景",
        12: "CTA"
    }

    return function_map.get(scene_num, "通用场景")


def generate_scene_framework(scene: Dict, style: str, scene_function: str) -> str:
    """生成场景框架，包含原始参考和风格指导"""

    # 风格指导
    style_guide = get_style_guide_for_function(style, scene_function)

    content = f"""### Scene{scene['id']}: {scene.get('title', '')}
**Time:** {scene['time']} seconds
**[FUNCTION]={scene_function}**

## 原始参考（来自基础 timeline）
> 这是原始剧本的内容，请根据 {style.upper()} 风格重新创作

**Narration（原始）:**
{scene.get('narration_raw', '')}

**On-screen Text（原始）:**
{scene.get('ost_raw', '')}

**Visual Design（原始）:**
{scene.get('visual_raw', '')}

---

## {style.upper()} 风格创作指导
{style_guide}

---

## 请按 {style.upper()} 风格重新创作以下内容

**Narration（{style.upper()}风格）:**
[请根据风格指导，用{style.upper()}风格重新创作口播文案]

**On-screen Text（{style.upper()}风格）:**
[请根据风格指导，用{style.upper()}风格重新创作字幕内容]

**Visual Design（{style.upper()}风格）:**
[请根据风格指导，用{style.upper()}风格重新创作视觉设计]

**Animation Timing:**
{scene.get('anim_raw', '0-30f: 元素入场; 30-180f: 保持')}
"""
    return content


def get_style_guide_for_function(style: str, scene_function: str) -> str:
    """获取特定场景功能的风格指导"""

    guides = {
        'a': {  # 功能派
            '钩子': '以技术介绍开场，强调工具的核心技术能力。使用技术术语：架构、原理、实现方式。',
            '痛点': '侧重技术痛点：配置复杂、依赖多、集成困难。描述技术限制。',
            '方案': '强调技术优势：架构设计、实现原理。描述如何解决技术痛点。',
            '演示': '展示命令格式、参数说明、输出结果的技术含义。',
            '效果': '数字化展示效率提升，前后对比，技术指标。',
            '功能详解': '功能列表，每个功能的实现方式、技术规格、支持格式。',
            '场景举例': '每个功能对应的具体技术使用场景。',
            '对比优势': '对比传统方式/竞品的技术优势。',
            '配置说明': '配置参数详解、技术配置选项。',
            'CTA': '固定格式，按模板执行。'
        },
        'b': {  # 场景派
            '钩子': '以具体场景开场，让用户产生代入感。使用场景描述：想象一下、当你、在...场景。',
            '痛点': '用具体场景描述痛点，让用户产生共鸣。描述用户遇到的具体困境。',
            '方案': '描述在场景中如何使用工具解决问题，强调场景化的解决方案。',
            '演示': '在具体场景中的使用方式，实际操作场景演示。',
            '效果': '数字化展示效率提升，具体场景的改善效果。',
            '功能详解': '每个功能对应的具体使用场景，场景化的功能列表。',
            '场景举例': '3+ 个具体使用场景，每个场景的详细描述。',
            '对比优势': '对比传统方式在场景中的优势。',
            '配置说明': '在具体场景中的配置步骤。',
            'CTA': '固定格式，按模板执行。'
        },
        'c': {  # 效率派
            '钩子': '直接开门见山，强调效率提升。使用数字对比：X分钟→Y秒。',
            '痛点': '强调时间浪费、效率低下。用数字表达痛点。',
            '方案': '强调快速上手、立竿见影。简洁有力的解决方案描述。',
            '演示': '强调操作简单、时间短。数字化的效率展示。',
            '效果': '数字化的效率提升，前后对比动画。',
            '功能详解/场景举例': '每个功能/场景配一个数字，简洁的列表展示。',
            '对比优势': '数字对比，时间节省，效率提升。',
            '配置说明': '简化配置步骤，强调快速完成。',
            'CTA': '固定格式，按模板执行。'
        }
    }

    return guides.get(style, {}).get(scene_function, '按照{style.upper()}风格创作')


def main():
    parser = argparse.ArgumentParser(description='Generate multi-version timeline frameworks')
    parser.add_argument('timeline', type=str, help='Path to timeline.md')
    parser.add_argument('--skill-name', type=str, required=True, help='Skill name')
    parser.add_argument('--version', type=str, default='STANDARD', help='Version type (COMPACT/STANDARD/EXTENDED)')
    parser.add_argument('--output-dir', type=str, help='Output directory (default: {Skill}/02-timeline-script/versions/)')

    args = parser.parse_args()

    timeline_path = Path(args.timeline)
    if not timeline_path.exists():
        print(f"❌ Error: {timeline_path} not found")
        sys.exit(1)

    # 解析 timeline
    scenes = parse_timeline(timeline_path)
    print(f"📋 Found {len(scenes)} scenes in timeline.md")

    # 确定输出目录
    if args.output_dir:
        output_dir = Path(args.output_dir)
    else:
        output_dir = timeline_path.parent / "versions"
    output_dir.mkdir(exist_ok=True, parents=True)

    # 生成三个版本框架
    skill_info = {
        'name': args.skill_name,
        'version': args.version
    }

    for style in ['a', 'b', 'c']:
        print(f"🎬 Generating version-{style} framework...")

        framework = generate_version_framework(scenes, style, skill_info)

        output_file = output_dir / f"version-{style}.md"
        output_file.write_text(framework, encoding='utf-8')

        print(f"   ✅ Created: {output_file}")

    print(f"\n✅ All version frameworks generated to: {output_dir}")
    print("\n📝 接下来：")
    print("   1. AI 将基于这些框架创作 3 个不同风格的剧本")
    print("   2. 创作完成后运行: python3 generate-comparison.py")
    print("   3. 用户选择最佳版本")


if __name__ == '__main__':
    main()