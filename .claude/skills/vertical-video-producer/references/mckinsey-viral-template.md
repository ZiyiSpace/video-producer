# McKinsey Viral Video Template Reference
本项目 pacing 以 validate-timeline.py 的 WPM 口径为准；本模板的 chars/minute 仅作参考。
This document details the McKinsey viral video formula used as the foundation for all vertical video production.

## Core Philosophy

The McKinsey viral template follows a proven 10-scene structure that:
- Hooks attention in first 3 seconds
- Identifies and amplifies pain points
- Presents the tool as the only logical solution
- Demonstrates clear value through contrast
- Ends with strong CTA

## Visual Style

### Color Palette

| Color | Hex | Usage |
|-------|-----|-------|
| Background | #0a0a0f | Dark base for all scenes |
| Primary Green | #00ff88 | Success, positive elements |
| Secondary Cyan | #00d4ff | Technology, innovation |
| Highlight Yellow | #FFD700 | Subtitles, key calls-to-action |
| Danger Red | #ff4757 | Pain points, problems |
| Text White | #ffffff | Primary text |
| Text Secondary | #a0a0b0 | Supporting text |
| Surface | #1a1a1f | Cards, panels |

### Typography

```typescript
{
  display: 120px,    // Hero titles
  h1: 72px,         // Main headings
  h2: 56px,         // Section titles
  h3: 42px,         // Subtitles
  body: 28px,       // Body text
  small: 20px,      // Labels
  code: 24px,       // Code/commands
}
```

Fonts:
- Primary: Noto Sans SC (Chinese)
- Monospace: JetBrains Mono (code/commands)

### Animation Style

- **Springs** for organic feel: bouncy, snappy, smooth
- **Interpolation** for controlled fades and slides
- **Timing**: Quick (0.5-1s) for impact, slow (1.5-2s) for emphasis

## 10-Scene Structure Deep Dive

### Scene 001: Opening Hook (5-7s)

**Purpose**: Establish daily series + introduce tool in 3 seconds

**Template Pattern**:
```
"每天解析一个 OpenClaw Skill，今天我们来聊：[简洁的工具定位]。"
```

**Visual Formula**:
- Dark background with subtle particle/gradient animation
- Large "每天一个 OpenClaw Skill" at top (slides down from top)
- Tool name pops in with bounce effect (gradient text)
- Optional: Small icon/emoji related to tool

**Animation Timing**:
- 0-30 frames: "每天一个..." slides in from top
- 30-60 frames: Tool name bounces in (spring animation)
- Remaining: Subtle pulse/glow on tool name

**Example Narration**:
> "每天解析一个 OpenClaw Skill，今天我们来聊：本地语音转文字的终极方案——Whisper。"

---

### Scene 002: Pain Point Strike (5-7s)

**Purpose**: Evoke "yes, that's me!" response with relatable scenario

**Template Pattern**:
```
"你是不是也遇到过：[具体场景]？不仅[痛点1]，还要[痛点2]，[情感后果]。"
```

**Visual Formula**:
- Red accent color introduced
- Large central icon representing the scenario
- Pain point text appears with shake/vibration effect
- Money signs or warning icons float up (representing cost/danger)
- Lock icon broken (privacy breach scenarios)

**Animation Timing**:
- 0-40 frames: Scenario icon appears with shake
- 40-80 frames: Pain point text slides in from sides
- 80-140 frames: Negative elements (💰, 🔓) float up/flash
- Remaining: Final impact text holds

**Example Narration**:
> "你是不是也遇到过：开会录音两小时，转文字要花半天？不仅贵，还要把数据传给第三方，隐私全没了。"

---

### Scene 003: Pain Point Amplification (5-7s)

**Purpose**: Magnify consequences, create emotional urgency

**Template Pattern**:
```
"[数字]%的人都在忍受这个问题，每月花费[金额]，累计浪费[时间]。"
```

**Visual Formula**:
- Split screen or comparison cards
- Left side: Old/bad way (red theme)
- Right side: The dream result (green theme)
- Numbers count up with animation
- Progress bars fill dramatically
- Sad/confused emoji vs happy/relieved emoji

**Animation Timing**:
- 0-30 frames: Comparison container slides in
- 30-90 frames: Numbers count up rapidly
- 90-150 frames: Progress bars fill (ease-out)
- Remaining: Final comparison holds with glow on good side

**Example Narration**:
> "80%的人都在忍受这个问题，每月花费上百元，累计浪费数十小时。"

---

### Scene 004: Solution Introduction (5-7s)

**Purpose**: Tool enters as hero, moment of relief

**Template Pattern**:
```
"现在，有了[工具名]，一切都不一样了。"
```

**Visual Formula**:
- Bright transition (flash/wipe)
- Tool logo/name appears center stage (large, gradient)
- "VS" badge or "SOLUTION" stamp
- Hero particles/bursts emanate from tool name
- Background shifts from dark red to dark green gradient

**Animation Timing**:
- 0-20 frames: Flash/burst effect
- 20-60 frames: Tool name scales up with spring
- 60-120 frames: Particles/bursts expand outward
- Remaining: Tool name glows/pulses

**Example Narration**:
> "现在，有了 Whisper，一切都不一样了。"

---

### Scene 005: Core Advantage (5-7s)

**Purpose**: Single biggest differentiator vs alternatives

**Template Pattern**:
```
"[竞品]需要[痛点]，而[工具名]只需[优势]。"
```

**Visual Formula**:
- Side-by-side comparison
- Left: Competitor (red theme, crossed out)
- Right: Your tool (green theme, checkmark)
- Large "VS" in center
- Feature list with checkmarks/X marks
- Speed comparison (animated progress bars)

**Animation Timing**:
- 0-30 frames: "VS" spins in
- 30-80 frames: Left side (competitor) slides in with X
- 80-130 frames: Right side (your tool) slides in with ✓
- Remaining: Feature list reveals sequentially

**Example Narration**:
> "云服务需要API key按次付费，而Whisper只需一次下载，永久使用。"

---

### Scene 006: Feature Extension / Demo 1 (5-7s)

**Purpose**: First concrete feature demonstration

**Template Pattern**:
```
"一条命令，直接[功能]：[示例命令]。不需要[限制]，[优势]。"
```
### Scene006: 功能延展（Demo1）
**Time:** 6.5 seconds (195 frames @ 30fps)

**Narration:**
[DEMO_COMMAND]一条命令直接转写：whisper meeting.m4a --model medium。[/DEMO_COMMAND]
[DEMO_RESULT]跑完直接生成 txt 和 srt 字幕，不用再手工听写。[/DEMO_RESULT]
[OPENCLAW_ENTRY]在 OpenClaw 里用 whisper-skill 调用，配置文件是 .claw/skills/whisper/config.json。[/OPENCLAW_ENTRY]

**On-screen Text (must match narration 1:1):**
- 一条命令：whisper meeting.m4a --model medium
- 输出：.txt / .srt

**Visual Design:**
- 终端窗口 + 打字机效果 + 进度条 + 输出文件卡片

**Animation Timing (match narration breaks):**
- 0-40f：终端入场
- 40-110f：命令逐字打出
- 110-160f：进度条填充
- 160-195f：输出文件卡片弹出

**Visual Formula**:
- Terminal/command window aesthetic
- Typewriter effect for command
- Progress bar for execution simulation
- File icons transforming (e.g., 📁 → 📄)
- Checkmarks appear as features complete

**Animation Timing**:
- 0-40 frames: Terminal window scales in
- 40-100 frames: Command types out character by character
- 100-150 frames: Progress bar fills
- Remaining: Success state with checkmarks

**Example Narration**:
> "一条命令，直接转写：whisper meeting.m4a --model medium。不需要API key，模型下到本地就是你的。"


---

### Scene 007: Usage Demonstration / Demo 2 (5-7s)

**Purpose**: Second feature showing breadth of capability

**Template Pattern**:
```
"支持[范围1]、[范围2]、[范围3]。还能[扩展功能]，自动[结果]。"
```

**Visual Formula**:
- Card grid or flow layout
- Icons flow in from sides with arrows
- Grid cards flip/rotate to reveal features
- Format tags appear (mp3, wav, etc.)
- Feature icons with labels

**Animation Timing**:
- 0-30 frames: Title slides in
- 30-90 frames: Format tags flow in sequentially
- 90-150 frames: Feature cards flip in (staggered)
- Remaining: All features visible with subtle hover effects

**Example Narration**:
> "支持多种格式：mp3、m4a、wav、flac。还能翻译成英文，识别中文，自动生成字幕文件。"

---

### Scene 008: Effect Showcase / Wow Moment (5-7s)

**Purpose**: Dramatic before/after, tangible results

**Template Pattern**:
```
"从「按次付费」到「一次下载，永久使用」。[工具名]——让[价值]不再有[顾虑]。
[OPENCLAW_REUSE]同一个 Skill 模板，换音频文件就能复用。
[PROMISE_REDEEM]前后对比：省了90%的成本，快了3倍。"
```

**Visual Formula**:
- Bar chart comparison (old vs new)
- Dollar amount counting up (savings)
- Lock icon (security/privacy)
- Trophy or star badge (achievement)
- Confetti/particle celebration

**Animation Timing**:
- 0-40 frames: Chart container slides in
- 40-100 frames: Bars grow (old bar first, then new bar taller)
- 100-160 frames: Dollar amount counts up
- 160-200 frames: Lock/achievement icon pops in
- Remaining: Subtle celebration particles

**Example Narration**:
> "从「按次付费」到「一次下载，永久使用」。Whisper——让语音转文字不再有成本和隐私的顾虑。同一个 whisper-skill，换音频就能复用。前后对比：省了90%的成本，快了3倍。"

---

### Scene 009: Compatibility Scope (5-7s)

**Purpose**: Show ease of adoption / installation

**Template Pattern**:
```
"安装超简单：[安装命令]。第一次运行会[自动行为]，之后[使用自由]。"
```

**Visual Formula**:
- Clean terminal or installation UI
- Command types out
- Progress bar with label ("Downloading model...")
- Success checkmark with "Installation Complete"
- Green color theme throughout

**Animation Timing**:
- 0-30 frames: "Installation" title slides in
- 30-80 frames: Installation command types
- 80-140 frames: Progress bar fills
- 140-180 frames: Success message with checkmark
- Remaining: Completed state holds

**Example Narration**:
> "安装超简单：brew install openai-whisper。第一次运行会自动下载模型，之后想跑多少次都行。"

---

### Scene 010: Ending CTA (5-7s)

**Purpose**: Clear next step + reinforce value

**Template Pattern**:
```
"[核心价值1]、[核心价值2]、[核心价值3]。关注我，带你学习更多[领域]技能！"
```

**Visual Formula**:
- Value tags with checkmarks (✅) appear sequentially
- Each tag bounces in
- Large CTA button with glow effect
- Button pulses/heartbeats
- Logo/brand name at bottom
- Subtitle reinforces action

**Animation Timing**:
- 0-40 frames: First value tag bounces in
- 40-80 frames: Second value tag
- 80-120 frames: Third value tag
- 120-140 frames: CTA button fades in with glow
- 140-170 frames: Subtitle appears
- Remaining: Button pulses, logo fades in

**Example Narration**:
> "本地运行、完全免费、隐私安全。关注我，带你学习更多OpenClaw技能！"

---

## Pacing Guidelines

### Character Count per Minute (Chinese)

- **Minimum**: 120 chars/minute (relaxed, clear)
- **Maximum**: 150 chars/minute (energetic, not rushed)
- **Sweet spot**: 135 chars/minute

### Scene Duration Distribution

| Scene | Min | Max | Preferred |
|-------|-----|-----|-----------|
| 001 | 5s | 7s | 6s |
| 002 | 5s | 7s | 6.5s |
| 003 | 5s | 7s | 6s |
| 004 | 5s | 7s | 5.5s |
| 005 | 5s | 7s | 6s |
| 006 | 5s | 7s | 6.5s |
| 007 | 5s | 7s | 6s |
| 008 | 5s | 7s | 6.5s |
| 009 | 5s | 7s | 6s |
| 010 | 5s | 7s | 6s |

### Total Duration Target

- **Minimum**: 60 seconds (tight, fast-paced)
- **Maximum**: 75 seconds (comfortable, thorough)
- **Sweet spot**: 68 seconds (optimized for retention)

## Visual Design Principles

### 1. Contrast is Key
- Background: Always dark (#0a0a0f)
- Text: Always white/light
- Accents: High saturation (green, cyan, yellow, red)
- Never put light text on light background

### 2. Animation Purpose
Every animation should:
- Draw attention to new information
- Emphasize key points
- Show transformation/change
- Match speech rhythm

Avoid:
- Animations for decoration only
- Continuous movement (distracting)
- Same animation type in consecutive scenes

### 3. Information Hierarchy

**Size = Importance**:
```typescript
display: 120px  // Tool name, hero value
h1: 72px       // Main headlines
h2: 56px       // Section titles
h3: 42px       // Supporting points
body: 28px     // Explanatory text
small: 20px    // Labels, metadata
```

### 4. Color Emotional Mapping

| Emotion | Color | Usage |
|---------|-------|-------|
| Success/Relief | Green (#00ff88) | Solution, positive outcomes |
| Tech/Innovation | Cyan (#00d4ff) | Features, commands |
| Attention | Yellow (#FFD700) | Subtitles, CTAs |
| Pain/Danger | Red (#ff4757) | Problems, costs |
| Neutral/Info | White/Grey | General information |

### 5. Center Alignment Rule

Vertical video = narrow width. Always center-align:
- Headlines and titles
- Icon + text combinations
- Cards and panels
- Buttons and CTAs

Exceptions:
- Side-by-side comparisons (left/right)
- Lists (can be left-aligned with proper padding)

## Audio-Visual Sync Rules

### 1. Animation Timing
- **Text appears**: Within first 0.5s of narration
- **Key emphasis**: Sync animation peak with spoken emphasis
- **Scene transitions**: Anticipate by 0.2-0.3s (start before narrator finishes)

### 2. Subtitle Timing
- **Fade in**: 10-15 frames (0.3-0.5s)
- **Hold**: Full narration duration
- **Fade out**: Not needed (hard cut to next scene)

### 3. Audio End Buffer
- Each scene should end ~0.2s after audio finishes
- This prevents abrupt cuts
- Calculated as: `durationInFrames = (audioDuration + 0.2) * 30`

## Common Patterns to Reuse

### Terminal/Command Window
```tsx
<div style={{
  background: "rgba(18, 18, 22, 0.95)",
  borderRadius: 20,
  border: "1px solid rgba(255,255,255,0.1)",
  boxShadow: "0 0 60px rgba(0, 255, 136, 0.2)",
  padding: "50px 80px",
}}>
  {/* macOS buttons */}
  <div style={{ display: "flex", gap: 12, marginBottom: 35 }}>
    <div style={{ width: 16, height: 16, borderRadius: "50%", background: "#ff5f56" }} />
    <div style={{ width: 16, height: 16, borderRadius: "50%", background: "#ffbd2e" }} />
    <div style={{ width: 16, height: 16, borderRadius: "50%", background: "#27c93f" }} />
  </div>
  {/* Command */}
  <span style={{ color: "#00ff88", fontSize: 24 }}>$</span> {" "}
  <span style={{ color: "#00d4ff", fontSize: 24 }}>{command}</span>
</div>
```

### Comparison Cards (Side by Side)
```tsx
<div style={{ display: "flex", gap: 100, alignItems: "flex-end" }}>
  {/* Left - Bad */}
  <div style={{ textAlign: "center" }}>
    <div style={{ fontSize: 56, color: "#ff4757", marginBottom: 30 }}>Old Way</div>
    <div style={{ width: 120, height: 200, background: "#ff4757", borderRadius: 10 }} />
  </div>
  {/* Right - Good */}
  <div style={{ textAlign: "center" }}>
    <div style={{ fontSize: 56, color: "#00ff88", marginBottom: 30 }}>New Way</div>
    <div style={{ width: 120, height: 200, background: "#00ff88", borderRadius: 10 }} />
  </div>
</div>
```

### Value Tags (Checkmark List)
```tsx
{[
  { text: "本地运行", delay: 10 },
  { text: "完全免费", delay: 40 },
  { text: "隐私安全", delay: 70 },
].map((item) => {
  const { scale, opacity } = tagAnim(item.delay);
  return (
    <div style={{ transform: `scale(${scale})`, opacity, display: "flex", gap: 25 }}>
      <span style={{ fontSize: 80 }}>✅</span>
      <span style={{ fontSize: 72, fontWeight: 900 }}>{item.text}</span>
    </div>
  );
})}
```

### CTA Button with Pulse
```tsx
const buttonScale = 1 + Math.sin((frame - 140) * 0.1) * 0.03;
const buttonGlow = 40 + Math.sin((frame - 140) * 0.08) * 20;

<button style={{
  background: "linear-gradient(135deg, #00ff88, #00d4ff)",
  boxShadow: `0 0 ${buttonGlow}px rgba(0, 255, 136, 0.5)`,
  transform: `scale(${buttonScale})`,
}}>
  👆 关注我
</button>
```

## Quality Checklist

Before final render, verify:

### Content
- [ ] All 10 scenes present
- [ ] Total duration 60-75s
- [ ] Pacing 120-150 chars/min
- [ ] 3-no-delete principle respected

### Visual
- [ ] Each scene has unique design
- [ ] Colors follow McKinsey palette
- [ ] Typography uses correct sizes
- [ ] Animations match speech rhythm

### Technical
- [ ] All audio files present
- [ ] DurationInFrames accurate (±3 frames)
- [ ] Subtitle component used everywhere
- [ ] No console errors in preview

### Polish
- [ ] Smooth scene transitions
- [ ] No abrupt audio cuts
- [ ] Text readable on mobile (min 20px)
- [ ] No visual glitches/jitter

---

## Example Scene Breakdown: Scene006 (Feature Demo)

**Narration**: "一条命令，直接转写：whisper meeting.m4a --model medium。不需要API key，模型下到本地就是你的。"

**Visual Elements**:
1. Terminal window (dark glass effect)
2. Typewriter command: `whisper meeting.m4a --model medium`
3. Progress bar filling
4. File icon transform: 📁 → 📄
5. Two comparison badges:
   - ❌ API Key
   - ✅ 本地模型

**Animation Sequence**:
| Frame | Action | Easing |
|-------|--------|--------|
| 0-30 | Terminal scales in | Spring smooth |
| 30-95 | Command types (2 frames/char) | Linear |
| 95-155 | Progress bar fills | Ease-out expo |
| 155-180 | File transforms | Spring snappy |
| 180-210 | Badge 1 (API Key) bounces in | Spring bouncy |
| 210-240 | Badge 2 (本地模型) bounces in | Spring bouncy |

**Key Code Snippets**:
```tsx
// Typewriter effect
const command = "whisper meeting.m4a --model medium";
const visibleChars = Math.min(
  command.length,
  Math.floor(Math.max(0, frame - 30) / 2)
);

// Progress bar
const progress = interpolate(frame, [100, 150], [0, 100], {
  extrapolateRight: "clamp",
  easing: (t) => t === 1 ? 1 : 1 - Math.pow(2, -10 * t),
});

// Card bounce
const scale = spring({
  frame: frame - 180,
  fps: 30,
  config: { stiffness: 400, damping: 10 },
});
```

---

## Remember

The McKinsey template is a **framework**, not a cage. Adapt these patterns to your tool's unique value, but maintain:
- The 10-scene emotional journey
- The visual consistency
- The pacing discipline
- The audio-visual sync

Violate the pattern only if you have a **compelling reason** and can demonstrate it improves viewer engagement.
