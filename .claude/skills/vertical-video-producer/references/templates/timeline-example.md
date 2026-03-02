# timeline.md 严格格式示例

> **重要提醒**: AI 生成 timeline.md 时必须严格遵守此格式！
> - 禁止修改 Scene 标题格式
> - 禁止省略任何必需字段
> - 禁止自创格式

---

## 文件头部格式（必须包含）

```markdown
# {Skill名称} 视频分镜脚本
[VERSION]=STANDARD
[STYLE_SET]=A
```

说明：
- `[VERSION]`: 必须是 COMPACT/STANDARD/EXTENDED 之一
- `[STYLE_SET]`: 可选，默认 A

---

## Scene 块格式（每个场景必须遵循）

### Scene001: 钩子
**功能**: 系列开场 + Skill 介绍 + 核心增益

**Time:** 6.0 seconds (180 frames @ 30fps)

**Narration:**
[SERIES_OPEN]每天一个 OpenClaw Skill，今天是 {工具名}。[/SERIES_OPEN]
[HOOK_BENEFIT]{核心增益，5字以内}[/HOOK_BENEFIT]

**On-screen Text:**
- 每天一个 Skill
- {核心增益}
- 本条讲清

**Visual Design:**
- 背景：渐变 + 动态元素
- 主文字：系列标题 + 工具名
- 强调：核心增益（动画高亮）

**Animation Timing:**
- 0-1s：系列标题淡入
- 1-3s：工具名弹出
- 3-6s：核心增益强调

---

### Scene002: 痛点
**Time:** 6.0 seconds (180 frames @ 30fps)

**Narration:**
[PAIN_SCENE]{具体痛点场景}[/PAIN_SCENE]
[PAIN_COST]{时间/精力成本}[/PAIN_COST]

**On-screen Text:**
- {痛点1}
- {痛点2}

**Visual Design:**
- 背景：暗色调
- 图标：痛点场景（如：时钟、文件堆、同步图标）
- 文字：痛点列表

**Animation Timing:**
- 0-2s：痛点场景展示
- 2-4s：痛点列表依次弹出
- 4-6s：成本强调（数字放大）

---

### Scene003: 方案
**Time:** 6.0 seconds (180 frames @ 30fps)

**Narration:**
[SOLUTION_LINE]现在有了 {Skill名称}，一切都不一样了。[/SOLUTION_LINE]
[CORE_PRINCIPLE]{核心原理，一句话}[/CORE_PRINCIPLE]

**On-screen Text:**
- {Skill名称}
- {核心原理关键词}

**Visual Design:**
- 背景：明色调切换
- 中心：Skill 名称 + Logo
- 图标：核心原理可视化

**Animation Timing:**
- 0-1s：暗→明切换
- 1-3s：Skill 名称弹出
- 3-6s：核心原理动画

---

### Scene004: 演示
**Time:** 7.0 seconds (210 frames @ 30fps)

**Narration:**
[DEMO_COMMAND]在 OpenClaw 里调用：{命令}[/DEMO_COMMAND]
[DEMO_RESULT]{输出结果描述}[/DEMO_RESULT]
[OPENCLAW_USAGE]配置文件在 {路径}，填写 {配置项} 即可。[/OPENCLAW_USAGE]

**On-screen Text:**
- 命令：{命令}
- 输出：{结果}

**Visual Design:**
- 背景：终端风格
- 文字：命令输入 + 输出结果
- 高亮：关键参数

**Animation Timing:**
- 0-2s：命令输入打字效果
- 2-5s：输出结果滚动
- 5-7s：配置路径提示

---

### Scene005: 效果
**Time:** 7.0 seconds (210 frames @ 30fps)

**Narration:**
[EFFICIENCY_GAIN]{效率提升，数字化}[/EFFICIENCY_GAIN]
[BEFORE_AFTER]从 {旧方式} 到 {新方式}。[/BEFORE_AFTER]
[WOW_NUMBER]{具体数字效果}[/WOW_NUMBER]

**On-screen Text:**
- 效率提升 {X} 倍
- 错误率降至 {Y}%

**Visual Design:**
- 背景：对比图表
- 左侧：旧方式（灰色）
- 右侧：新方式（亮色）
- 中间：数字放大

**Animation Timing:**
- 0-2s：旧方式展示
- 2-4s：切换到新方式
- 4-7s：数字放大强调

---

## 格式规则清单

| 检查项 | 要求 | 错误示例 |
|--------|------|----------|
| Scene 标题 | `### Scene001: 钩子`（### + SceneXXX + : + 场景名） | `## Scene001` / `Scene001 钩子` |
| Time 字段 | 必须存在 | 缺失 |
| Narration 字段 | 必须存在 | 缺失 |
| On-screen Text 字段 | 必须存在 | 缺失 |
| Visual Design 字段 | 建议存在（不影响校验） | - |
| Animation Timing 字段 | 建议存在（不影响校验） | - |

---

### Scene006/010/012: CTA（固定结尾）
**功能**: 关注引导（固定格式，不可修改）

**Time:** 6.0 seconds (180 frames @ 30fps)

**Narration:**
点赞收藏，关注我，每天一个 OpenClaw Skill。明天见。

**On-screen Text:**
- 👍 点赞
- ⭐ 收藏
- ➕ 关注我
- 每天一个 Skill

**Visual Design:**
- 背景：品牌色渐变 + 光晕
- 中心：三个图标依次弹出（点赞、收藏、关注）
- 底部："每天一个 OpenClaw Skill" 淡入
- 动画：按钮脉冲效果

**Animation Timing:**
- 0-1s：点赞图标弹出
- 1-2s：收藏图标弹出
- 2-3s：关注按钮弹出
- 3-6s：按钮持续脉冲 + 文字淡入

---

## 版本对应场景数

| 版本 | 场景数 | 时长目标 |
|------|--------|----------|
| COMPACT | 6 (Scene001-006) | 30-45s |
| STANDARD | 10 (Scene001-010) | 60-75s |
| EXTENDED | 12 (Scene001-012) | 70-90s |

---

## 常见错误及修正

| 错误 | 原因 | 修正方法 |
|------|------|----------|
| `❌ Scene001 missing tags: HOOK_BENEFIT` | 缺少必需标签 | 在 Narration 中添加 `[HOOK_BENEFIT]...[/HOOK_BENEFIT]` |
| `❌ Scene003: Missing required section '**Narration:**'` | 缺少 Narration 字段 | 添加 `**Narration:**` 及其内容 |
| `❌ Line 10: Scene title format invalid` | Scene 标题格式错误 | 使用 `### Scene001: 钩子` 格式 |
