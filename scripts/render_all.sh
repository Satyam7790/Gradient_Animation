#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
MODE="${1:-preview}"

if [[ "$MODE" == "preview" ]]; then
  QUALITY_ARGS=(-ql --fps 15)
  RENDER_SIZE="480p15"
  MEDIA_DIR="$ROOT_DIR/renders/previews"
elif [[ "$MODE" == "final" ]]; then
  # Manim 0.19.0 defaults to 1920x1080 at 60 fps for this preset.
  # Pin pixel dimensions and frame rate for the requested deliverable.
  QUALITY_ARGS=(-qh -r 1920,1080 --fps 30)
  RENDER_SIZE="1080p30"
  MEDIA_DIR="$ROOT_DIR/renders/final"
else
  echo "Usage: $0 [preview|final]" >&2
  exit 2
fi

SCENES=(HookScene SurfaceScene PartialDerivativesScene GradientRevealScene ContourScene ConclusionScene)
for SCENE_NAME in "${SCENES[@]}"; do
  "$ROOT_DIR/.venv/bin/manim" "${QUALITY_ARGS[@]}" \
    --media_dir "$MEDIA_DIR" "$ROOT_DIR/main.py" "$SCENE_NAME"
done

VIDEO_ROOT="$MEDIA_DIR/videos/main/$RENDER_SIZE"
OUTPUT_FILE="$MEDIA_DIR/the_gradient.mp4"
SCENE_FILES=()
for SCENE_NAME in "${SCENES[@]}"; do
  SCENE_FILE="$(find "$VIDEO_ROOT" -type f -name "$SCENE_NAME.mp4" -print -quit)"
  if [[ -z "$SCENE_FILE" ]]; then
    echo "Missing rendered scene: $SCENE_NAME" >&2
    exit 1
  fi
  SCENE_FILES+=("$SCENE_FILE")
done

"$ROOT_DIR/.venv/bin/python" "$ROOT_DIR/scripts/concatenate_video.py" "$OUTPUT_FILE" "${SCENE_FILES[@]}"

ffprobe -v error -show_entries format=duration -show_entries stream=width,height,r_frame_rate \
  -of default=noprint_wrappers=1 "$OUTPUT_FILE"
