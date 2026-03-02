# Tag Definitions - 标签字段说明

## 标签使用规范
- 所有标签格式: `[TAG_NAME]内容[/TAG_NAME]`
- 标签内容不为空: 至少 2 个汉字或 5 个英文字符
- 一个场景可有多个标签: 按顺序列出即可

## 通用标签

### HOOK_BENEFIT
**功能**: 核心增益点
**内容要求**: 一句话讲核心增益（省时/离线/自动化/隐私/免费等）
**示例**: `[HOOK_BENEFIT]省时又离线，隐私不出本地。[/HOOK_BENEFIT]`

### PAIN_SCENE
**功能**: 痛点场景
**内容要求**: 具体的使用场景描述
**示例**: `[PAIN_SCENE]录音两小时，转文字要花半天。[/PAIN_SCENE]`

### PAIN_COST
**功能**: 痛点后果
**内容要求**: 后果（时间/钱/隐私/失败率四选一至少1个）
**示例**: `[PAIN_COST]不仅贵，还要把数据传给第三方，隐私全没了。[/PAIN_COST]`

### SOLUTION_LINE
**功能**: 方案出场
**内容要求**: 一句话：现在用X就不一样了
**示例**: `[SOLUTION_LINE]现在，有了 n8n-workflows，一切都不一样了。[/SOLUTION_LINE]`

### CORE_PRINCIPLE
**功能**: 核心原理
**内容要求**: 机制点（本地/模型/流程/架构），1句
**示例**: `[CORE_PRINCIPLE]通过 n8n 节点编辑器配置自动化流程，OpenClaw 作为智能触发层。[/CORE_PRINCIPLE]`

### DEMO_COMMAND
**功能**: 演示命令/操作
**内容要求**: 必须出现 1 条可复制命令或操作步骤
**示例**: `[DEMO_COMMAND]在 OpenClaw 里调用：n8n-workflow --trigger todoist-sync[/DEMO_COMMAND]`

### DEMO_RESULT
**功能**: 演示结果
**内容要求**: 产出结果（生成了什么文件/字段/输出）
**示例**: `[DEMO_RESULT]自动同步任务到 Google Calendar，生成日志文件。[/DEMO_RESULT]`

### EFFICIENCY_GAIN
**功能**: 效率提升
**内容要求**: 数字化表达（省多少/快多少/少多少步）
**示例**: `[EFFICIENCY_GAIN]同步速度提升 3 倍，节省 80% 手动操作时间。[/EFFICIENCY_GAIN]`

### REUSE_VALUE
**功能**: 复用价值
**内容要求**: 一句话点明复用/迁移价值
**示例**: `[REUSE_VALUE]同一个工作流模板，换触发器就能复用到其他场景。[/REUSE_VALUE]`

### FIXED_CTA（固定结尾标签）
**功能**: 系列固定结尾（所有视频通用，不可修改）
**固定口播**: 点赞收藏，关注我，每天一个 OpenClaw Skill。明天见。
**固定画面**: 👍 点赞 + ⭐ 收藏 + ➕ 关注按钮 + "每天一个 Skill" + "明天见"
**使用场景**: Scene006 (COMPACT) / Scene010 (STANDARD) / Scene012 (EXTENDED)
**模板组件**: `SceneCTA.template.tsx`
**示例**: 无需使用标签，直接使用固定格式

~~CTA_ACTION~~（已废弃，使用 FIXED_CTA 替代）
~~CTA_KEYWORD~~（已废弃，使用 FIXED_CTA 替代）

## STANDARD 版本专属标签

### SERIES_OPEN
**功能**: 系列固定开头
**内容要求**: 固定句：每天一个 OpenClaw Skill，今天是{工具名}
**示例**: `[SERIES_OPEN]每天一个 OpenClaw Skill，今天是 n8n-workflows。[/SERIES_OPEN]`

### PROMISE
**功能**: 内容承诺
**内容要求**: 本条讲什么（比如"痛点/用法/效果"）
**示例**: `[PROMISE]这条讲清：痛点、怎么用、效果。[/PROMISE]`

### OPENCLAW_USAGE
**功能**: OpenClaw 使用方式
**内容要求**: 在 OpenClaw 里怎么调用/配置
**示例**: `[OPENCLAW_USAGE]在 .claw/skills/n8n-workflow/config.json 配置触发器。[/OPENCLAW_USAGE]`

### BEFORE_AFTER
**功能**: 前后对比
**内容要求**: 旧方式 → 新方式
**示例**: `[BEFORE_AFTER]从手工复制粘贴到自动化同步。[/BEFORE_AFTER]`

### WOW_NUMBER
**功能**: 数字效果
**内容要求**: 必须包含数字（省90%/快3倍/少2步）
**示例**: `[WOW_NUMBER]节省 90% 时间，错误率降为 0。[/WOW_NUMBER]`

### FEATURE_LIST
**功能**: 功能列表
**内容要求**: 列出 3+ 个核心功能
**示例**: `[FEATURE_LIST]支持 HTTP 请求、数据转换、条件触发、定时任务。[/FEATURE_LIST]`

### USE_CASE_LIST
**功能**: 场景举例
**内容要求**: 列出 3+ 个适用场景
**示例**: `[USE_CASE_LIST]任务管理、日程同步、跨服务自动化、定期提醒执行。[/USE_CASE_LIST]`

### VS_TRADITIONAL
**功能**: 对比传统方式
**内容要求**: 相对传统方式/竞品的优势
**示例**: `[VS_TRADITIONAL]传统脚本需要维护，n8n-workflow 可视化配置，零代码。[/VS_TRADITIONAL]`

### CONFIG_STEPS
**功能**: 配置步骤
**内容要求**: 简要配置步骤（2-3步）
**示例**: `[CONFIG_STEPS]1. 复制配置文件到 .claw/skills/ 2. 填写 API 密钥[/CONFIG_STEPS]`

## EXTENDED 版本专属标签

### COMBO_SKILLS
**功能**: 组合使用
**内容要求**: 可与其他 Skill 联动
**示例**: `[COMBO_SKILLS]可与 notification-skill、storage-skill 组合，实现全链路自动化。[/COMBO_SKILLS]`

### REAL_PROJECT
**功能**: 实战案例
**内容要求**: 复杂项目案例描述
**示例**: `[REAL_PROJECT]某团队用 n8n-workflow 构建了 50+ 自动化流程，覆盖 6 个部门。[/REAL_PROJECT]`
