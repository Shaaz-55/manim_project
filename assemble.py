"""Assemble the verified 1080p segments, preserving every recording timestamp."""
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np

from config import CLIPS, MASTER_FPS, CAPTION_FADE_SECONDS
from render_review import check_video

ROOT = Path(__file__).resolve().parent


def run(*args):
    return subprocess.check_output([str(a) for a in args])


def assemble():
    fps = MASTER_FPS
    clips = [ROOT / "renders" / "1080p" / f"{stem}.mp4" for stem,_,_,_ in CLIPS]
    cues = [cue for _,_,_,group in CLIPS for cue in group]
    boundaries = np.cumsum([sum(c.seconds for c in group) for _,_,_,group in CLIPS])[:-1]
    duration = sum(c.seconds for c in cues)
    fade = max(1,round(fps*CAPTION_FADE_SECONDS))
    with TemporaryDirectory(dir=ROOT/"renders") as folder:
        staging = Path(folder)
        listing = staging/"inputs.txt"
        # Use only repository-controlled relative names.
        listing.write_text("".join(f"file '../1080p/{clip.name}'\n" for clip in clips))
        args = ["ffmpeg","-v","error","-filter_complex_threads","2","-f","concat","-safe","0","-i",listing]
        filters = [f"[0:v]settb=1/{fps},setpts=N[base0]"]
        for i,(clip,boundary) in enumerate(zip(clips[1:],boundaries),1):
            # Blend into the incoming opening frame within the previous cue's hold.
            # This retains the incoming clip's complete duration and exact cue onset.
            still = staging/f"join{i}.png"
            run("ffmpeg","-v","error","-i",clip,"-frames:v","1",still)
            args += ["-loop","1","-framerate",str(fps),"-t",str(fade/fps),"-i",still]
            start = int(boundary)*fps-fade
            filters.append(f"[{i}:v]format=rgba,fade=t=in:s=0:n={fade}:alpha=1,"
                           f"settb=1/{fps},setpts=N+{start}[join{i}]")
            filters.append(f"[base{i-1}][join{i}]overlay=eof_action=pass:repeatlast=0:"
                           f"enable='between(n,{start},{start+fade-1})'[base{i}]")
        movie = staging/"final_video_captions.mp4"
        run(*args,"-filter_complex",";".join(filters),"-map",f"[base{len(boundaries)}]",
            "-an","-sn","-c:v","libx264","-preset","veryfast","-crf","16","-profile:v","main",
            "-pix_fmt","yuv420p","-tag:v","avc1","-movflags","+faststart",movie)
        check_video(movie,cues,False)
        stream = json.loads(run("ffprobe","-v","error","-show_streams","-of","json",movie))["streams"][0]
        assert (stream["width"],stream["height"],stream["avg_frame_rate"]) == (1920,1080,f"{fps}/1")
        timestamps = run("ffprobe","-v","error","-select_streams","v:0","-show_entries",
                         "frame=best_effort_timestamp_time","-of","csv=p=0",movie).decode()
        times = [float(row.split(",")[0]) for row in timestamps.splitlines() if row.strip()]
        assert np.allclose(times,np.arange(duration*fps)/fps,rtol=0,atol=1e-6)
        for boundary in boundaries:
            frames = run("ffmpeg","-v","error","-ss",str(boundary-(fade+1)/fps),"-i",movie,
                         "-frames:v",str(fade+3),"-vf","scale=192:108,format=gray","-f","rawvideo","-")
            views = np.frombuffer(frames,np.uint8).reshape(fade+3,108,192)
            assert all(np.count_nonzero(view[:87]>95)>20 for view in views)
        print(f"All {len(times)} timestamps contiguous. All {len(boundaries)} joins visible.",flush=True)
        movie.replace(ROOT/movie.name)


if __name__=="__main__":
    assemble()
