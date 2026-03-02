# Vertical Video Producer

一个用于 Claude Code 的技能，可以自动为你的项目生成竖版短视频（9:16）。

## 功能特点

- 🔍 **Phase 1**: 自动挖掘项目信息
- 📝 **Phase 2**: 生成 3 种风格的剧本（功能派/场景派/效率派）
- 🎙️ **Phase 3**: 使用 edge-tts 生成音频
- 🎬 **Phase 4**: 使用 Remotion 渲染最终视频

## 安装

### 1. 克隆到你的项目

```bash
# 将 .claude 目录复制到你的项目根目录
cp -r .claude /path/to/your/project/
```

### 2. 安装依赖

```bash
# Python 依赖（用于音频生成）
pip install edge-tts

# Node.js 依赖（用于视频渲染）
# 当你第一次运行技能时会自动安装 Remotion 依赖
```

## 使用方法

在 Claude Code 中调用：

```
/vertical-video-producer <Skill名称> <GitHub仓库URL或本地路径>
```

### 示例

**第一次调用（生成剧本）：**
```
/vertical-video-producer my-skill https://github.com/user/my-skill
```

**第二次调用（生成视频）：**
```
/vertical-video-producer my-skill SELECT=A
```
（A/B/C 对应三种剧本风格）

## 输出结构

```
{Skill名称}/
├── 02-timeline-script/
│   ├── versions/           # 多风格剧本
│   └── timeline.md         # 锁定的剧本
├── 03-production/
│   ├── generate-audio.py
│   └── taska-audio/        # 生成的音频
└── 04-composition/
    ├── remotion/           # Remotion 项目
    └── output/             # 最终视频
```

## 要求

- Claude Code CLI
- Python 3.7+
- Node.js 16+
- edge-tts

## License

MIT
