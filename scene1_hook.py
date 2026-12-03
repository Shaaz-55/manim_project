"""Silent Scene 1. Set CLEAN_VIDEO=1 to omit captions for the clean master."""

import numpy as np
from manim import (
    ApplyMatrix, Create, Dot, FadeIn, FadeOut, Indicate, Line, NumberPlane,
    Rectangle, RoundedRectangle, Scene, Text, VGroup,
)
import config as cfg


from layout import CaptionTrack, label, panel


class Scene1_Hook(Scene):
    def construct(self):
        self.camera.background_color = cfg.BACKGROUND
        title_bg = Rectangle(width=14.3, height=.8, stroke_width=0,
                             fill_opacity=1, fill_color=cfg.STRIP).move_to([0,3.6,0])
        title = label(cfg.TITLES[0], 33, [0,3.6,0], weight="BOLD").to_edge([-1,0,0], buff=.65)
        footer = Rectangle(width=14.3, height=1.5, stroke_width=0, fill_opacity=1,
                           fill_color=cfg.STRIP).move_to([0,-3.25,0])
        self.add(title_bg, title, footer)
        centers = [np.array([x,.45,0]) for x in (-3.4,3.4)]
        grids = []
        for name, center in zip(("Input", "Output"), centers):
            self.add(panel(6.32,5.42,center,cfg.PANEL))
            self.add(label(name,29,center+[-1.95,2.12,0],weight="BOLD"))
            plane = NumberPlane(x_range=(-3,3,1), y_range=(-2,2,1), x_length=5.52, y_length=3.68,
                                axis_config={"stroke_color": cfg.AXES, "stroke_width": 1.8},
                                background_line_style={"stroke_color":cfg.GRID,"stroke_width":1.4},
                                faded_line_ratio=0).move_to(center)
            grids.append(plane)
        self.add(*grids)
        coords = ((1,1), (0,-1), (-2,1))
        samples = [VGroup(*(Dot(g.c2p(*xy), radius=.105, color=c)
                            for xy,c in zip(coords,(cfg.INK,cfg.INK,cfg.NULL)))) for g in grids]
        self.add(*samples)
        # This projection has exactly the same kernel and image as the rank-one lesson matrix.
        projection = cfg.SINGULAR / 5
        left,right = centers
        yellow = Line(right+[-1.288,-2.576,0],right+[1.288,2.576,0],color=cfg.COLUMN,stroke_width=5)
        pink = Line(grids[0].c2p(-3,1.5),grids[0].c2p(3,-1.5),color=cfg.NULL,stroke_width=5)
        column_label = label("Column space",27,right+[1.42,-2.18,0],cfg.COLUMN)
        null_label = label("Null space",27,left+[1.42,-2.18,0],cfg.NULL)
        key = VGroup(panel(11.5,2.5,[0,.4,0],cfg.PANEL),label("Key idea",27,[0,1.12,0],cfg.AXES, "BOLD"),
                     label("Column space",32,[-2.75,.32,0],cfg.COLUMN,"BOLD"),
                     label("Reachable outputs",27,[-2.75,-.32,0]),
                     label("Null space",32,[2.75,.32,0],cfg.NULL,"BOLD"),
                     label("Inputs sent to zero",27,[2.75,-.32,0]))
        diagram = [m for m in self.mobjects if m not in (title_bg,title,footer)]
        captions = CaptionTrack(self, cfg.SCENE1)
        for i,(cue,hold) in enumerate(zip(cfg.SCENE1,cfg.SCENE1_HOLDS)):
            duration = cue.seconds-hold
            if i == 0:
                self.wait(duration)
            elif i == 1:
                self.play(Indicate(samples[0][2],color=cfg.NULL,scale_factor=1.7),run_time=duration)
            elif i == 2:
                moves = [d.animate.move_to(right + np.r_[.92*(projection @ xy),0])
                         for d,xy in zip(samples[1],coords)]
                self.play(ApplyMatrix(projection,grids[1],about_point=right),*moves,run_time=duration)
            elif i == 3:
                self.play(Create(yellow), FadeIn(column_label),run_time=duration)
                self.bring_to_front(samples[1])
            elif i == 4:
                self.play(Create(pink), FadeIn(null_label),run_time=duration)
                self.bring_to_front(samples[0])
            else:
                self.play(*(FadeOut(m) for m in [*diagram,yellow,column_label,pink,null_label]),
                          FadeIn(key),run_time=duration)
            captions.hold(i,hold)
