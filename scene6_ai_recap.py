"""A linear layer, a rank bound and a one-coordinate PCA projection."""
import numpy as np
from manim import (
    Arrow, Create, DashedLine, Dot, FadeIn, FadeOut, GrowArrow, Line, MathTex,
    ReplacementTransform, Scene, UpdateFromAlphaFunc, VGroup, Write,
)
import config as cfg
from grid_view import GridView, point
from layout import CaptionTrack, graph_cards, label, lesson_header, panel


class Scene6_AIRecap(Scene):
    def construct(self):
        chrome=lesson_header(self,cfg.TITLES[5])
        cards=graph_cards()
        grid=GridView()
        self.add(cards,grid)
        p=np.array([1,0])
        q=np.array([-1,1])
        W=cfg.SINGULAR
        out=W@p
        assert np.array_equal(out,W@q)
        def eq(tex,y,color=cfg.INK):
            item=MathTex(tex,font_size=39,color=color).move_to([4.92,y,0])
            if item.width>3.34: item.scale_to_fit_width(3.34)
            return item
        p_dot=Dot(point(p),color=cfg.INK,radius=.10)
        q_dot=Dot(point(q),color=cfg.RESULT,radius=.10)
        p_name=MathTex(r"\mathbf{x}_1",font_size=35).next_to(p_dot,[1,0,0])
        q_name=MathTex(r"\mathbf{x}_2",font_size=35,color=cfg.RESULT).next_to(q_dot,[-1,0,0])
        sensor=label("Sensor readings",27,[4.92,1.64,0],weight="BOLD")
        linear=eq(r"\mathbf{v}=W\mathbf{x}",.55)
        displacement=Arrow(point(p),point(q),buff=.10,stroke_width=5,color=cfg.NULL)
        same=eq(r"W\mathbf{x}_1=W\mathbf{x}_2",-.64)
        line=Line(point([-.75,-1.5]),point([2.05,4.1]),color=cfg.COLUMN)
        image=eq(r"\mathrm{Col}(W)",-1.5,cfg.COLUMN)
        dimensions=MathTex(r"W:\mathbb{R}^{784}\longrightarrow\mathbb{R}^{128}",
                           font_size=57).move_to([-1.92,.65,0])
        rank=eq(r"\mathrm{rank}(W)\le128",.5,cfg.COLUMN)
        bound=MathTex(r"\mathrm{nullity}(W)=784-\mathrm{rank}(W)\ge656",font_size=40,
                      color=cfg.NULL).move_to([-1.92,-.46,0])
        # Symmetric pairs give mean zero and zero cross-covariance; x has the larger variance.
        cloud=np.array([(x,y) for x,d in [(-3,.35),(-2,.65),(-1,1.),(0,.55),(1,1.),(2,.65),(3,.35)]
                        for y in (-d,d)])
        variances,directions=np.linalg.eigh(np.cov(cloud.T))
        assert np.allclose(cloud.mean(axis=0),0) and np.allclose(np.abs(directions[:,-1]),[1,0])
        dots=VGroup(*(Dot(point(v),radius=.085,color=cfg.INK) for v in cloud))
        axis=Line(point([-5,0]),point([5,0]),color=cfg.COLUMN)
        perpendicular=DashedLine(point([-1,-1]),point([-1,1]),color=cfg.NULL)
        pca_name=label("PCA",33,[4.92,1.25,0],weight="BOLD")
        pca_rule=eq(r"(x,y)\mapsto x",.06)
        labels=VGroup(label("Column space",32,[-3.56,.62,0],cfg.COLUMN,"BOLD"),
                      label("Null space",32,[-3.56,-.13,0],cfg.NULL,"BOLD"),
                      label("All possible outputs",30,[1.95,.62,0]),
                      label("Inputs sent to zero",30,[1.95,-.13,0]))
        third=label("Rank + nullity = number of input dimensions",31,[0,-1.07,0],weight="BOLD")
        captions=CaptionTrack(self,cfg.SCENE6)
        for i,(cue,t) in enumerate(zip(cfg.SCENE6,cfg.SCENE6_ACTIONS,strict=True)):
            if i==0:
                self.play(FadeIn(sensor),FadeIn(p_dot),FadeIn(p_name),run_time=t[0])
                self.play(FadeIn(q_dot),FadeIn(q_name),run_time=t[1])
            elif i==1:
                self.play(GrowArrow(displacement),Write(linear),run_time=t[0])
                self.play(UpdateFromAlphaFunc(grid,lambda g,s:g.apply_map((1-s)*np.eye(2)+s*W)),
                          p_dot.animate.move_to(point(out)),q_dot.animate.move_to(point(out)),
                          FadeOut(p_name),FadeOut(q_name),FadeOut(displacement),Write(same),run_time=t[1])
            elif i==2:
                self.play(Create(line),Write(image),run_time=t[0])
                self.bring_to_front(q_dot)
            elif i==3:
                self.play(*(FadeOut(m) for m in (grid,p_dot,q_dot,sensor,linear,same,image,line)),
                          Write(dimensions),run_time=t[0])
                self.play(Write(rank),run_time=t[1])
            elif i==4:
                self.play(Write(bound),run_time=t[0])
            elif i==5:
                new_grid=GridView()
                self.play(FadeOut(dimensions),FadeOut(rank),FadeOut(bound),FadeIn(new_grid),
                          FadeIn(dots),FadeIn(pca_name),Create(axis),Create(perpendicular),run_time=t[0])
                self.play(*(d.animate.move_to(point([x,0])) for d,(x,y) in zip(dots,cloud)),
                          FadeOut(perpendicular),Write(pca_rule),run_time=t[1])
            elif i==6:
                content=[m for m in self.mobjects if m not in chrome and m is not captions.current]
                key=VGroup(panel(12.3,4.05,[0,.36,0],cfg.PANEL),
                           label("Key idea",27,[0,1.79,0],cfg.AXES,"BOLD"))
                self.play(*(FadeOut(m) for m in content),run_time=t[0])
                self.play(FadeIn(key),FadeIn(labels),run_time=t[1])
            else:
                self.play(FadeIn(third),run_time=t[0])
                self.wait(t[1])
            captions.hold(i,cue.seconds-sum(t))
