# 竖版短视频流程化生产标准化工作流 v3.1

## 版本
v3.1 | 2026-02-26 | 动态时长模式

## 核心变化
- **动态时长模式**：视频时长由音频决定，不再强制 WPM
- **统一语速**：edge-tts 使用统一 rate (+10%)，保证各片段语速一致
- 支持 6/10/12 三个版本，根据内容复杂度选择
- 内容聚焦：OpenClaw Skill 价值展示

---

## 【执行原则】

1. **音频驱动原则**: 视频时长由音频实际时长决定
2. **统一语速原则**: 所有片段使用相同 rate，保证语速一致
3. **竖版适配优先原则**: 所有设计以 9:16 竖版为核心
4. **3不删原则**: 禁止删痛点、功能价值、操作结果
5. **版本选择原则**: 基于内容复杂度评估表，AI 推荐 + 用户确认

---

## 【分阶段执行工作流】

### 阶段一：信息输入与版本评估

#### 输入物料
- GitHub 仓库全量信息（README、文档、代码）

#### 核心执行动作

**1.1 信息挖掘**
```
目标仓库 → README + 文档 + 代码 → 提取：
- 核心功能（列表）
- 适用场景（列表）
- 配置方式（描述）
- 输入输出（格式）
```

**1.2 填写内容复杂度评估表**

```markdown
【Phase1 输出：内容复杂度评估表】

## 工具/Skill 基本信息
- Skill 名称：{名称}
- 仓库地址：{URL}
- 核心功能：{一句话}

## 复杂度评估
| 维度 | 评估结果 | 说明 |
|------|----------|------|
| 核心功能数量 | __ 个 | {具体功能} |
| 适用场景数量 | __ 个 | {列出场景} |
| 配置复杂度 | 简单/中等/复杂 | {说明} |
| 多个使用案例 | 是/否 | {说明} |
| 可与其他 Skill 组合 | — | 信息来源：仓库文档/代码 |

## 版本推荐
**推荐版本：__（COMPACT/STANDARD/EXTENDED）**
推荐理由：{基于评估的判断}
```

**1.3 等待用户确认版本**

```
等待用户输入：
- VERSION_CONFIRMED（确认推荐版本）
- VERSION=6（指定 6 场版）
- VERSION=10（指定 10 场版）
- VERSION=12（指定 12 场版）
```

#### 标准输出物
- 内容复杂度评估表
- 版本推荐

#### 执行方
AI 挖掘 + 联网搜索 → 用户确认

---

### 阶段二：多风格剧本生成与审核门

#### 输入物料
- 确认的版本（6/10/12）
- 对应版本的模板文件
- 阶段一的信息包

#### 核心执行动作

**2.1 选择模板**
```
COMPACT → references/templates/compact-6scenes.md
STANDARD → references/templates/standard-10scenes.md
EXTENDED → references/templates/extended-12scenes.md
```

**2.2 生成基础 timeline.md**

创建 Skill 目录并生成基础 timeline.md：

```bash
mkdir -p {Skill名称}/02-timeline-script
```

按模板场景逐场填写基础信息：
- Time（时长，仅作参考）
- Narration（口播）
- On-screen Text（字幕）
- Visual Design（视觉）
- Animation Timing（动效时机）

**⚠️ 固定结尾要求（必须遵守）**

所有视频的最后一个场景（Scene006/010/012）必须使用固定格式：

**固定口播**（不可修改）:
```
点赞收藏，关注我，每天一个 OpenClaw Skill。明天见。
```

**固定画面元素**（不可修改）:
- 👍 点赞图标
- ⭐ 收藏图标
- ➕ 关注按钮（带脉冲效果）
- "每天一个 OpenClaw Skill" 文字
- "明天见" 文字

**2.3 生成三个风格版本**

```bash
python3 .claude/skills/vertical-video-producer/scripts/generate-timelines.py \
  {Skill名称}/02-timeline-script/timeline.md \
  --skill-name {Skill名称} \
  --version {COMPACT/STANDARD/EXTENDED}
```

生成三个剧本版本到 `versions/` 目录：
- version-a.md（功能派：详细展示技术细节）
- version-b.md（场景派：聚焦使用场景）
- version-c.md（效率派：强调效率提升）

**2.4 生成对比表**

```bash
python3 .claude/skills/vertical-video-producer/scripts/generate-comparison.py \
  {Skill名称}/02-timeline-script/versions/
```

生成 comparison.md，展示各版本差异

**2.5 等待用户选择（审核门）**

输出剧本对比摘要，等待用户选择：
```
✅ 剧本生成完成！

| 版本 | 风格 | 场景数 | 特点 |
|------|------|--------|------|
| A | 功能派 | 10 | 技术细节丰富 |
| B | 场景派 | 10 | 使用场景多样 |
| C | 效率派 | 10 | 简洁有力 |

📋 查看完整剧本：SHOW=version-a/b/c
📌 选择版本：SELECT=A/B/C
```

**Skill 执行到此暂停，等待用户第二次调用**

**2.6 锁定选定剧本（第二次调用）**

用户传入 `SELECT={A/B/C}` 后：

1. 将选定版本复制为 timeline.md
2. 创建 decision.md 记录决策原因
3. 输出 "PHASE2_LOCKED"
4. 继续执行下一步

**2.7 格式校验（仅检查格式，不检查 WPM）**

```bash
python3 .claude/skills/vertical-video-producer/scripts/validate-timeline.py {Skill名称}/02-timeline-script/timeline.md
```

WPM 仅作参考提示，不阻止流程。

#### 标准输出物
- `{Skill名称}/02-timeline-script/versions/` - 三个风格版本
- `{Skill名称}/02-timeline-script/comparison.md` - 版本对比表
- `{Skill名称}/02-timeline-script/timeline.md` - 锁定的剧本
- `{Skill名称}/02-timeline-script/decision.md` - 剧本决策记录

#### 执行方
AI 生成 + 脚本工具 + 用户选择

---

### 阶段三：分段口播音频生成（动态时长模式）

#### 输入物料
- 锁定版 timeline.md
- 口播文案

#### 核心执行动作

**3.1 创建音频生成脚本**
创建目录并生成脚本：
```bash
mkdir -p {Skill名称}/03-production/taska-audio
```

**3.2 生成音频（统一 rate）**

```bash
# 统一使用 +10% 语速，保证所有片段语速一致
VOICE="zh-CN-XiaoxiaoNeural"
RATE="+10%"

edge-tts --voice $VOICE --rate $RATE --text "口播内容" --write-to scene_001.wav
```

**关键配置：**
- 语音: zh-CN-XiaoxiaoNeural
- rate: +10%（所有片段统一）
- 格式: WAV / 48kHz / 2ch

**3.3 记录实际时长**

生成 `audio-durations.json`：
```json
{
  "scene_001": {"duration": 5.2},
  "scene_002": {"duration": 6.8},
  "scene_003": {"duration": 5.5},
  ...
}
```

#### 标准输出物
- `{Skill名称}/03-production/taska-audio/scene_001.wav ~ scene_010.wav`
- `{Skill名称}/03-production/audio-durations.json`

#### 执行方
edge-tts + Python 脚本

---

### 阶段四：Remotion 开发与视频合成（动态时长）

#### ⚠️ 铁律：字幕是必需的

**每个场景都必须有字幕！** 字幕是视频的核心组成部分，不是可选功能。

所有布局组件（Opening、PainPoint、FeatureGrid、CTA 等）都必须：
1. 接收 `narration` 参数（口播内容）
2. 在场景底部渲染黄底黑字的字幕（#FFD700 背景）
3. 使用 `ANIMATION_TIMING.caption` 控制字幕淡入时机

#### 输入物料
- 锁定版 timeline.md
- 音频文件
- audio-durations.json

#### 核心执行动作

**4.1 初始化 Remotion 项目（必须使用模板）**

```bash
cp -r .claude/skills/vertical-video-producer/remotion-template {Skill名称}/04-composition/remotion
cd {Skill名称}/04-composition/remotion
npm install
```

**⚠️ 关键：必须使用模板中的布局组件！**

模板布局组件位置：`remotion-template/src/scene-layouts/`

**禁止行为：**
- ❌ 不要自己创建布局组件
- ❌ 不要修改布局组件的字幕渲染逻辑
- ❌ 不要省略 `narration` 参数

复制音频文件：
```bash
mkdir -p public/audio
cp ../../03-production/taska-audio/*.wav public/audio/
```

**4.2 创建音频时长配置**

将 `audio-durations.json` 复制到 `src/audio-durations.json`

**4.3 开发场景组件（必须传递 narration 参数）**

**⚠️ 每个场景组件都必须传递 `narration` 参数！**

使用智能布局匹配器自动选择场景布局：

| 布局类型 | 触发关键词 | 效果 |
|----------|-----------|------|
| `Opening` | "每天一个"、"今天"、"开场" | 噪声背景 + Logo 组装动画 |
| `PainPoint` | "痛点"、"困境"、"问题" | 左右分栏 + 震动效果 |
| `Pipeline` | "流水线"、"步骤"、"流程" | 上中下分层 + 连线动画 |
| `Terminal` | "命令"、"/digest"、"演示" | 终端窗口 + 打字机效果 |
| `Comparison` | "对比"、"vs"、"提升"、"倍" | 对比卡片 + 数字弹跳 |
| `FeatureGrid` | "特性"、"功能"、"支持" | 卡片网格 + 依次弹出 |
| `IconMatrix` | "场景"、"适用"、"人群" | 图标矩阵 + 旋转入场 |
| `VSTable` | "优势"、"传统" | VS 表格 + 高亮闪烁 |
| `Steps` | "配置"、"三步"、"快速上手" | 步骤卡片 + 进度条 |
| `CTA` | "点赞"、"收藏"、"明天见" | 脉冲效果 + 粒子环绕 |

**匹配优先级：**
1. 最后一个场景 → 强制 CTA
2. 第一个场景 → 优先 Opening
3. 其他 → 按关键词匹配，默认 FeatureGrid

**✅ 正确示例（必须传递 narration）：**
```typescript
// src/scenes/Scene001.tsx
import { Opening } from "../scene-layouts";

export const Scene001: React.FC = () => {
  return (
    <Opening
      audioFile="scene_001.wav"
      narration="每天一个 Skill，今天给大家介绍 Remotion"  // ← 必需！
      title="Remotion"
      subtitle="用代码做视频"
      brand={BRAND}
    />
  );
};
```

**4.4 创建完整视频组合（动态时长）**

```typescript
// 从 audio-durations.json 读取实际时长
const AUDIO_DURATIONS = {
  scene_001: 5.2,
  scene_002: 6.8,
  ...
};

// 动态计算帧数
const getFramesFromDuration = (duration: number) => Math.ceil(duration * 30);

// 使用 Sequence 组件
<Sequence from={0} durationInFrames={getFramesFromDuration(AUDIO_DURATIONS.scene_001)}>
  <Scene001 audioFile="scene_001.wav" />
</Sequence>
```

**4.5 预览调试**
```bash
npm start
```

**4.6 渲染最终视频**
```bash
mkdir -p ../output
npx remotion render {SkillName}Full ../output/{Skill名称}-final.mp4 \
  --codec=h264 \
  --pixel-format=yuv420p \
  --audio-codec=aac \
  --audio-bitrate=192k
```

#### 标准输出物
- `{Skill名称}/04-composition/remotion/` - 完整的 Remotion 项目
- `{Skill名称}/04-composition/output/{Skill名称}-final.mp4` - 最终视频文件
- **所有场景组件都传递了 `narration` 参数**

#### 字幕功能验证（必须通过）

```bash
# 检查场景组件是否包含 narration 参数
grep -r "narration" {Skill名称}/04-composition/remotion/src/scenes/

# 检查布局组件是否包含字幕渲染（黄底 #FFD700）
grep -r "FFD700\|captionOpacity" {Skill名称}/04-composition/remotion/src/scene-layouts/
```

**⚠️ 只有当以下条件全部满足时，Phase 4 才算完成：**
1. 视频文件存在
2. 所有场景组件都传递了 `narration` 参数
3. 布局组件包含字幕渲染代码

---

## 【动态时长模式参数】

| 参数 | 值 | 说明 |
|------|-----|------|
| 场景数 | 6/10/12 | 根据版本选择 |
| 语速 | 统一 +10% | 所有片段使用相同 rate |
| 视频时长 | 音频时长之和 | 动态计算 |
| 帧率 | 30 fps | 固定 |
| 画幅 | 1080×1920 | 竖版 9:16 |

其他参数（音频格式、输出编码）见 common/production-rules.md
