"""Render a silent review pair, package it for QuickTime, and verify caption pixels."""
import argparse
import json
import os
from fractions import Fraction
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory

import numpy as np

from config import CAPTION_FADE_SECONDS, SCENES

ROOT = Path(__file__).resolve().parent


def check_faststart(path):
    with path.open("rb") as stream:
        while header := stream.read(8):
            size, kind = struct.unpack(">I4s", header)
            if kind == b"moov":
                return
            if kind == b"mdat" or size < 8:
                break
            stream.seek(size-8, 1)
    raise ValueError(f"{path}: missing fast-start movie header")


def check_video(path, cues, clean):
    probe = json.loads(subprocess.check_output([
        "ffprobe","-v","error","-show_streams","-show_format","-of","json",str(path)
    ]))
    stream, = probe["streams"]
    fps = Fraction(stream["avg_frame_rate"])
    assert (stream["codec_name"],stream["codec_tag_string"],stream["pix_fmt"]) == ("h264","avc1","yuv420p")
    assert float(probe["format"]["duration"]) == sum(c.seconds for c in cues)
    check_faststart(path)
    frames = int(stream["nb_frames"])
    assert frames == fps * sum(c.seconds for c in cues)
    w,h = stream["width"],stream["height"]
    # Omit the strip boundary. Inside this crop only the caption can produce bright pixels.
    crop_h = h//6
    cmd = ["ffmpeg","-v","error","-i",str(path),"-vf",f"crop={w}:{crop_h}:0:{h-crop_h-4},format=gray",
           "-f","rawvideo","-pix_fmt","gray","-"]
    frame_number = 0
    fade_frames = max(1,round(CAPTION_FADE_SECONDS*fps))
    mids = []
    with subprocess.Popen(cmd,stdout=subprocess.PIPE) as decoder:
        for cue_index,cue in enumerate(cues):
            length = int(cue.seconds*fps)
            first = None
            for local_frame in range(length):
                data = decoder.stdout.read(w*crop_h)
                if len(data) != w*crop_h:
                    raise ValueError(f"Missing frame {frame_number}")
                pixels = np.frombuffer(data,np.uint8)
                bright = pixels > 170
                count = np.count_nonzero(bright)
                if clean:
                    assert pixels.max() < 90, f"Unexpected text in clean frame {frame_number}"
                else:
                    assert np.count_nonzero(pixels > 100) > 200, f"Blank caption at {frame_number}"
                    if local_frame == 0:
                        first = bright
                    # A stable bright glyph mask checks the hold, including the very last frame.
                    if local_frame < length-fade_frames or cue_index == len(cues)-1:
                        assert count > 500 and np.percentile(pixels[bright],90) > 215
                        assert np.count_nonzero(first & bright)/np.count_nonzero(first | bright) > .90
                    if local_frame == length//2:
                        mids.append(int(count))
                frame_number += 1
        assert not decoder.stdout.read(1) and decoder.wait() == 0
    print(f"{path.name}: {frame_number} frames, {stream['profile']} H.264, {stream['pix_fmt']}, "
          f"one video stream, fast-start; midpoint pixels {mids if not clean else 'zero in every frame'}",flush=True)


def render(number, source, scene_class, quality):
    cues = SCENES[number-1]
    stem = source.stem
    with TemporaryDirectory(dir=ROOT/"renders") as tmp:
        staging = Path(tmp)
        for clean in (False,True):
            name = stem + ("_clean" if clean else "")
            env = {**os.environ, "CLEAN_VIDEO":str(int(clean))}
            # A fresh media directory prevents either variant inheriting old partial movies.
            media = staging/name
            subprocess.run([sys.executable,"-m","manim",f"-q{quality}","--disable_caching",
                            "--media_dir",str(media),str(source),scene_class],env=env,check=True)
            rendered, = media.glob(f"videos/**/{scene_class}.mp4")
            output = staging/f"{name}.mp4"
            subprocess.run(["ffmpeg","-v","error","-i",str(rendered),"-map","0:v:0","-an","-sn",
                            "-c:v","libx264","-profile:v","main","-pix_fmt","yuv420p","-tag:v","avc1",
                            "-crf","16","-movflags","+faststart",str(output)],check=True)
            check_video(output,cues,clean)
        for output in staging.glob("*.mp4"):
            output.replace(ROOT/"renders"/output.name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("number",type=int,choices=range(1,7))
    parser.add_argument("source",type=Path)
    parser.add_argument("scene_class")
    parser.add_argument("--quality",choices=("l","h"),default="l")
    args = parser.parse_args()
    render(args.number,args.source.resolve(),args.scene_class,args.quality)
