"""Regenerate the recording documents and sidecar subtitles from config.py."""
from pathlib import Path
from config import CLIPS

ROOT = Path(__file__).resolve().parent


def timestamp(seconds):
    hours, remainder = divmod(seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{hours:02}:{minutes:02}:{seconds:02},000"


def export():
    script = ["# Script for recording", "", "Times refer to the full video. Each row matches one on-screen caption.", ""]
    narration = ["# Column Space and Null Space of a Matrix", ""]
    subtitles = []
    offset = 0
    for index, (stem, _, title, cues) in enumerate(CLIPS):
        heading = f"Scene {index} · {title}" if index else title
        header = f"## {heading} · {timestamp(offset)[:8]}–{timestamp(offset + sum(c.seconds for c in cues))[:8]}"
        narration.extend([header, ""])
        script.extend([header, "", "| Start | End | Caption |", "|---|---|---|"])
        local_srt = []
        scene_start = offset
        for number, cue in enumerate(cues, 1):
            end = offset + cue.seconds
            script.append(f"| {timestamp(offset)} | {timestamp(end)} | {cue.text} |")
            subtitles.append(f"{len(subtitles)+1}\n{timestamp(offset)} --> {timestamp(end)}\n{cue.text}\n")
            local_srt.append(f"{number}\n{timestamp(offset-scene_start)} --> {timestamp(end-scene_start)}\n{cue.text}\n")
            narration.extend([cue.text, ""])
            offset = end
        (ROOT / "renders" / f"{stem}.srt").write_text("\n".join(local_srt))
        script.append("")
    for filename, rows in [("script_for_recording.md", script), ("narration.md", narration), ("final_video.srt", subtitles)]:
        (ROOT / filename).write_text("\n".join(rows))


if __name__ == "__main__":
    export()
