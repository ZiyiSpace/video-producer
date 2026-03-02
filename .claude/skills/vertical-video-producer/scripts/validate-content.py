#!/usr/bin/env python3
import re
import sys
from pathlib import Path

# Version detection
VERSION_PATTERN = r"\[VERSION\]\s*=\s*(COMPACT|STANDARD|EXTENDED)"

# Format validation patterns
SCENE_TITLE_PATTERN = r"^###\s*Scene(\d+):\s*\S+.*$"
REQUIRED_SECTIONS = ["**Time:**", "**Narration:**", "**On-screen Text:**"]

# Simplified BANNED_WORDS
BANNED_WORDS = [
    "终极", "唯一", "吊打", "百分百", "100%", "包过", "永久无敌",
    "私信我", "加微信", "VX", "v信"
]

STYLE_SET_PATTERN = r"\[STYLE_SET\]\s*=\s*([ABC])"
DIGIT_PATTERN = r"\d+(?:\.\d+)?%?"

HOOK_KEYWORDS = ["省", "快", "免费", "离线", "隐私", "自动"]
CMD_HINTS = ["--", "pip", "npm", "brew", "python", "npx", "curl", "git", "conda"]
RESULT_HINTS = [".txt", ".srt", ".json", ".md", ".csv", ".pdf", "字幕", "文件", "输出", "生成", "结果", "报告"]

# Version-specific required tags
# 注意：固定结尾场景（006/010/012）不需要标签检查
VERSION_RULES = {
    "COMPACT": {
        "001": ["HOOK_BENEFIT"],
        "002": ["PAIN_SCENE", "PAIN_COST"],
        "003": ["SOLUTION_LINE", "CORE_PRINCIPLE"],
        "004": ["DEMO_COMMAND", "DEMO_RESULT"],
        "005": ["EFFICIENCY_GAIN", "REUSE_VALUE"],
        # Scene006 是固定结尾，不需要标签检查
    },
    "STANDARD": {
        "001": ["HOOK_BENEFIT", "SERIES_OPEN", "PROMISE"],
        "002": ["PAIN_SCENE", "PAIN_COST"],
        "003": ["SOLUTION_LINE", "CORE_PRINCIPLE"],
        "004": ["DEMO_COMMAND", "DEMO_RESULT", "OPENCLAW_USAGE"],
        "005": ["EFFICIENCY_GAIN", "BEFORE_AFTER", "WOW_NUMBER"],
        "006": ["FEATURE_LIST"],
        "007": ["USE_CASE_LIST"],
        "008": ["VS_TRADITIONAL"],
        "009": ["CONFIG_STEPS"],
        # Scene010 是固定结尾，不需要标签检查
    },
    "EXTENDED": {
        # Inherits all STANDARD rules
        "001": ["HOOK_BENEFIT", "SERIES_OPEN", "PROMISE"],
        "002": ["PAIN_SCENE", "PAIN_COST"],
        "003": ["SOLUTION_LINE", "CORE_PRINCIPLE"],
        "004": ["DEMO_COMMAND", "DEMO_RESULT", "OPENCLAW_USAGE"],
        "005": ["EFFICIENCY_GAIN", "BEFORE_AFTER", "WOW_NUMBER"],
        "006": ["FEATURE_LIST"],
        "007": ["USE_CASE_LIST"],
        "008": ["VS_TRADITIONAL"],
        "009": ["CONFIG_STEPS"],
        "010": ["COMBO_SKILLS"],
        "011": ["REAL_PROJECT"],
        # Scene012 是固定结尾，不需要标签检查
    },
}


def extract_version(md: str) -> str:
    """Extract VERSION from timeline.md, default to STANDARD"""
    m = re.search(VERSION_PATTERN, md)
    return m.group(1) if m else "STANDARD"


def find_scene_blocks(md: str):
    parts = re.split(r"\n###\s*Scene0?(\d{2,3})\b", md)
    blocks = {}
    for i in range(1, len(parts), 2):
        scene_no = parts[i].zfill(3)
        block = parts[i + 1]
        blocks[scene_no] = block
    return blocks


def tag_contents(block: str, tag: str):
    matches = re.findall(rf"\[{tag}\](.+?)\[/({tag})?\]", block, flags=re.S)
    return [m[0].strip() for m in matches]


def has_tag(block: str, tag: str) -> bool:
    return len(tag_contents(block, tag)) > 0


def contains_digit(s: str) -> bool:
    return bool(re.search(DIGIT_PATTERN, s))


def validate_scene_title(line: str, line_no: int) -> tuple[bool, str]:
    """
    Validate scene title format: ### Scene001: 场景名称
    Returns (is_valid, error_message)
    """
    if not re.match(SCENE_TITLE_PATTERN, line.strip()):
        return False, f"Line {line_no}: Scene title format invalid. Expected: ### Scene001: 场景名称, Got: {line.strip()}"
    return True, ""


def validate_scene_block(content: str, scene_no: str) -> list[str]:
    """
    Validate that a scene block has all required sections.
    Returns list of error messages (empty if valid)
    """
    errors = []

    for section in REQUIRED_SECTIONS:
        if section not in content:
            errors.append(f"Scene{scene_no}: Missing required section '{section}'")

    return errors


def validate_format_structure(md: str) -> tuple[bool, list[str]]:
    """
    Overall format structure validation.
    Returns (is_valid, list_of_error_messages)
    """
    errors = []
    lines = md.split('\n')
    scene_blocks = {}
    current_scene = None
    current_content = []

    # Parse scene blocks
    for i, line in enumerate(lines, 1):
        if re.match(r"^###\s*Scene\d+:", line):
            # Validate scene title format
            is_valid, error_msg = validate_scene_title(line, i)
            if not is_valid:
                errors.append(error_msg)

            # Save previous scene if exists
            if current_scene is not None:
                scene_blocks[current_scene] = '\n'.join(current_content)

            # Start new scene
            m = re.match(r"^###\s*Scene(\d+):", line)
            current_scene = m.group(1).zfill(3)
            current_content = []
        elif current_scene is not None:
            current_content.append(line)

    # Don't forget last scene
    if current_scene is not None:
        scene_blocks[current_scene] = '\n'.join(current_content)

    # Validate each scene block has required sections
    for scene_no, content in scene_blocks.items():
        block_errors = validate_scene_block(content, scene_no)
        errors.extend(block_errors)

    return len(errors) == 0, errors


def validate_fixed_ending(blocks: dict, version: str) -> tuple[bool, str]:
    """
    验证固定结尾场景的格式
    固定结尾不需要标签，只需要检查 Narration 是否为固定文本
    """
    fixed_scenes = {
        "COMPACT": "006",
        "STANDARD": "010",
        "EXTENDED": "012",
    }

    cta_scene = fixed_scenes.get(version)
    if not cta_scene or cta_scene not in blocks:
        return True, ""  # 如果场景不存在，由其他检查处理

    block = blocks[cta_scene]

    # 检查 Narration 是否包含固定结尾文本
    required_phrases = ["点赞收藏", "关注我", "每天一个 OpenClaw Skill", "明天见"]
    narration_match = re.search(r'\*\*Narration:\*\*\s*(.+?)(?=\n\*\*|\n###|$)', block, re.DOTALL)

    if not narration_match:
        return False, f"Scene{cta_scene}: Missing Narration section"

    narration = narration_match.group(1).strip()
    missing_phrases = [p for p in required_phrases if p not in narration]

    if missing_phrases:
        return False, f"Scene{cta_scene}: 固定结尾必须包含: {', '.join(missing_phrases)}"

    return True, ""


def main():
    if len(sys.argv) < 2:
        print("Usage: python validate-content.py path/to/timeline.md")
        sys.exit(2)

    p = Path(sys.argv[1])
    md = p.read_text(encoding="utf-8")

    ok = True

    # Extract version for rule selection
    version = extract_version(md)
    print(f"📋 Version: {version}")

    # 0) Format structure validation (NEW: catch format errors early)
    format_ok, format_errors = validate_format_structure(md)
    if not format_ok:
        ok = False
        print("❌ Format validation failed:")
        for err in format_errors:
            print(f"   {err}")
    else:
        print("✅ Format structure OK")

    # Get version-specific rules
    required_tags = VERSION_RULES.get(version, VERSION_RULES["STANDARD"])

    # 1) STYLE_SET (optional, not required for COMPACT)
    m = re.search(STYLE_SET_PATTERN, md)
    if m:
        print(f"✅ STYLE_SET = {m.group(1)}")

    # 2) banned words
    hit = [w for w in BANNED_WORDS if w in md]
    if hit:
        ok = False
        print("❌ BANNED_WORDS hit:", ", ".join(hit))
    else:
        print("✅ No banned words")

    blocks = find_scene_blocks(md)

    # 2.5) 固定结尾验证
    fixed_ok, fixed_msg = validate_fixed_ending(blocks, version)
    if not fixed_ok:
        ok = False
        print(f"❌ {fixed_msg}")
    else:
        print(f"✅ Fixed ending format OK")

    # 3) required tags per scene (version-specific)
    for scene_no, tags_needed in required_tags.items():
        if scene_no not in blocks:
            ok = False
            print(f"❌ Missing Scene{scene_no} block")
            continue

        missing = [t for t in tags_needed if not has_tag(blocks[scene_no], t)]
        if missing:
            ok = False
            print(f"❌ Scene{scene_no} missing tags: {', '.join(missing)}")
        else:
            print(f"✅ Scene{scene_no} tags OK")

    # 4) Additional checks for STANDARD/EXTENDED versions
    if version in ["STANDARD", "EXTENDED"]:
        # 4.1 Scene001 fixed opening
        if "001" in blocks:
            so = " ".join(tag_contents(blocks["001"], "SERIES_OPEN"))
            if not re.search(r"每天一个\s*OpenClaw\s*Skill，今天是", so):
                ok = False
                print("❌ Scene001 [SERIES_OPEN] must include: 每天一个 OpenClaw Skill，今天是{工具名}")
            else:
                print("✅ Scene001 SERIES_OPEN OK")

        # 4.2 Scene001 hook keyword
        if "001" in blocks:
            hb = " ".join(tag_contents(blocks["001"], "HOOK_BENEFIT"))
            if not any(k in hb for k in HOOK_KEYWORDS):
                ok = False
                print("❌ Scene001 [HOOK_BENEFIT] too weak: must include one of", HOOK_KEYWORDS)
            else:
                print("✅ Scene001 HOOK_BENEFIT contains benefit keyword")

        # 4.3 Scene005 wow number (STANDARD/EXTENDED)
        if "005" in blocks:
            wn = " ".join(tag_contents(blocks["005"], "WOW_NUMBER"))
            if not contains_digit(wn):
                ok = False
                print("❌ Scene005 [WOW_NUMBER] must contain digits (e.g. 省90%, 快3倍, 少2步)")
            else:
                print("✅ Scene005 WOW_NUMBER contains digits")

        # 4.4 total numeric anchors >= 3
        digits = re.findall(DIGIT_PATTERN, md)
        if len(digits) < 3:
            ok = False
            print(f"❌ Total numeric anchors < 3 (found {len(digits)})")
        else:
            print(f"✅ Numeric anchors OK (found {len(digits)})")

        # 4.5 Scene004 command looks like command + result concrete
        if "004" in blocks:
            cmd = " ".join(tag_contents(blocks["004"], "DEMO_COMMAND"))
            if not any(h in cmd for h in CMD_HINTS):
                ok = False
                print("❌ Scene004 [DEMO_COMMAND] doesn't look like a command. Need one of:", CMD_HINTS)
            else:
                print("✅ Scene004 DEMO_COMMAND looks like a command")

            res = " ".join(tag_contents(blocks["004"], "DEMO_RESULT"))
            if not any(h in res for h in RESULT_HINTS):
                ok = False
                print("❌ Scene004 [DEMO_RESULT] too vague. Must mention concrete output (e.g. .srt/.txt/字幕/文件/生成)")
            else:
                print("✅ Scene004 DEMO_RESULT mentions concrete output")

    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
