#!/usr/bin/env python3
"""
Scene 组件自动生成脚本 v2.1
- Scene001 使用精美模板（粒子、光晕、渐变）
- 最后一个场景使用固定 CTA 模板
- 中间场景使用简化模板
"""

import re
import sys
import argparse
from pathlib import Path
from typing import Dict, List

# 读取精美的 Scene001 模板
RICH_SCENE_TEMPLATE = '''// Scene001: 钩子（开场）
// AI 生成 - 基于 whisper 精美模板

import React from "react";
import {
  AbsoluteFill,
  useCurrentFrame,
  useVideoConfig,
  interpolate,
  spring,
  staticFile,
} from "remotion";
import { Audio } from "@remotion/media";
import { DESIGN, getBrandConfig } from "../design";
import { Subtitle } from "../components/Subtitle";

interface Scene001Props {
  brand: {
    name: string;
    primary: string;
    primaryDim: string;
    secondary: string;
    accent: string;
    gradientStart: string;
    gradientEnd: string;
  };
  audioFile: string;
  content: {
    title: string;
    subtitle: string;
    description: string;
    narration: string;
  };
}

// 粒子组件
const Particle: React.FC<{ style: React.CSSProperties; brand: Scene001Props['brand'] }> = ({ style, brand }) => (
  <div style={{
    position: "absolute",
    width: 4,
    height: 4,
    borderRadius: "50%",
    background: brand.primary,
    boxShadow: `0 0 10px ${brand.primary}, 0 0 20px ${brand.primary}`,
    ...style,
  }} />
);

export const Scene001: React.FC<Scene001Props> = ({ brand, audioFile, content }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const startFrame = 0;

  // Logo bounce spring animation
  const logoScale = spring({
    frame: frame - startFrame - 20,
    fps,
    config: { damping: 8 },
  });

  // Fade in animations
  const opacity = interpolate(frame - startFrame, [0, 30], [0, 1], {
    extrapolateRight: "clamp",
  });

  const textOpacity = interpolate(frame - startFrame, [60, 90], [0, 1], {
    extrapolateRight: "clamp",
  });

  // 粒子生成 - 30个粒子随机位置
  const particles = React.useMemo(() => {
    return Array.from({ length: 30 }, (_, i) => ({
      id: i,
      x: 50 + (Math.sin(i * 0.5) * 40),
      y: 50 + (Math.cos(i * 0.7) * 40),
      delay: i * 3,
      size: 2 + Math.random() * 4,
    }));
  }, []);

  // Logo 发光脉冲
  const pulseScale = 1 + Math.sin((frame - startFrame) * 0.05) * 0.05;
  const pulseOpacity = 0.5 + Math.sin((frame - startFrame) * 0.03) * 0.3;

  // 创建动态设计（使用品牌色）
  const design = {
    ...DESIGN,
    colors: {
      ...DESIGN.colors,
      primary: brand.primary,
      primaryDim: brand.primaryDim,
      secondary: brand.secondary,
      accent: brand.accent,
    },
    gradients: {
      main: `linear-gradient(135deg, ${brand.gradientStart} 0%, ${brand.gradientEnd} 100%)`,
      text: `linear-gradient(135deg, ${brand.primary} 0%, ${brand.secondary} 100%)`,
      glow: `radial-gradient(circle, ${brand.primaryDim} 0%, transparent 60%)`,
    },
  };

  return (
    <AbsoluteFill
      style={{
        background: `linear-gradient(180deg, ${design.colors.dark} 0%%, ${design.colors.surface} 100%%)`,
        fontFamily: design.fonts.notoSans,
        overflow: "hidden",
      }}
    >
      {/* 动画粒子 */}
      {particles.map((p) => {
        const particleFrame = frame - startFrame - p.delay;
        const particleOpacity = interpolate(
          particleFrame,
          [0, 30, 90],
          [0, 1, 0],
          { extrapolateRight: "clamp", extrapolateLeft: "clamp" }
        );
        const particleY = interpolate(
          particleFrame,
          [0, 120],
          [p.y, p.y + 80],
          { extrapolateRight: "clamp" }
        );

        return (
          <Particle
            key={p.id}
            brand={brand}
            style={{
              left: `${p.x}%`,
              top: `${particleY}%`,
              width: p.size,
              height: p.size,
              opacity: particleOpacity * 0.6,
            }}
          />
        );
      })}

      {/* 背景光晕 */}
      <div
        style={{
          position: "absolute",
          left: "50%",
          top: "50%",
          transform: "translate(-50%, -50%)",
          width: 600,
          height: 600,
          borderRadius: "50%",
          background: design.colors.primaryDim,
          filter: "blur(100px)",
          opacity: pulseOpacity,
        }}
      />

      {/* 主内容 */}
      <div
        style={{
          position: "absolute",
          left: "50%%",
          top: "50%%",
          transform: "translate(-50%%, -50%%)",
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          gap: 30,
        }}
      >
        {/* 主标题 */}
        <div
          style={{
            fontSize: 56,
            fontWeight: 700,
            color: design.colors.textSecondary,
            opacity: interpolate(frame - startFrame, [0, 30], [0, 1], { extrapolateRight: "clamp" }),
            textAlign: "center",
            letterSpacing: "1",
          }}
        >
          {content.title}
        </div>

        {/* 副标题 - 工具名 */}
        <div
          style={{
            fontSize: 72,
            fontWeight: 900,
            background: design.gradients.text,
            WebkitBackgroundClip: "text",
            WebkitTextFillColor: "transparent",
            opacity: interpolate(frame - startFrame, [20, 50], [0, 1], { extrapolateRight: "clamp" }),
            textShadow: `0 0 40px ${brand.primary}60`,
            letterSpacing: "2",
          }}
        >
          {content.subtitle}
        </div>

        {/* 分隔线 */}
        <div
          style={{
            width: 200,
            height: 2,
            background: `linear-gradient(90deg, transparent, ${brand.primary}, transparent)`,
            opacity: interpolate(frame - startFrame, [50, 70], [0, 1], { extrapolateRight: "clamp" }),
          }}
        />

        {/* 描述 */}
        <div
          style={{
            fontSize: design.type.h3,
            fontWeight: 500,
            color: brand.primary,
            opacity: interpolate(frame - startFrame, [100, 130], [0, 1], { extrapolateRight: "clamp" }),
          }}
        >
          {content.description}
        </div>
      </div>

      {/* 进度条 */}
      <div
        style={{
          position: "absolute",
          bottom: 80,
          left: "50%",
          transform: "translateX(-50%)",
          width: 200,
          height: 3,
          background: "rgba(255,255,255,0.1)",
          borderRadius: 2,
        }}
      >
        <div
          style={{
            height: "100%",
            width: `${interpolate(frame - startFrame, [0, 180], [0, 100], { extrapolateRight: "clamp" })}%`,
            background: brand.primary,
            borderRadius: 2,
            boxShadow: `0 0 10px ${brand.primary}`,
          }}
        />
      </div>

      {/* 音频 */}
      <Audio src={staticFile(`audio/${audioFile}`)} />

      {/* 字幕 */}
      <Subtitle
        text={content.narration}
        startFrame={0}
      />
    </AbsoluteFill>
  );
};
'''

# 简化场景模板（用于 Scene002-009/011，不包括最后一个 CTA 场景）
SIMPLE_SCENE_TEMPLATE = '''// Scene%03d: %s
// AI 生成 - 基于 timeline.md

import React from "react";
import {
  AbsoluteFill,
  useCurrentFrame,
  interpolate,
  staticFile,
} from "remotion";
import { Audio } from "@remotion/media";
import { DESIGN, getBrandConfig } from "../design";
import { Subtitle } from "../components/Subtitle";

interface Scene%03dProps {
  brand: {
    name: string;
    primary: string;
    primaryDim: string;
    secondary: string;
    accent: string;
    gradientStart: string;
    gradientEnd: string;
  };
  audioFile: string;
  content: {
    title: string;
    subtitle: string;
    description: string;
    narration: string;
  };
}

export const Scene%03d: React.FC<Scene%03dProps> = ({ brand, audioFile, content }) => {
  const frame = useCurrentFrame();
  const startFrame = 0;
  const duration = 180;  // 6 seconds

  const design = {
    ...DESIGN,
    colors: {
      ...DESIGN.colors,
      primary: brand.primary,
      primaryDim: brand.primaryDim,
      secondary: brand.secondary,
    },
  };

  // 淡入动画
  const opacity = interpolate(frame - startFrame, [0, 30], [0, 1], {
    extrapolateRight: "clamp",
  });

  // 文字逐个淡入
  const textOpacity = interpolate(frame - startFrame, [30, 60], [0, 1], {
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill
      style={{
        background: `linear-gradient(180deg, ${design.colors.dark} 0%%, ${design.colors.surface} 100%%)`,
        fontFamily: design.fonts.notoSans,
      }}
    >
      {/* 背景：品牌色渐变光晕 */}
      <div
        style={{
          position: "absolute",
          left: "50%%",
          top: "50%%",
          transform: "translate(-50%%, -50%%)",
          width: 800,
          height: 800,
          borderRadius: "50%%",
          background: design.colors.primaryDim,
          filter: "blur(150px)",
          opacity: 0.5,
        }}
      />

      {/* 内容 */}
      <div
        style={{
          position: "absolute",
          left: "50%%",
          top: "50%%",
          transform: "translate(-50%%, -50%%)",
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          gap: 40,
          opacity,
        }}
      >
        {/* 标题 */}
        <div
          style={{
            fontSize: 64,
            fontWeight: 900,
            background: `linear-gradient(135deg, ${brand.primary} 0%%, ${brand.secondary} 100%%)`,
            WebkitBackgroundClip: "text",
            WebkitTextFillColor: "transparent",
            textAlign: "center",
            textShadow: `0 0 40px ${brand.primary}60`,
          }}
        >
          {content.title}
        </div>

        {/* 副标题 */}
        {content.subtitle && (
          <div
            style={{
              fontSize: design.type.h3,
              color: design.colors.text,
              textAlign: "center",
              lineHeight: 1.5,
              opacity: textOpacity,
            }}
          >
            {content.subtitle}
          </div>
        )}
      </div>

      {/* 进度条 */}
      <div
        style={{
          position: "absolute",
          bottom: 80,
          left: "50%%",
          transform: "translateX(-50%%)",
          width: 200,
          height: 3,
          background: "rgba(255,255,255,0.1)",
          borderRadius: 2,
        }}
      >
        <div
          style={{
            height: "100%%",
            width: `${interpolate(frame - startFrame, [0, duration], [0, 100], { extrapolateRight: "clamp" })}%%`,
            background: brand.primary,
            borderRadius: 2,
            boxShadow: `0 0 10px ${brand.primary}`,
          }}
        />
      </div>

      {/* 音频 */}
      <Audio src={staticFile(`audio/${audioFile}`)} />

      {/* 字幕 */}
      <Subtitle
        text={content.narration}
        startFrame={0}
      />
    </AbsoluteFill>
  );
};
'''


def load_cta_template(script_dir: Path) -> str:
    """加载固定 CTA 模板"""
    cta_template_path = script_dir.parent / "remotion-template" / "src" / "scenes" / "SceneCTA.template.tsx"
    if cta_template_path.exists():
        return cta_template_path.read_text(encoding='utf-8')
    else:
        # 如果模板文件不存在，返回内联的简化 CTA 模板
        return '''// CTA 固定结尾场景（自动生成）
import React from "react";
import { AbsoluteFill, useCurrentFrame, interpolate, spring, staticFile } from "remotion";
import { Audio } from "@remotion/media";
import { DESIGN, getBrandConfig } from "../design";
import { Subtitle } from "../components/Subtitle";

interface SceneCTAProps {
  brand: any;
  audioFile: string;
  content: { narration: string };
}

export const SceneCTA: React.FC<SceneCTAProps> = ({ brand, audioFile, content }) => {
  const frame = useCurrentFrame();
  const startFrame = 0;
  const design = { ...DESIGN, colors: { ...DESIGN.colors, primary: brand.primary, primaryDim: brand.primaryDim } };
  const opacity = interpolate(frame - startFrame, [0, 30], [0, 1], { extrapolateRight: "clamp" });

  return (
    <AbsoluteFill style={{ background: `linear-gradient(180deg, ${design.colors.dark} 0%, ${design.colors.surface} 100%)`, fontFamily: design.fonts.notoSans }}>
      <div style={{ position: "absolute", left: "50%", top: "50%", transform: "translate(-50%, -50%)", textAlign: "center", opacity }}>
        <div style={{ fontSize: 64, fontWeight: 900, color: brand.primary, marginBottom: 40 }}>
          点赞收藏，关注我
        </div>
        <div style={{ fontSize: 48, fontWeight: 700, background: `linear-gradient(135deg, ${brand.primary} 0%, ${brand.secondary} 100%)`, WebkitBackgroundClip: "text", WebkitTextFillColor: "transparent" }}>
          每天一个 OpenClaw Skill
        </div>
      </div>
      <Audio src={staticFile(`audio/${audioFile}`)} />
      <Subtitle text={content.narration} startFrame={0} />
    </AbsoluteFill>
  );
};
'''


def parse_scene_content(content: str, scene_no: str) -> Dict[str, str]:
    """解析场景内容"""
    result = {
        'title': '',
        'subtitle': '',
        'description': '',
        'narration': '',
    }

    # 提取 On-screen Text 作为标题
    onscreen_match = re.search(r'\*\*On-screen Text:\*\*\s*(.+?)(?=\n\*\*|\n###|$)', content, re.DOTALL)
    if onscreen_match:
        text = onscreen_match.group(1).strip()
        # 如果有多行，取第一行作为标题，其余作为副标题
        lines = [l.strip('- ') for l in text.split('\n') if l.strip()]
        if lines:
            result['title'] = lines[0]
            if len(lines) > 1:
                result['subtitle'] = ' '.join(lines[1:3])  # 最多取前3行

    # 提取 Narration
    narration_match = re.search(r'\*\*Narration:\*\*\s*(.+?)(?=\n\*\*|\n###|$)', content, re.DOTALL)
    if narration_match:
        result['narration'] = narration_match.group(1).strip()

    # 提取 Visual Design 作为描述
    visual_match = re.search(r'\*\*Visual Design:\*\*\s*(.+?)(?=\n\*\*|\n###|$)', content, re.DOTALL)
    if visual_match:
        result['description'] = visual_match.group(1).strip()[:100]  # 截断过长文本

    return result


def is_fixed_ending_scene(block: str) -> bool:
    """检查是否是固定结尾场景"""
    # 固定结尾的特征 Narration 包含特定关键词
    narration_match = re.search(r'\*\*Narration:\*\*\s*(.+?)(?=\n\*\*|\n###|$)', block, re.DOTALL)
    if narration_match:
        narration = narration_match.group(1)
        # 检查是否包含固定结尾的关键词
        return all(phrase in narration for phrase in ['点赞收藏', '关注我', '每天一个 OpenClaw Skill', '明天见'])
    return False


def generate_scene_files(scenes: List[Dict], skill_name: str, output_dir: Path, script_dir: Path):
    """生成场景组件文件"""
    output_dir.mkdir(parents=True, exist_ok=True)

    # 加载 CTA 模板
    cta_template = load_cta_template(script_dir)

    # 遍历所有场景
    for i, scene in enumerate(scenes):
        scene_no = scene['id']
        scene_num = int(scene_no)
        block = scene.get('block', '')

        # 检查是否是最后一个场景（固定结尾）
        is_last_scene = (i == len(scenes) - 1)
        is_fixed_ending = is_fixed_ending_scene(block)

        if is_last_scene or is_fixed_ending:
            # 使用 CTA 模板
            # 替换 export 名称
            cta_code = re.sub(
                r'export const SceneCTA:',
                f'export const Scene{scene_no}:',
                cta_template
            )
            # 替换 interface 名称
            cta_code = re.sub(
                r'interface SceneCTAProps',
                f'interface Scene{scene_no}Props',
                cta_code
            )
            # 替换组件内引用
            cta_code = re.sub(
                r': React\.FC<SceneCTAProps>',
                f': React.FC<Scene{scene_no}Props>',
                cta_code
            )

            output_file = output_dir / f"Scene{scene_no}.tsx"
            output_file.write_text(cta_code, encoding='utf-8')
            print(f"✅ Generated: {output_file} (Fixed CTA template)")

        elif scene_num == 1:
            # Scene001 使用精美模板
            scene_001_code = RICH_SCENE_TEMPLATE
            output_file = output_dir / "Scene001.tsx"
            output_file.write_text(scene_001_code, encoding='utf-8')
            print(f"✅ Generated: {output_file} (Rich template with particles + glow)")

        else:
            # 其他场景使用简化模板
            # 5 个占位符：comment Scene%03d, comment %s, interface Scene%03d, component Scene%03d, React.FC Scene%03d
            code = SIMPLE_SCENE_TEMPLATE % (
                scene_num,           # 1: // Scene%03d: (comment)
                f"Scene{scene_no}",  # 2: %s (comment scene name)
                scene_num,           # 3: interface Scene%03dProps
                scene_num,           # 4: export const Scene%03d
                scene_num,           # 5: React.FC<Scene%03dProps>
            )

            output_file = output_dir / f"Scene{scene_no}.tsx"
            output_file.write_text(code, encoding='utf-8')
            print(f"✅ Generated: {output_file} (Simple template with brand gradient)")


def main():
    parser = argparse.ArgumentParser(description='Generate Remotion Scene components from timeline.md (v2.1 with CTA support)')
    parser.add_argument('timeline', type=str, help='Path to timeline.md')
    parser.add_argument('-o', '--output', type=str, help='Output directory for Scene files')
    parser.add_argument('--skill-name', type=str, help='Skill name (defaults to parent dir name)')

    args = parser.parse_args()

    timeline_path = Path(args.timeline)
    if not timeline_path.exists():
        print(f"❌ Error: {timeline_path} not found")
        sys.exit(1)

    # 读取 timeline.md
    md_content = timeline_path.read_text(encoding='utf-8')

    # 解析场景
    scene_blocks = re.split(r'\n###\s*Scene(\d{2,3}):', md_content)
    scenes = []
    for i in range(1, len(scene_blocks), 2):
        scene_no = scene_blocks[i].zfill(3)
        block_content = scene_blocks[i + 1] if i + 1 < len(scene_blocks) else ""
        scenes.append({'id': scene_no, 'block': block_content})

    print(f"📋 Found {len(scenes)} scenes in timeline.md")

    # 确定输出目录
    if args.output:
        output_dir = Path(args.output)
    else:
        skill_dir = timeline_path.parent.parent
        output_dir = skill_dir / "04-composition" / "remotion" / "src" / "scenes"

    # 获取脚本目录（用于加载 CTA 模板）
    script_dir = Path(__file__).parent

    # 生成场景组件
    generate_scene_files(scenes, args.skill_name or "default", output_dir, script_dir)

    print(f"\n✅ Done!")
    print(f"📊 Scene001: Rich template with 30 particles + glow")
    print(f"📊 Scene{scenes[-1]['id']}: Fixed CTA template")
    print(f"\nNext steps:")
    print(f"  1. cd {output_dir.parent.parent}")
    print(f"  2. npm install  # If not already done")
    print(f"  3. Edit scene files to fill in actual content")
    print(f"  4. npm start  # Preview!")
    print(f"  5. npx remotion render {{SkillName}}Full ../output/{{skill_name}}-final.mp4 --codec=h264 --pixel-format=yuv420p --audio-codec=aac --audio-bitrate=192k")


if __name__ == '__main__':
    main()
