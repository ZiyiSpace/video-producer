# 6 场精简版模板 (COMPACT)

## 版本信息
- [VERSION]=COMPACT
- [场景数量]=6
- [目标时长]=30-45秒
- [适用范围]=功能简单（≤2个核心功能、≤2个适用场景、配置简单）

## 场景列表

| Scene | 功能 | 必需标签 | 时长建议 |
|-------|------|----------|----------|
| 001 | 钩子 | SERIES_OPEN, HOOK_BENEFIT | 5-7s |
| 002 | 痛点 | PAIN_SCENE, PAIN_COST | 5-7s |
| 003 | 方案 | SOLUTION_LINE, CORE_PRINCIPLE | 5-7s |
| 004 | 演示 | DEMO_COMMAND, DEMO_RESULT | 5-7s |
| 005 | 效果 | EFFICIENCY_GAIN, REUSE_VALUE | 5-7s |
| 006 | CTA（固定结尾） | 固定格式，无需标签 | 5-7s |

## 场景详细定义

### Scene001: 钩子
**功能**: 系列开场 + Skill 介绍 + 核心增益

**必需标签**:
- [SERIES_OPEN]: 固定开场"每天一个 OpenClaw Skill，今天是{工具名}"
- [HOOK_BENEFIT]: 一句话讲核心增益（省时/离线/自动化/隐私/免费等）

**固定口播格式**:
每天一个 OpenClaw Skill，今天是{工具名}。{HOOK_BENEFIT内容}

**On-screen Text**: 每天一个 Skill + 工具名 + 核心增益
**Visual**: 标题下落 + 关键词弹跳
**Animation**: 0-30f 标题入场，30-60f 关键词弹跳

### Scene002: 痛点
**功能**: 让用户产生"这就是我"的共鸣

**必需标签**:
- [PAIN_SCENE]: 具体场景
- [PAIN_COST]: 后果（时间/钱/隐私/失败率）

**On-screen Text**: 场景 + 后果关键词
**Visual**: 红色警告 + 痛点图标

### Scene003: 方案
**功能**: Skill 出场作为解决方案

**必需标签**:
- [SOLUTION_LINE]: 现在用 X 就不一样了
- [CORE_PRINCIPLE]: 核心原理（1句）

**On-screen Text**: Skill 名 + 一句话原理
**Visual**: 亮色过渡 + Skill 名放大

### Scene004: 演示
**功能**: 展示在 OpenClaw 里的调用方式

**必需标签**:
- [DEMO_COMMAND]: 可复制命令或操作步骤
- [DEMO_RESULT]: 输出结果

**On-screen Text**: 命令 + 结果关键词
**Visual**: 终端窗口 + 打字效果

### Scene005: 效果
**功能**: 数字化展示效率提升

**必需标签**:
- [EFFICIENCY_GAIN]: 数字化表达（省多少/快多少）
- [REUSE_VALUE]: 复用价值

**On-screen Text**: 数字 + 复用关键词
**Visual**: 数字动画 + 对比卡片

### Scene006: CTA（固定结尾）
**功能**: 关注引导（固定格式，不可修改）

**固定口播**:
点赞收藏，关注我，每天一个 OpenClaw Skill。明天见。

**On-screen Text**:
- 👍 点赞
- ⭐ 收藏
- ➕ 关注我
- 每天一个 Skill

**Visual Design**:
- 背景：品牌色渐变 + 光晕
- 中心：三个图标依次弹出（点赞、收藏、关注）
- 底部："每天一个 OpenClaw Skill" 淡入
- 动画：按钮脉冲效果

**Animation Timing**:
- 0-1s：点赞图标弹出
- 1-2s：收藏图标弹出
- 2-3s：关注按钮弹出
- 3-6s：按钮持续脉冲 + 文字淡入
