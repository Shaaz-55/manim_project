"""Ten-second title and contents."""
from manim import FadeIn, FadeOut, LEFT, Scene, VGroup
import config as cfg
from layout import CaptionTrack, label, lesson_header, panel


class Intro(Scene):
    def construct(self):
        lesson_header(self, "Linear algebra")
        opening = VGroup(
            label("Column Space and Null Space",55,[0,1.35,0],weight="BOLD"),
            label("A geometric view of linear transformations",33,[0,.48,0]),
            label("Shaaz, Newton School of Technology",26,[0,-.71,0],cfg.AXES),
            label("Linear Algebra and Calculus for AI",26,[0,-1.30,0],cfg.AXES))
        self.add(opening)
        captions=CaptionTrack(self,cfg.INTRO)
        captions.hold(0,cfg.INTRO[0].seconds)
        heading=label("What we will cover",39,[0,0,0],weight="BOLD").move_to([-5.3,2.03,0],aligned_edge=LEFT)
        card=panel(12.1,4.95,[0,.37,0],cfg.PANEL)
        times=cfg.INTRO_AGENDA_ACTIONS
        self.play(FadeOut(opening),FadeIn(card),FadeIn(heading),run_time=times[0])
        entries=(("Column space: where outputs can land",cfg.COLUMN),
                 ("Null space: which inputs vanish",cfg.NULL),
                 ("Rank and nullity: how they fit together",cfg.INK),
                 ("Why it matters for AI",cfg.INK))
        for i,((text,color),duration) in enumerate(zip(entries,times[1:]),1):
            row=label(f"{i}.   {text}",32,[0,0,0],color)
            row.move_to([-5.3,1.92-.82*i,0],aligned_edge=LEFT)
            self.play(FadeIn(row),run_time=duration)
        captions.hold(1,cfg.INTRO[1].seconds-sum(times))
