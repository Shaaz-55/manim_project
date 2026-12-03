"""Render with manim -ql scene2_recap.py Scene2_Recap."""

import numpy as np
from manim import (
    UpdateFromAlphaFunc, Arrow, Create, Dot, FadeIn, FadeOut, GrowArrow, Indicate, MathTex,
    Matrix, Rectangle, ReplacementTransform, RIGHT, Scene, Transform, VGroup, Write,
)

import config as cfg
from grid_view import GridView, point
from layout import CaptionTrack, label, panel


class Scene2_Recap(Scene):
    def construct(self):
        self.camera.background_color = cfg.BACKGROUND
        title_bg = Rectangle(width=14.3, height=.8, stroke_width=0,
                             fill_color=cfg.STRIP, fill_opacity=1).move_to([0,3.6,0])
        title = label(cfg.TITLES[1],33,[0,3.6,0],weight="BOLD").to_edge(-RIGHT,buff=.65)
        footer = Rectangle(width=14.3,height=1.5,stroke_width=0,fill_color=cfg.STRIP,
                           fill_opacity=1).move_to([0,-3.25,0])
        self.add(title_bg,title,footer)
        chrome = tuple(self.mobjects)
        origin = np.array(cfg.GRID_ORIGIN)
        matrix_center = [4.92,1.13,0]
        self.add(panel(9.65,5.52,[-1.92,.38,0],cfg.PANEL),panel(3.7,5.52,[4.92,.38,0],cfg.PANEL))
        grid = GridView()
        identity = np.eye(2)
        def deform(start, end):
            return UpdateFromAlphaFunc(grid, lambda g,t: g.apply_map((1-t)*start+t*end))

        def arrow(start, end, color):
            return Arrow(point(start),point(end),buff=0,color=color,stroke_width=6,
                         max_tip_length_to_length_ratio=.23,max_stroke_width_to_length_ratio=7)

        def equation(tex, position, color=cfg.INK, size=39):
            return MathTex(tex,font_size=size,color=color).move_to(position)

        e1,e2 = np.eye(2)
        a,b = cfg.FULL_RANK.T
        zero = (0,0)
        green, red = arrow(zero,e1,cfg.I_HAT), arrow(zero,e2,cfg.J_HAT)
        basis = VGroup(equation(r"\hat{\imath}",point(e1)+[.15,-.21,0],cfg.I_HAT,32),
                       equation(r"\hat{\jmath}",point(e2)+[-.22,.12,0],cfg.J_HAT,32))
        matrix = Matrix(cfg.FULL_RANK.tolist(),h_buff=.84,v_buff=.66).scale(.8)
        matrix.set_color(cfg.INK)
        matrix_group = VGroup(equation("A=",matrix_center),matrix).arrange(RIGHT,buff=.16).move_to(matrix_center)
        columns = matrix.get_columns()
        green_rule = equation(r"A\hat{\imath}=(2,-1)^{\mathsf T}",[4.92,-.05,0],cfg.I_HAT)
        red_rule = equation(r"A\hat{\jmath}=(1,1)^{\mathsf T}",[4.92,-.95,0],cfg.J_HAT)
        input_rule = equation(r"\mathbf{x}=(1,1)^{\mathsf T}",[4.92,-.05,0])
        output_rule = equation(r"\mathbf{v}=(3,0)^{\mathsf T}",[4.92,-.95,0])
        input_dot = Dot(point(e1+e2),radius=.08,color=cfg.INK)
        vector_sum = Arrow(point(zero), point(a+b), buff=0, color=cfg.RESULT, stroke_width=cfg.RESULT_STROKE,
                           max_stroke_width_to_length_ratio=8, max_tip_length_to_length_ratio=.22)
        copies = arrow(e1,e1+e2,cfg.J_HAT)
        captions = CaptionTrack(self, cfg.SCENE2)
        for index,(cue,times) in enumerate(zip(cfg.SCENE2,cfg.SCENE2_ACTIONS,strict=True)):
            if index == 0:
                self.play(Create(grid),FadeIn(matrix_group),GrowArrow(green),GrowArrow(red),run_time=times[0])
                self.bring_to_front(green,red)
            elif index == 1:
                self.play(FadeIn(basis[0]),Indicate(green,color=cfg.I_HAT),run_time=times[0])
                self.play(FadeIn(basis[1]),Indicate(red,color=cfg.J_HAT),run_time=times[1])
            elif index == 2:
                self.play(columns[0].animate.set_color(cfg.I_HAT),run_time=times[0])
                self.play(FadeIn(green_rule),run_time=times[1])
            elif index == 3:
                self.play(deform(identity,cfg.FULL_RANK),FadeOut(basis),
                          Transform(green,arrow(zero,a,cfg.I_HAT)),Transform(red,arrow(zero,b,cfg.J_HAT)),
                          columns[1].animate.set_color(cfg.J_HAT),FadeIn(red_rule),run_time=times[0])
            elif index == 4:
                self.play(deform(cfg.FULL_RANK,identity),
                          Transform(green,arrow(zero,e1,cfg.I_HAT)),Transform(red,arrow(zero,e2,cfg.J_HAT)),
                          ReplacementTransform(green_rule,input_rule),FadeOut(red_rule),run_time=times[0])
                self.play(Transform(red.copy(),copies,replace_mobject_with_target_in_scene=True),
                          FadeIn(input_dot),run_time=times[1])
            elif index == 5:
                self.play(deform(identity,cfg.FULL_RANK),FadeOut(copies),
                          Transform(green,arrow(zero,a,cfg.I_HAT)),Transform(red,arrow(zero,b,cfg.J_HAT)),
                          input_dot.animate.move_to(point(a+b)),run_time=times[0])
                shifted = arrow(a,a+b,cfg.J_HAT)
                self.play(Transform(red.copy(),shifted,replace_mobject_with_target_in_scene=True),run_time=times[1])
            elif index == 6:
                result = equation(r"A\mathbf{x}=\mathbf{v}",[4.92,2.32,0],size=35)
                assert title_bg.get_bottom()[1] - result.get_top()[1] > .45
                assert result.get_bottom()[1] - matrix_group.get_top()[1] > .25
                self.play(GrowArrow(vector_sum),FadeIn(output_rule),FadeIn(result),run_time=times[0])
            elif index == 7:
                origin_dot = Dot(origin,color=cfg.INK,radius=.105)
                zero_rule = equation(r"A\mathbf{0}=\mathbf{0}",[4.92,-.55,0])
                self.play(FadeOut(vector_sum),FadeOut(input_dot),FadeOut(shifted),
                          FadeOut(input_rule),FadeOut(output_rule),FadeIn(origin_dot),
                          FadeIn(zero_rule),run_time=times[0])
                self.play(Indicate(origin_dot,color=cfg.INK,scale_factor=1.7),run_time=times[1])
            else:
                key = VGroup(panel(11.5,2.65,[0,.38,0],cfg.PANEL),
                             label("Key idea",27,[0,1.2,0],cfg.AXES,"BOLD"),
                             label("The columns are the transformed basis vectors.",32,[0,.46,0],weight="BOLD"),
                             equation(r"A\mathbf{x}=x_1 A\hat{\imath}+x_2 A\hat{\jmath}",[0,-.35,0]))
                content = [m for m in self.mobjects if m not in chrome and m is not captions.current]
                self.play(*(FadeOut(m) for m in content),run_time=times[0])
                self.play(FadeIn(key[:3]),run_time=times[1])
                self.play(Write(key[3]),run_time=times[2])
            captions.hold(index,cue.seconds-sum(times))
