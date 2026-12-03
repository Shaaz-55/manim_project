"""Silent Scene 3. CLEAN_VIDEO=1 omits the caption text."""
import numpy as np
from manim import (
    Arrow, Circle, Create, Cross, Dot, FadeIn, FadeOut, GrowArrow, Line, MathTex,
    Polygon, Rectangle, ReplacementTransform, RIGHT, Scene, Transform,
    UpdateFromAlphaFunc, VGroup, Write,
)
import config as cfg
from grid_view import GridView, point
from layout import CaptionTrack, label, panel


def eq(tex, y, color=cfg.INK, x=4.92, size=40):
    return MathTex(tex,font_size=size,color=color).move_to([x,y,0])


def matrix_label(symbol, matrix):
    a,b,c,d = matrix.flatten()
    return eq(rf"{symbol}=\begin{{bmatrix}}{a}&{b}\\{c}&{d}\end{{bmatrix}}",1.75)


def arrow(start,end,color):
    return Arrow(point(start),point(end),buff=0,color=color,stroke_width=5,
                 max_tip_length_to_length_ratio=.23)


class Scene3_ColumnSpace(Scene):
    def construct(self):
        self.camera.background_color = cfg.BACKGROUND
        def rail(y,height):
            return Rectangle(width=14.3,height=height,stroke_width=0,fill_opacity=1,
                             fill_color=cfg.STRIP).move_to([0,y,0])
        title = label(cfg.TITLES[2],33,[0,3.6,0],weight="BOLD").to_edge(-RIGHT,buff=.65)
        self.add(rail(3.6,.8),title,rail(-3.25,1.5))
        chrome = tuple(self.mobjects)
        self.add(panel(9.65,5.52,[-1.92,.38,0],cfg.PANEL),panel(3.7,5.52,[4.92,.38,0],cfg.PANEL))
        grid = GridView()
        self.add(grid)
        A, B, Z, I = cfg.FULL_RANK,cfg.SINGULAR,cfg.ZERO,np.eye(2)
        def deform(start,end):
            return UpdateFromAlphaFunc(grid,lambda g,t:g.apply_map((1-t)*start+t*end))
        green,red = cfg.I_HAT,cfg.J_HAT
        first,second = A.T
        u,v = I.T
        zero=np.zeros(2)
        ga,ra = arrow(zero,u,green),arrow(zero,v,red)
        self.add(ra,ga)
        mat=matrix_label("A",A)
        mat_b=matrix_label("B",B)
        target = Circle(radius=.13,stroke_color=cfg.INK,stroke_width=3).move_to(point((0,2)))
        joint=-2/3*first
        leg1,leg2=arrow(zero,joint,green),arrow(joint,[0,2],red)
        coeff1=eq(r"-\tfrac{2}{3}\,\mathbf a_1",.36,green)
        coeff2=eq(r"+\tfrac{4}{3}\,\mathbf a_2",-.55,red)
        # Both target walks use literal scalar multiples of the displayed columns.
        next_target=np.array([3.,1.])
        next_joint=np.linalg.solve(A,next_target)[0]*first
        assert np.allclose(joint+4/3*second,[0,2])
        plane_wash=Polygon(*(point(q) for q in [(-5,-1.5),(5,-1.5),(5,4.1),(-5,4.1)]),
                           stroke_width=0,fill_color=cfg.COLUMN,fill_opacity=.14)
        # Draw the wash over the panel but below the arrows.
        col_a=eq(r"\mathrm{Col}(A)=\mathbb{R}^2",.22,cfg.COLUMN)
        rank_a=eq(r"\mathrm{rank}(A)=2",-.72)
        det_a=eq(r"\det(A)=3",-1.57)
        det_b=eq(r"\det(B)=0",.3)
        rank_b=eq(r"\mathrm{rank}(B)=1",-1.42)
        col_b=eq(r"y=2x",-.58,cfg.COLUMN)
        image_line=Line(point([-.75,-1.5]),point([2.05,4.1]),color=cfg.COLUMN,stroke_width=5)
        marker=Dot(point([.75,1.5]),color=cfg.COLUMN)
        miss=Cross(stroke_color=cfg.INK,stroke_width=4).scale(.105).move_to(point([1.5,1.5]))
        cell_corners=np.array([[0,0],[.5,0],[.5,.5],[0,.5],[0,0]])
        cell=Polygon(*(point(q) for q in cell_corners[:-1]),
                     color=cfg.INK,stroke_width=2,fill_opacity=.16)
        origin_dot=Dot(point(zero),radius=.105,color=cfg.COLUMN)
        captions=CaptionTrack(self,cfg.SCENE3)
        for i,(cue,t) in enumerate(zip(cfg.SCENE3,cfg.SCENE3_ACTIONS,strict=True)):
            if i==0:
                self.play(deform(I,A),Transform(ga,arrow(zero,first,green)),
                          Transform(ra,arrow(zero,second,red)),FadeIn(mat),run_time=t[0])
                self.play(Create(target),run_time=t[1])
            elif i==1:
                self.play(ga.animate.set_opacity(.22),ra.animate.set_opacity(.22),
                          GrowArrow(leg1),FadeIn(coeff1),run_time=t[0])
                self.play(GrowArrow(leg2),FadeIn(coeff2),run_time=t[1])
            elif i==2:
                self.play(Transform(leg1,arrow(zero,next_joint,green)),
                          Transform(leg2,arrow(next_joint,next_target,red)),
                          target.animate.move_to(point(next_target)),
                          FadeOut(coeff1),FadeOut(coeff2),run_time=t[0])
            elif i==3:
                self.play(FadeIn(plane_wash),FadeOut(target),FadeOut(leg1),FadeOut(leg2),
                          ga.animate.set_opacity(1),ra.animate.set_opacity(1),run_time=t[0])
                self.bring_to_front(ra,ga)
                self.play(Write(col_a),run_time=t[1])
            elif i==4:
                self.play(Write(rank_a),run_time=t[0])
            elif i==5:
                self.play(Write(det_a),run_time=t[0])
            elif i==6:
                self.play(FadeOut(plane_wash),FadeOut(col_a),FadeOut(rank_a),FadeOut(det_a),
                          ReplacementTransform(mat,mat_b),run_time=t[0])
                self.play(deform(A,I),Transform(ga,arrow(zero,u,green)),Transform(ra,arrow(zero,v,red)),
                          Create(cell),FadeIn(det_b),run_time=t[1])
            elif i==7:
                def cell_map(m,tau):
                    M=(1-tau)*I+tau*B
                    # All four vertices follow the same map as the moving grid.
                    m.set_points_as_corners([point(M @ q) for q in cell_corners])
                self.play(deform(I,B),UpdateFromAlphaFunc(cell,cell_map),
                          Transform(ra,arrow(zero,B[:,1],red)),Transform(ga,arrow(zero,B[:,0],green)),
                          run_time=t[0])
                self.play(FadeOut(cell),Create(image_line),run_time=t[1])
                self.bring_to_front(ra,ga)
            elif i==8:
                self.play(FadeIn(miss),FadeIn(marker),run_time=t[0])
                self.play(marker.animate.move_to(point([1.62,3.24])),run_time=t[1])
            elif i==9:
                self.play(Write(col_b),run_time=t[0])
                self.play(Write(rank_b),run_time=t[1])
            elif i==10:
                self.play(*(FadeOut(m) for m in (miss,marker,image_line,ga,ra,det_b,col_b,rank_b)),
                          ReplacementTransform(mat_b,matrix_label("O",Z)),deform(B,I),run_time=t[0])
                self.play(deform(I,Z),FadeIn(origin_dot),Write(eq(r"\mathrm{rank}(O)=0",-.4)),run_time=t[1])
            else:
                content=[m for m in self.mobjects if m not in chrome and m is not captions.current]
                card=VGroup(panel(11.7,3.65,[0,.36,0],cfg.PANEL),
                            label("Key idea",27,[0,1.72,0],cfg.AXES,"BOLD"))
                symbols=VGroup(eq(r"\mathrm{Col}(A)=\mathrm{span}\{\mathbf a_1,\ldots,\mathbf a_n\}",.54,cfg.COLUMN,x=0),
                               eq(r"\mathrm{rank}(A)=\dim\mathrm{Col}(A)",-.63,x=0))
                self.play(*(FadeOut(m) for m in content),run_time=t[0])
                self.play(FadeIn(card),Write(symbols[0]),run_time=t[1])
                self.play(Write(symbols[1]),run_time=t[2])
            captions.hold(i,cue.seconds-sum(t))
