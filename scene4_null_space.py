"""Null space, on the shared fixed-scale input/output grid."""
import numpy as np
from manim import (
    Arrow, Circle, Create, DashedLine, Dot, FadeIn, FadeOut, GrowArrow,
    Line, MathTex, Rectangle, ReplacementTransform, RIGHT, Scene, Transform,
    UpdateFromAlphaFunc, VGroup, Write,
)
import config as cfg
from grid_view import GridView, point
from layout import CaptionTrack, label, panel


def formula(tex, y, color=cfg.INK, size=37):
    item = MathTex(tex, font_size=size, color=color).move_to([4.92,y,0])
    if item.width > 3.34:
        item.scale_to_fit_width(3.34)
    return item


def vector(start, end, color):
    return Arrow(point(start),point(end),buff=0,color=color,stroke_width=5)


class Scene4_NullSpace(Scene):
    def construct(self):
        self.camera.background_color=cfg.BACKGROUND
        def rail(height,y):
            return Rectangle(width=14.3,height=height,stroke_width=0,fill_color=cfg.STRIP,
                             fill_opacity=1).move_to([0,y,0])
        title=label(cfg.TITLES[3],33,[0,3.6,0],weight="BOLD").to_edge(-RIGHT,buff=.65)
        self.add(rail(.8,3.6),title,rail(1.5,-3.25))
        chrome=tuple(self.mobjects)
        grid=GridView()
        self.add(panel(9.65,5.52,[-1.92,.38,0],cfg.PANEL),panel(3.7,5.52,[4.92,.38,0],cfg.PANEL),grid)
        B,A,I=cfg.SINGULAR,cfg.FULL_RANK,np.eye(2)
        def deform(start,end):
            return UpdateFromAlphaFunc(grid,lambda g,t:g.apply_map((1-t)*start+t*end))

        zero=np.zeros(2)
        n=np.array([-2,1])
        p=np.array([1,0])
        q=p+n
        out=B@p
        pink,yellow=cfg.NULL,cfg.COLUMN
        B_label=formula(r"B=\begin{bmatrix}1&2\\2&4\end{bmatrix}",1.95)
        A_label=formula(r"A=\begin{bmatrix}2&1\\-1&1\end{bmatrix}",1.95)
        neg=formula(r"-2\begin{bmatrix}1\\2\end{bmatrix}=\begin{bmatrix}-2\\-4\end{bmatrix}",.48,cfg.I_HAT)
        pos=formula(r"+1\begin{bmatrix}2\\4\end{bmatrix}",-.7,cfg.J_HAT)
        cancel=formula(r"B\begin{bmatrix}-2\\1\end{bmatrix}=\mathbf{0}",.0,pink)
        # A magnified output-side walk keeps the full (-2,-4) step visible
        # without changing the shared input viewport.
        inset=panel(2.52,2.55,[1.13,1.63,0],cfg.STRIP)
        inset_title=label("Output steps",20,[1.13,2.62,0])
        home=np.array([1.56,2.29,0])
        away=home+np.array([-.8,-1.6,0])
        backward=Arrow(home,away,buff=0,color=cfg.I_HAT,stroke_width=7)
        forward=Arrow(away,home,buff=0,color=cfg.J_HAT,stroke_width=4)
        n_arrow=VGroup(vector(zero,n,pink))
        n_label=MathTex(r"(-2,1)",font_size=32,color=pink).next_to(point(n),[-1,1,0],buff=.10)
        origin_dot=Dot(point(zero),radius=.10,color=pink)
        n_line=Line(point([-5,2.5]),point([3,-1.5]),color=pink,stroke_width=4)
        multiples=VGroup(vector(zero,2*n,pink),vector(zero,-n,pink),vector(zero,n/2,pink))
        # Transform each point of the input geometry, including the tips, to the same origin.
        def crush(group):
            return group.animate.scale(0,about_point=point(zero))
        first=formula(r"(B\mathbf{x})_1=x+2y",.55)
        second=formula(r"(B\mathbf{x})_2=2(x+2y)",-.25)
        condition=formula(r"x+2y=0",-1.30,pink)
        null_name=formula(r"\mathrm{Null}(B)",-.38,pink)
        image=Line(point([-.75,-1.5]),point([2.05,4.1]),color=yellow,stroke_width=4)
        input1=Dot(point(p),radius=.105,color=cfg.INK)
        input2=Dot(point(q),radius=.105,color=cfg.RESULT)
        move=vector(p,q,pink)
        p_rule=formula(r"B(1,0)^{\mathsf T}=(1,2)^{\mathsf T}",.15)
        q_rule=formula(r"(-1,1)=(1,0)+(-2,1)",-.8,pink)
        same=formula(r"B(-1,1)^{\mathsf T}=(1,2)^{\mathsf T}",-.85,cfg.RESULT)
        fiber=DashedLine(point([-5,3]),point([4,-1.5]),color=cfg.INK,dash_length=.12)
        fiber_dots=VGroup(*(Dot(point(p+k*n),radius=.08,color=cfg.INK) for k in (-1,0,1,2)))
        ring=Circle(radius=.16,color=cfg.RESULT,stroke_width=3).move_to(point(out))
        compare=formula(r"\mathrm{Null}(A)=\{\mathbf{0}\}",.08,pink)
        det1=formula(r"\det(A)=3",-.84)
        det2=formula(r"\det(B)=0",-1.66)
        captions=CaptionTrack(self,cfg.SCENE4)
        for i,(cue,t) in enumerate(zip(cfg.SCENE4,cfg.SCENE4_ACTIONS,strict=True)):
            if i==0:
                self.play(FadeIn(B_label),GrowArrow(n_arrow[0]),run_time=t[0])
                self.play(FadeIn(n_label),run_time=t[1])
            elif i==1:
                self.play(FadeIn(inset),FadeIn(inset_title),GrowArrow(backward),Write(neg),run_time=t[0])
                self.play(GrowArrow(forward),Write(pos),run_time=t[1])
            elif i==2:
                self.play(deform(I,B),crush(n_arrow),FadeOut(n_label),FadeIn(origin_dot),
                          FadeOut(VGroup(inset,inset_title,backward,forward)),
                          ReplacementTransform(VGroup(neg,pos),cancel),run_time=t[0])
            elif i==3:
                self.remove(n_arrow,*n_arrow)
                self.play(deform(B,I),FadeOut(origin_dot),GrowArrow(vector_single:=vector(zero,n,pink)),run_time=t[0])
                self.play(*(GrowArrow(v) for v in multiples),run_time=t[1])
            elif i==4:
                self.play(Create(n_line),run_time=t[0])
                family=VGroup(vector_single,*multiples,n_line)
                self.play(deform(I,B),crush(family),FadeIn(origin_dot),run_time=t[1])
                self.remove(family)
            elif i==5:
                self.play(deform(B,I),FadeOut(origin_dot),FadeOut(cancel),run_time=t[0])
                self.play(Write(first),run_time=t[1])
            elif i==6:
                self.play(Write(second),run_time=t[0])
                self.play(Write(condition),run_time=t[1])
            elif i==7:
                restored=Line(point([-5,2.5]),point([3,-1.5]),color=pink,stroke_width=4)
                self.play(Create(restored),run_time=t[0])
                self.play(FadeOut(first),FadeOut(second),FadeIn(null_name),run_time=t[1])
            elif i==8:
                self.play(FadeIn(input1),run_time=t[0])
                self.play(deform(I,B),crush(restored),input1.animate.move_to(point(out)),
                          Create(image),ReplacementTransform(null_name,p_rule),FadeOut(condition),run_time=t[1])
                self.bring_to_front(input1)
            elif i==9:
                self.play(deform(B,I),FadeOut(image),input1.animate.move_to(point(p)),run_time=t[0])
                self.play(GrowArrow(move),FadeIn(input2),FadeIn(q_rule),run_time=t[1])
            elif i==10:
                self.play(deform(I,B),FadeOut(move),input1.animate.move_to(point(out)),
                          input2.animate.move_to(point(out)),Create(image),run_time=t[0])
                self.play(Create(ring),ReplacementTransform(q_rule,same),run_time=t[1])
            elif i==11:
                self.play(deform(B,I),FadeOut(image),FadeOut(ring),FadeOut(input1),FadeOut(input2),
                          FadeIn(fiber),FadeIn(fiber_dots),run_time=t[0])
                self.play(deform(I,B),fiber.animate.scale(0,about_point=point(out)),
                          *(d.animate.move_to(point(out)) for d in fiber_dots),FadeIn(ring),run_time=t[1])
            elif i==12:
                self.play(deform(B,I),FadeOut(fiber),FadeOut(fiber_dots),FadeOut(ring),
                          FadeOut(p_rule),FadeOut(same),ReplacementTransform(B_label,A_label),run_time=t[0])
                self.play(deform(I,A),FadeIn(origin_dot),Write(compare),run_time=t[1])
            elif i==13:
                self.play(Write(det1),run_time=t[0])
                self.play(Write(det2),run_time=t[1])
            else:
                content=[m for m in self.mobjects if m not in chrome and m is not captions.current]
                key=VGroup(panel(11.7,3.3,[0,.36,0],cfg.PANEL),
                           label("Key idea",27,[0,1.5,0],cfg.AXES,"BOLD"),
                           label("A null direction leaves the output unchanged.",32,[0,.62,0],weight="BOLD"),
                           MathTex(r"B\mathbf n=\mathbf 0\quad\Longrightarrow\quad B(\mathbf x+\mathbf n)=B\mathbf x",
                                   font_size=43,color=pink).move_to([0,-.55,0]))
                self.play(*(FadeOut(m) for m in content),run_time=t[0])
                self.play(FadeIn(key),run_time=t[1])
            captions.hold(i,cue.seconds-sum(t))
