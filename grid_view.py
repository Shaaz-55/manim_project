"""A fixed-scale view of a finite NumberPlane, clipped at the panel edges."""
import numpy as np
from manim import Line, NumberPlane, VGroup
import config as cfg


def point(xy):
    return np.array(cfg.GRID_ORIGIN) + cfg.GRID_UNIT * np.r_[xy, 0.]


class GridView(VGroup):
    def __init__(self):
        super().__init__()
        self.bounds = np.array([cfg.GRID_X_LIMITS, cfg.GRID_Y_LIMITS])
        plane = NumberPlane(x_range=(-6,6,1), y_range=(-5,5,1), faded_line_ratio=0)
        # Keep the mathematical endpoints so previously clipped lines can re-enter.
        self.segments = []
        for group, color, width in [(plane.background_lines,cfg.GRID,1.4),(plane.axes,cfg.AXES,2.2)]:
            for line in group:
                self.segments.append(np.array([line.get_start()[:2],line.get_end()[:2]]))
                self.add(Line(color=color,stroke_width=width))
        self.apply_map(np.eye(2))

    def apply_map(self, matrix):
        for segment, line in zip(self.segments, self):
            start, end = segment @ matrix.T
            delta = end - start
            low, high = 0., 1.
            for axis, (minimum,maximum) in enumerate(self.bounds):
                if abs(delta[axis]) < 1e-8:
                    if not minimum <= start[axis] <= maximum:
                        high = -1
                    continue
                near, far = sorted((np.array([minimum,maximum])-start[axis])/delta[axis])
                low, high = max(low,near), min(high,far)
            if low >= high or np.linalg.norm(delta) < 1e-7:
                line.set_stroke(opacity=0)
            else:
                line.set_stroke(opacity=1)
                line.set_points_as_corners([point(start+low*delta),point(start+high*delta)])
