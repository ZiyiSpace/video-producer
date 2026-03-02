# 12 场扩展版模板 (EXTENDED)

## 版本信息
- [VERSION]=EXTENDED
- [场景数量]=12
- [目标时长]=70-90秒
- [适用范围]=功能复杂（5+个核心功能、6+个适用场景、配置复杂、有组合使用）

## 场景列表

| Scene | 功能 | 必需标签 | 时长建议 |
|-------|------|----------|----------|
| 001-010 | 同 STANDARD 版本 | 同 STANDARD | 同 STANDARD |
| 011 | 组合使用 | COMBO_SKILLS | 5-7s |
| 012 | CTA（固定结尾） | 固定格式，无需标签 | 5-7s |

## Scene001-010
参考 STANDARD 版本（继承所有标签要求）

## 新增场景

### Scene011: 组合使用
**功能**: 展示可与其他 Skill 联动

**必需标签**:
- [COMBO_SKILLS]: 可与其他 Skill 联动的说明

**On-screen Text**: 组合 Skill 列表
**Visual**: Skill 图标连接动画

### Scene011: 组合使用
**功能**: 展示可与其他 Skill 联动

**必需标签**:
- [COMBO_SKILLS]: 可与其他 Skill 联动的说明

**On-screen Text**: 组合 Skill 列表
**Visual**: Skill 图标连接动画

### Scene012: CTA（固定结尾）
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
