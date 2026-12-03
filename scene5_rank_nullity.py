"""Rank-nullity revisited on the same two transformations."""
import numpy as np
from manim import Create, Dot, FadeIn, FadeOut, Line, MathTex, Polygon, ReplacementTransform, Scene, UpdateFromAlphaFunc, VGroup, Write
from grid_view import GridView, point
import config as cfg
from layout import CaptionTrack, graph_cards, label, lesson_header, panel


class Scene5_RankNullity(Scene):
    def construct(self):
        chrome=lesson_header(self,cfg.TITLES[4])
        grid=GridView()
        self.add(graph_cards(),grid)
        I,A,B=np.eye(2),cfg.FULL_RANK,cfg.SINGULAR
        def deform(start,end):
            return UpdateFromAlphaFunc(grid,lambda g,t:g.apply_map((1-t)*start+t*end))
        def eq(tex,y,color=cfg.INK):
            item=MathTex(tex,font_size=40,color=color).move_to([4.92,y,0])
            if item.width>3.34: item.scale_to_fit_width(3.34)
            return item
        output=Line(point([-.75,-1.5]),point([2.05,4.1]),color=cfg.COLUMN)
        kernel=Line(point([-5,2.5]),point([3,-1.5]),color=cfg.NULL)
        b=eq(r"B=\begin{bmatrix}1&2\\2&4\end{bmatrix}",1.92)
        a=eq(r"A=\begin{bmatrix}2&1\\-1&1\end{bmatrix}",1.92)
        r=eq(r"\mathrm{rank}(B)=1",.48,cfg.COLUMN)
        n=eq(r"\mathrm{nullity}(B)=1",-.37,cfg.NULL)
        total=eq("1+1=2",-1.38)
        r2=eq(r"\mathrm{rank}(A)=2",.48,cfg.COLUMN)
        n0=eq(r"\mathrm{nullity}(A)=0",-.37,cfg.NULL)
        total2=eq("2+0=2",-1.38)
        plane=Polygon(*(point(v) for v in [(-5,-1.5),(5,-1.5),(5,4.1),(-5,4.1)]),
                      stroke_width=0,fill_color=cfg.COLUMN,fill_opacity=.16)
        origin=Dot(point([0,0]),radius=.13,color=cfg.NULL)
        side=label("Output",24,[-5.85,2.65,0],cfg.INK,"BOLD")
        input_side=label("Input",24,[-5.85,2.65,0],cfg.INK,"BOLD")
        self.add(b)
        captions=CaptionTrack(self,cfg.SCENE5)
        for i,(cue,t) in enumerate(zip(cfg.SCENE5,cfg.SCENE5_ACTIONS,strict=True)):
            if i==0:
                self.play(deform(I,B), FadeIn(side),run_time=t[0])
                self.play(Create(output),Write(r),run_time=t[1])
            elif i==1:
                self.play(FadeOut(output),deform(B,I),ReplacementTransform(side,input_side),run_time=t[0])
                self.play(Create(kernel),Write(n),run_time=t[1])
            elif i==2:
                self.play(Write(total),run_time=t[0])
            elif i==3:
                side=label("Output",24,[-5.85,2.65,0],cfg.INK,"BOLD")
                self.play(FadeOut(kernel),ReplacementTransform(b,a),FadeOut(r),FadeOut(n),
                          FadeOut(total),ReplacementTransform(input_side,side),deform(I,A),FadeIn(plane),run_time=t[0])
                self.play(FadeIn(origin),run_time=t[1])
            elif i==4:
                self.play(Write(r2),Write(n0),Write(total2),run_time=t[0])
            elif i==5:
                rectangular=MathTex(r"\left[\,\mathbf a_1\;\mathbf a_2\;\mathbf a_3\,\right]",
                                    font_size=66,color=cfg.INK).move_to([-1.9,.75,0])
                columns=label("3 input dimensions",34,[-1.9,-.52,0])
                self.play(*(FadeOut(m) for m in [grid,plane,origin,side,a,r2,n0,total2]),FadeIn(rectangular),run_time=t[0])
                self.play(FadeIn(columns),Write(eq(r"\mathbb R^3\to\mathbb R^2",.42)),run_time=t[1])
            else:
                content=[m for m in self.mobjects if m not in chrome and m is not captions.current]
                key=VGroup(panel(12,3.3,[0,.35,0],cfg.PANEL),
                           label("Key idea",27,[0,1.48,0],cfg.AXES,"BOLD"),
                           label("Rank plus nullity counts the input dimensions.",33,[0,.65,0],weight="BOLD"))
                rule=MathTex(r"\underbrace{\dim\mathrm{Col}(A)}_{\mathrm{rank}}",
                             "+",r"\underbrace{\dim\mathrm{Null}(A)}_{\mathrm{nullity}}","=","n",
                             font_size=45).move_to([0,-.55,0])
                rule[0].set_color(cfg.COLUMN); rule[2].set_color(cfg.NULL)
                self.play(*(FadeOut(m) for m in content),run_time=t[0])
                self.play(FadeIn(key),Write(rule),run_time=t[1])
            captions.hold(i,cue.seconds-sum(t))
