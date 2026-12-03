"""Shared typography and panels for the silent lesson."""
import os

from manim import FadeIn, FadeOut, RoundedRectangle, Text, config as manim_config, linear
import config as cfg


def label(text, size, position, color=cfg.INK, weight="NORMAL"):
    return Text(text, font=cfg.FONT, font_size=size, color=color, weight=weight).move_to(position)


def panel(width, height, center, color, radius=.15):
    return RoundedRectangle(width=width, height=height, corner_radius=radius,
                            stroke_width=0, fill_color=color, fill_opacity=1).move_to(center)


class CaptionTrack:
    """Fade into the next cue within the outgoing hold, preserving total frame counts."""
    def __init__(self, scene, cues):
        self.scene = scene
        self.cues = cues
        self.enabled = os.getenv("CLEAN_VIDEO") != "1"
        self.current = None
        if self.enabled:
            self.current = self.make_caption(0)
            scene.add(self.current)

    def make_caption(self, index):
        text = self.cues[index].text
        if len(text) > 52:
            split = min((i for i,c in enumerate(text) if c == " "), key=lambda i: abs(i-len(text)/2))
            text = text[:split] + "\n" + text[split+1:]
        caption = label(text, 30, [0,-3.23,0], weight="MEDIUM").set_z_index(100)
        if caption.width > 13.15:
            caption.scale_to_fit_width(13.15)
        assert caption.height < 1.3
        return caption

    def hold(self, index, seconds):
        if not self.enabled or index + 1 == len(self.cues):
            self.scene.wait(seconds)
            return
        fps = manim_config.frame_rate
        fade = max(1, round(cfg.CAPTION_FADE_SECONDS * fps)) / fps
        self.scene.wait(seconds - fade)
        following = self.make_caption(index + 1)
        self.scene.play(FadeOut(self.current), FadeIn(following), run_time=fade, rate_func=linear)
        following.set_opacity(1)
        self.scene.bring_to_front(following)
        self.current = following


def lesson_header(scene, title_text):
    from manim import Rectangle, RIGHT
    scene.camera.background_color = cfg.BACKGROUND
    def rail(height, y):
        return Rectangle(width=14.3, height=height, stroke_width=0, fill_opacity=1,
                         fill_color=cfg.STRIP).move_to([0,y,0])
    title = label(title_text,33,[0,3.6,0],weight="BOLD").to_edge(-RIGHT,buff=.65)
    scene.add(rail(.8,3.6),title,rail(1.5,-3.25))
    return tuple(scene.mobjects)


def graph_cards():
    from manim import VGroup
    return VGroup(panel(9.65,5.52,[-1.92,.38,0],cfg.PANEL),
                  panel(3.7,5.52,[4.92,.38,0],cfg.PANEL))
