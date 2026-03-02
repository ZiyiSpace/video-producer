# 场景示例

本文件提供各版本的完整示例，供 AI 参考但不强制照抄。

---

## COMPACT 版本示例（6 场）

### 示例 Skill：simple-copy

**场景数量**: 6
**目标时长**: 35 秒

#### Scene001: 钩子
**Narration**:
```
[HOOK_BENEFIT]一键复制，省时又省力。[/HOOK_BENEFIT]
```

**On-screen Text**:
- 一键复制
- 省时/省力

#### Scene002: 痛点
**Narration**:
```
[PAIN_SCENE]你是不是经常要重复复制粘贴？[/PAIN_SCENE]
[PAIN_COST]浪费时间还容易出错。[/PAIN_COST]
```

#### Scene003: 方案
**Narration**:
```
[SOLUTION_LINE]现在用 simple-copy 就不一样了。[/SOLUTION_LINE]
[CORE_PRINCIPLE]自动识别内容类型，一键复制到目标位置。[/CORE_PRINCIPLE]
```

#### Scene004: 演示
**Narration**:
```
[DEMO_COMMAND]在 OpenClaw 里运行：copy-to target --auto[/DEMO_COMMAND]
[DEMO_RESULT]直接复制到剪贴板，支持文本、图片、链接。[/DEMO_RESULT]
```

#### Scene005: 效果
**Narration**:
```
[EFFICIENCY_GAIN]复制速度提升 5 倍，错误率降为零。[/EFFICIENCY_GAIN]
[REUSE_VALUE]同一个命令，换目标就能复用。[/REUSE_VALUE]
```

#### Scene006: CTA
**Narration**:
```
[CTA_ACTION]评论获取配置模板。[/CTA_ACTION]
[CTA_KEYWORD]评论【复制】发你完整教程[/CTA_KEYWORD]
```

---

## STANDARD 版本示例（10 场）

### 示例 Skill：n8n-workflows

**场景数量**: 10
**目标时长**: 65 秒

#### Scene001: 钩子
**Narration**:
```
[SERIES_OPEN]每天一个 OpenClaw Skill，今天是 n8n-workflows。[/SERIES_OPEN]
[HOOK_BENEFIT]跨服务自动化，任务自动跑。[/HOOK_BENEFIT]
[PROMISE]这条讲清：痛点、怎么用、效果。[/PROMISE]
```

#### Scene002: 痛点
**Narration**:
```
[PAIN_SCENE]Todoist、Google Calendar、邮件提醒，各个服务是孤岛。[/PAIN_SCENE]
[PAIN_COST]每天花 2 小时手工同步，还经常漏掉重要任务。[/PAIN_COST]
```

#### Scene003: 方案
**Narration**:
```
[SOLUTION_LINE]现在有了 n8n-workflows，一切都不一样了。[/SOLUTION_LINE]
[CORE_PRINCIPLE]通过 n8n 可视化节点，配置自动化工作流，OpenClaw 作为智能触发层。[/CORE_PRINCIPLE]
```

#### Scene004: 演示
**Narration**:
```
[DEMO_COMMAND]在 OpenClaw 里调用：n8n-workflow --trigger todoist-sync --calendar google[/DEMO_COMMAND]
[DEMO_RESULT]自动同步任务到日历，生成提醒通知。[/DEMO_RESULT]
[OPENCLAW_USAGE]配置文件在 .claw/skills/n8n-workflow/config.json，填入 API 密钥即可。[/OPENCLAW_USAGE]
```

#### Scene005: 效果
**Narration**:
```
[EFFICIENCY_GAIN]同步时间从 2 小时变成 2 分钟，效率提升 60 倍。[/EFFICIENCY_GAIN]
[BEFORE_AFTER]从手工复制粘贴到自动化同步。[/BEFORE_AFTER]
[WOW_NUMBER]错误率从 15% 降到 0，不再漏任务。[/WOW_NUMBER]
```

#### Scene006: 功能详解
**Narration**:
```
[FEATURE_LIST]支持 HTTP 请求、数据转换、条件触发、定时任务、Webhook 接收、文件监控。[/FEATURE_LIST]
```

#### Scene007: 场景举例
**Narration**:
```
[USE_CASE_LIST]任务管理自动同步、日历提醒自动创建、邮件自动归档、数据自动备份、定期报告生成。[/USE_CASE_LIST]
```

#### Scene008: 对比优势
**Narration**:
```
[VS_TRADITIONAL]传统 Python 脚本需要写代码维护，n8n-workflow 可视化拖拽，零代码配置。[/VS_TRADITIONAL]
```

#### Scene009: 配置说明
**Narration**:
```
[CONFIG_STEPS]第一步：复制配置模板到 .claw/skills/；第二步：填写各服务 API 密钥；第三步：运行 n8n-workflow 即可。[/CONFIG_STEPS]
```

#### Scene010: CTA
**Narration**:
```
[CTA_ACTION]评论获取完整配置模板。[/CTA_ACTION]
[CTA_KEYWORD]评论【n8n】发你 10+ 工作流模板[/CTA_KEYWORD]
```

---

## EXTENDED 版本示例（12 场）

### 示例 Skill：ai-pipeline

**场景数量**: 12
**目标时长**: 80 秒

#### Scene001-010
参考 STANDARD 版本结构，适配 ai-pipeline 的内容。

#### Scene011: 组合使用
**Narration**:
```
[COMBO_SKILLS]可与 transcription-skill 组合实现音频自动转写，与 storage-skill 组合实现结果自动存储，与 notification-skill 组合实现完成通知。[/COMBO_SKILLS]
```

#### Scene012: 实战案例
**Narration**:
```
[REAL_PROJECT]某团队用 ai-pipeline 构建了音频处理流水线：自动上传转写、提取关键词、存储到数据库、发送周报。处理时间从 3 天缩短到 30 分钟。[/REAL_PROJECT]
```

#### Scene013: CTA
**Narration**:
```
[CTA_ACTION]关注我，带你学习更多 OpenClaw 自动化技能。[/CTA_ACTION]
[CTA_KEYWORD]评论【流水线】发你完整架构图[/CTA_KEYWORD]
```
