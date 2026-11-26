"""Join six scene renders with short dissolves; keep the output silent."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


FADE_SECONDS = 0.4


def duration(path: str) -> float:
    raw = subprocess.check_output(
        [
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", path,
        ],
        text=True,
    )
    return float(raw.strip())


def main() -> None:
    if len(sys.argv) < 4:
        raise SystemExit("Usage: concatenate_video.py OUTPUT.mp4 SCENE1.mp4 ... SCENE6.mp4")

    output = Path(sys.argv[1])
    inputs = sys.argv[2:]
    lengths = [duration(path) for path in inputs]
    for path, length in zip(inputs, lengths):
        if length <= FADE_SECONDS:
            raise ValueError(f"Scene is too short for the dissolve: {path}")

    filters = []
    combined_length = lengths[0]
    previous_label = "0:v"
    for index in range(1, len(inputs)):
        label = f"v{index}"
        offset = combined_length - FADE_SECONDS
        filters.append(
            f"[{previous_label}][{index}:v]xfade=transition=fade:"
            f"duration={FADE_SECONDS:.3f}:offset={offset:.6f}[{label}]"
        )
        combined_length += lengths[index] - FADE_SECONDS
        previous_label = label

    command = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "warning"]
    for path in inputs:
        command.extend(["-i", path])
    command.extend([
        "-filter_complex", ";".join(filters),
        "-map", f"[{previous_label}]", "-an",
        "-c:v", "libx264", "-crf", "18", "-preset", "slow", "-r", "30",
        "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(output),
    ])
    subprocess.run(command, check=True)
    print(f"Joined {len(inputs)} scenes: {combined_length:.3f} seconds")


if __name__ == "__main__":
    main()
