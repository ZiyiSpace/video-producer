#!/usr/bin/env python3
"""
Check audio file durations using ffprobe.

Usage:
    python audio-duration-check.py [directory]

Arguments:
    directory: Path to directory containing .wav files (default: current directory)

Output:
    Lists each audio file with its duration in seconds.
    Shows total duration for all files.

Requires:
    ffprobe (installed with ffmpeg)
"""

import os
import sys
import subprocess
from pathlib import Path


def get_audio_duration(file_path: str) -> float:
    """Get duration of audio file in seconds using ffprobe."""
    result = subprocess.run(
        [
            "ffprobe",
            "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            file_path
        ],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print(f"⚠️  Error reading {file_path}: {result.stderr}")
        return 0.0

    return float(result.stdout.strip())


def format_duration(seconds: float) -> str:
    """Format duration as MM:SS.ms"""
    minutes = int(seconds // 60)
    secs = seconds % 60
    return f"{minutes:02d}:{secs:05.2f}"


def main():
    # Get directory from command line or use current directory
    if len(sys.argv) > 1:
        directory = sys.argv[1]
    else:
        directory = os.getcwd()

    path = Path(directory)

    if not path.exists():
        print(f"❌ Directory not found: {directory}")
        sys.exit(1)

    # Find all .wav files
    wav_files = sorted(path.glob("*.wav"))

    if not wav_files:
        print(f"❌ No .wav files found in {directory}")
        sys.exit(1)

    print(f"📁 Directory: {directory}")
    print(f"🎵 Found {len(wav_files)} audio files\n")

    # Table header
    print(f"{'File':<20} {'Duration':>12} {'Frames @30fps':>15}")
    print("-" * 50)

    # Check each file
    total_duration = 0.0
    for wav_file in wav_files:
        duration = get_audio_duration(str(wav_file))
        frames = int(duration * 30)

        print(f"{wav_file.name:<20} {format_duration(duration):>12} {frames:>15d}")

        total_duration += duration

    # Total
    print("-" * 50)
    print(f"{'TOTAL':<20} {format_duration(total_duration):>12} {int(total_duration * 30):>15d}")
    print(f"\n📊 Summary:")
    print(f"   Total duration: {total_duration:.2f} seconds ({total_duration/60:.2f} minutes)")
    print(f"   Total frames: {int(total_duration * 30)} @ 30fps")
    print(f"   Target range: 60-75 seconds ({60*30}-{75*30} frames)")

    if total_duration < 60:
        print(f"   ⚠️  Video is shorter than 60 seconds (minimum)")
    elif total_duration > 75:
        print(f"   ⚠️  Video is longer than 75 seconds (maximum)")
    else:
        print(f"   ✅ Video is within target range!")


if __name__ == "__main__":
    main()
