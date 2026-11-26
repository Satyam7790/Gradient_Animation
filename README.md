# The Gradient — Finding the Steepest Direction

A six-scene Manim Community Edition animation about the gradient of `f(x,y)=x²+2y²`. The visual story moves from a coordinate grid to a surface, slices and tangent slopes, vector addition, directional-rate exploration, contour geometry, and a split surface/map recap.

The delivered MP4 is silent by design. `docs/narration.md` contains a timed voice-over script; no audio track is represented as completed.

## Project contents

- `main.py` — CLI entry point for the six scene classes.
- `scenes/` — one modular Manim scene per teaching beat.
- `utils/animation_helpers.py` — reusable surfaces, lifted coordinate grids, vertical slice planes, cross-sections, contours, and input-plane vectors.
- `utils/styling.py` — shared visual typography; uses `MathTex` when LaTeX and `dvisvgm` are available, with Unicode formula text as a renderable fallback.
- `scripts/render_all.sh` — low-resolution preview and 1080p30 render workflow.
- `scripts/concatenate_video.py` — joins scenes with short dissolves and keeps the video silent.
- `scripts/verify_math.py` — independently checks derivatives, the gradient, directional maximum, and contour tangent.
- `docs/storyboard.md` and `docs/storyboard.pdf` — six-scene visual plan.
- `docs/narration.md` — timed voice-over script and recording cues.
- `docs/mathematical_verification.md` — derivations and numerical values.
- `docs/credits_and_ai_disclosure.md` — software, AI, and audio disclosure.
- `renders/final/the_gradient.mp4` — final silent animation.

## Requirements

- Python 3.11
- Manim Community Edition 0.19.0
- FFmpeg
- Cairo, Pango, and pkg-config development libraries for Manim's renderer
- ReportLab 4.x for rebuilding the storyboard PDF
- BasicTeX or another TeX Live distribution with `latex` and `dvisvgm` to use MathTex for rendered equations

On macOS, install the system rendering tools and TeX distribution:

```bash
brew install pkg-config cairo pango ffmpeg
brew install --cask basictex
```

BasicTeX's installer may request the macOS administrator password. After installation, open a new terminal or refresh the TeX path:

```bash
eval "$(/usr/libexec/path_helper)"
```

Create a local Python environment and install the project libraries:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Render and review

Render all six low-resolution scenes, join them with dissolves, and inspect the result before making a final render:

```bash
./scripts/render_all.sh preview
```

The final video workflow renders 1920 × 1080 at 30 fps:

```bash
./scripts/render_all.sh final
```

Render one scene while developing:

```bash
.venv/bin/manim -ql main.py HookScene --media_dir renders/previews
```

Available scene names are `HookScene`, `SurfaceScene`, `PartialDerivativesScene`, `GradientRevealScene`, `ContourScene`, and `ConclusionScene`.

Rebuild the storyboard PDF after editing its content in `scripts/build_storyboard_pdf.py`:

```bash
.venv/bin/python scripts/build_storyboard_pdf.py
```

Recheck the worked example:

```bash
.venv/bin/python scripts/verify_math.py
```

## Mathematical convention

The gradient `(2x,4y)` belongs to the two-dimensional input plane. Amber shows that input-plane vector; cyan shows a movement lifted onto the bowl. At `P=(1,1)`, the gradient is `(2,4)`, its magnitude and maximum unit-directional rate are `2√5`, and the unit direction is `(1/√5,2/√5)`.
