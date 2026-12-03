# Column Space and Null Space

A silent, captioned 6:29 explainer for Linear Algebra and Calculus for AI. Record against `script_for_recording.md` or import `final_video.srt` as a timing reference. The final MP4 already contains visible caption text in the picture.

## Project files

`final_video_captions.mp4` is the 1920×1080, 30 fps H.264 master. Individual 480p15 review clips are in `renders/`. Their 1080p30 counterparts are in `renders/1080p/`. Each individual SRT starts at zero, and the full recording script and SRT use the final timeline.

`config.py` contains the cue text, durations, animation timings, matrices and colors. `layout.py` draws the shared titles, cards and caption transitions. `grid_view.py` clips the transformed grid to a fixed viewport. The intro and six scenes have separate Python files.

## Environment

The local project uses Python 3.13.7, Manim Community 0.22.1, FFmpeg and ffprobe 9.0.2, LaTeX with dvisvgm, and the Avenir Next font. The project virtual environment includes the TeX launchers. Use the following commands in the project folder.

```sh
cd /Users/shaaz/Desktop/maths_ass
source .venv/bin/activate
python -m pip install -r requirements.txt
python recording.py
```

## Render a single preview

```sh
python render_review.py 5 scene5_rank_nullity.py Scene5_RankNullity
python render_review.py 6 scene6_ai_recap.py Scene6_AIRecap
```

## Rebuild every captioned clip and the final movie

```sh
python recording.py
python - <<'PY'
from pathlib import Path
from config import CLIPS
from render_review import render

for quality in ("l", "h"):
    for number, (stem, scene_class, title, cues) in enumerate(CLIPS):
        render(number, Path(stem + ".py").resolve(), scene_class, quality)
PY
python assemble.py
```

The renderer runs Manim at 15 fps for previews and 30 fps for the high-quality pass. FFmpeg writes a single H.264 Main video stream with yuv420p pixels and fast-start metadata. The renderer decodes the caption strip, checks every midpoint, and verifies the final hold. Assembly blends consecutive scenes over four frames within the outgoing hold, checks frame timestamps and join visibility, and validates the assembled caption strip. Rebuild both the documents and the affected clips after a cue edit.
