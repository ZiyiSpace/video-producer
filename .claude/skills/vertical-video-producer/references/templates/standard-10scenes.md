# 10 场完整版模板 (STANDARD)

## 版本信息
- [VERSION]=STANDARD
- [场景数量]=10
- [目标时长]=60-75秒
- [适用范围]=功能中等（3-4个核心功能、3-5个适用场景、配置中等）

## 场景列表

| Scene | 功能 | 必需标签 | 时长建议 |
|-------|------|----------|----------|
| 001 | 钩子 | HOOK_BENEFIT, SERIES_OPEN, PROMISE | 5-7s |
| 002 | 痛点 | PAIN_SCENE, PAIN_COST | 5-7s |
| 003 | 方案 | SOLUTION_LINE, CORE_PRINCIPLE | 5-7s |
| 004 | 演示 | DEMO_COMMAND, DEMO_RESULT, OPENCLAW_USAGE | 5-7s |
| 005 | 效果 | EFFICIENCY_GAIN, BEFORE_AFTER, WOW_NUMBER | 5-7s |
| 006 | 功能详解 | FEATURE_LIST | 5-7s |
| 007 | 场景举例 | USE_CASE_LIST | 5-7s |
| 008 | 对比优势 | VS_TRADITIONAL | 5-7s |
| 009 | 配置说明 | CONFIG_STEPS | 5-7s |
| 010 | CTA（固定结尾） | 固定格式，无需标签 | 5-7s |

## 场景详细定义

### Scene001: 钩子
**功能**: 系列开场 + Skill 介绍 + 内容承诺

**必需标签**:
- [SERIES_OPEN]: 固定句"每天一个 OpenClaw Skill，今天是{工具名}"
- [HOOK_BENEFIT]: 核心增益
- [PROMISE]: 本条讲什么

### Scene002: 痛点
**功能**: 场景 + 后果（同 COMPACT）

**必需标签**: PAIN_SCENE, PAIN_COST

### Scene003: 方案
**功能**: Skill 出场（同 COMPACT）

**必需标签**: SOLUTION_LINE, CORE_PRINCIPLE

### Scene004: 演示
**功能**: 调用演示 + OpenClaw 使用说明

**必需标签**:
- [DEMO_COMMAND]: 可复制命令或操作步骤
- [DEMO_RESULT]: 输出结果
- [OPENCLAW_USAGE]: 在 OpenClaw 里怎么调用/配置

### Scene005: 效果
**功能**: 效率提升 + 前后对比 + 数字效果

**必需标签**:
- [EFFICIENCY_GAIN]: 数字化表达
- [BEFORE_AFTER]: 旧→新
- [WOW_NUMBER]: 具体数字

### Scene006: 功能详解
**功能**: 列出多个核心功能

**必需标签**:
- [FEATURE_LIST]: 3+ 个核心功能

**On-screen Text**: 功能列表（卡片式）
**Visual**: 卡片依次弹出

### Scene007: 场景举例
**功能**: 列出多个适用场景

**必需标签**:
- [USE_CASE_LIST]: 3+ 个适用场景

**On-screen Text**: 场景列表
**Visual**: 场景图标 + 名称

### Scene008: 对比优势
**功能**: 对比传统方式/竞品

**必需标签**:
- [VS_TRADITIONAL]: 相对传统方式的优势

**On-screen Text**: 对比表格
**Visual**: 左右对比卡片

### Scene009: 配置说明
**功能**: 简要配置步骤

**必需标签**:
- [CONFIG_STEPS]: 2-3 步配置

**On-screen Text**: 步骤列表
**Visual**: 步骤动画

### Scene010: CTA（固定结尾）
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
