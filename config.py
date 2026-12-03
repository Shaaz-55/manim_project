"""Visual settings and fixed recording cues. Durations are in seconds."""
from dataclasses import dataclass

import numpy as np

BACKGROUND = "#0B302F"
PANEL = "#12403E"
STRIP = "#082724"
GRID = "#5C8981"
AXES = "#A2C3B6"
I_HAT = "#83C167"
J_HAT = "#FC6255"
COLUMN = "#FFFF00"
NULL = "#FF5FA2"
RESULT = "#83E7FF"
RESULT_STROKE = 10
CAPTION_FADE_SECONDS = .15
INK = "#F5F7ED"
FONT = "Avenir Next"
FULL_RANK = np.array([[2, 1], [-1, 1]])
SINGULAR = np.array([[1, 2], [2, 4]])
ZERO = np.zeros((2, 2))


@dataclass(frozen=True)
class Cue:
    seconds: int
    text: str


# Each reveal runs for its cue duration minus the final stationary hold.
INTRO = (
    Cue(3, "Where can a matrix send a point?"),
    Cue(7, "We'll cover column space, null space, rank and nullity, and why they matter for AI."),
)
INTRO_AGENDA_ACTIONS = (1, 1, 1, 1, 1)
SCENE5_ACTIONS = ((3,2),(2,2),(4,),(2,2),(4,),(2,2),(2,4))
SCENE6_ACTIONS = ((2,2),(2,2),(3,),(2,2),(4,),(2,2),(2,3),(3,2))
SCENE1_HOLDS = (2, 2, 2, 2, 2, 2)
SCENE1 = (
    Cue(5, "Where can a matrix send a point? Which inputs land at zero?"),
    Cue(5, "Three points go in. The pink dot starts away from the origin."),
    Cue(5, "The grid flattens like a sheet seen edge on. The outputs line up."),
    Cue(5, "The yellow line contains every reachable output. That's the column space."),
    Cue(5, "This pink line passes through our starting dot. It maps to zero."),
    Cue(5, "Column space tracks outputs. Null space tracks inputs sent to zero."),
)
# Durations for successive animations inside each Scene 2 cue.
# The remainder of each cue is the stationary reading/breathing hold.
SCENE2_ACTIONS = ((4,), (3, 2), (3, 2), (4,), (3, 2), (3, 2), (4,), (3, 2), (1, 1, 3))
SCENE2 = (
    Cue(6, "How many arrows describe the movement of a grid? In two dimensions, just two."),
    Cue(7, "Green points one step right. Red points one step up. Together they locate any input."),
    Cue(7, "Read the first column downwards. It says two steps right and one down."),
    Cue(6, "Green lands there. The second column sends red one right and one up."),
    Cue(7, "Now choose the input one, one. On the original grid, that's one green step plus one red step."),
    Cue(7, "Use the same recipe after the grid moves. Start with green, then slide red to its tip."),
    Cue(6, "You land at three, zero. In A times x equals v, x is the input."),
    Cue(7, "At the origin, both step counts are zero. That's why every matrix transformation leaves the origin fixed."),
    Cue(7, "So remember, the columns tell you where the basis arrows land. Combine those arrows to find any output."),
)
# Scene 3 onward: shared graph window, independent of the matrix being applied.
GRID_UNIT = .92
GRID_X_LIMITS = (-5, 5)
GRID_Y_LIMITS = (-1.5, 4.1)
GRID_ORIGIN = (-1.92, -.82, 0)
SCENE3_ACTIONS = ((3, 2), (3, 3), (5,), (4, 2), (5,), (5,),
                  (2, 4), (4, 1), (3, 2), (3, 3), (2, 3), (2, 3, 2))
SCENE3 = (
    Cue(7, "Which targets can these columns reach? Aim for the point two units straight up."),
    Cue(8, "Take two thirds of a green step backwards. Then take four thirds of a red step forwards. You're there."),
    Cue(7, "Move the target. The step sizes change, but we can still reach it. These two directions aren't parallel."),
    Cue(8, "Together they cover the plane. Gather every possible output into one set, and you've found the column space."),
    Cue(7, "The column space has two dimensions. Its dimension is the rank, so this matrix has rank two."),
    Cue(7, "Its determinant is three. For a square matrix, a nonzero determinant always gives full rank."),
    Cue(8, "How does that picture change with these new columns? One ends at one, two. The other goes twice as far."),
    Cue(7, "The grid squares close up like a folding sheet. Both arrows now point along the same yellow line."),
    Cue(7, "Even a point just off the line is unreachable. On the line, every point is reachable."),
    Cue(8, "The columns are linearly dependent. The column space is the line y equals two x. The rank is one."),
    Cue(7, "Make both columns zero. Everything lands at the origin, a single point with dimension zero. That's rank zero."),
    Cue(9, "So remember, the column space is the span of the columns, all their possible combinations. Rank counts its dimensions."),
)
# Durations for the animations within each recording cue. Hold for the remainder.
SCENE4_ACTIONS = ((3,2),(3,3),(5,),(3,2),(2,3),(3,2),(3,2),(3,2),
                  (2,3),(3,2),(3,2),(2,3),(2,2),(3,2),(2,3))
SCENE4 = (
    Cue(7, "Which inputs reach zero? Try two steps left and one up."),
    Cue(8, "Two steps backwards along the first transformed arrow take you to minus two, minus four. Add the second arrow."),
    Cue(7, "You're back at the origin. The two moves cancel exactly."),
    Cue(7, "Double that input. You double both contributions, so they still cancel. The same goes for any multiple."),
    Cue(7, "These multiples form a pink input line. Every arrow on it shrinks to zero."),
    Cue(7, "Have we found every solution? The first output coordinate is x plus two y."),
    Cue(7, "The second is twice the first. Both vanish exactly when x plus two y equals zero."),
    Cue(7, "The solutions trace the same pink line. Together, these inputs form the null space."),
    Cue(7, "Start off the pink line at one, zero. It lands at one, two on the yellow output line."),
    Cue(7, "Add minus two, one. The new input is minus one, one. Where does it land?"),
    Cue(7, "At one, two again. The extra input contributes zero, so both dots land together."),
    Cue(7, "Slide anywhere along this parallel line of starting points. Every one has exactly the same output."),
    Cue(6, "Our first matrix fills the plane. Only the zero vector reaches zero."),
    Cue(7, "For square matrices, some input direction vanishes exactly when the determinant is zero."),
    Cue(7, "So remember, moving along a null direction changes the input and preserves the output."),
)
SCENE5 = (
    Cue(7, "Where did the two input dimensions go? The flattened grid has one independent output direction."),
    Cue(6, "Meanwhile, one independent input direction disappears. The dimension of the null space is called nullity."),
    Cue(6, "One reachable direction plus one lost direction accounts for both dimensions we started with."),
    Cue(6, "Our first matrix fills the plane. Only the zero vector maps to zero."),
    Cue(6, "That's rank two and nullity zero. Two plus zero also accounts for both input dimensions."),
    Cue(6, "This works for rectangular matrices too. Each column corresponds to one input dimension."),
    Cue(8, "So remember, rank plus nullity equals the number of input dimensions. That's the rank-nullity theorem."),
)
SCENE6 = (
    Cue(6, "Two different sensor readings enter one neural network layer. Can it tell them apart?"),
    Cue(6, "Its linear part computes W times x. Readings differing by a null vector give identical outputs."),
    Cue(5, "The column space of W contains exactly the outputs this multiplication can produce."),
    Cue(6, "Map 784 inputs to 128 outputs. That caps the rank."),
    Cue(6, "By rank-nullity, at least 656 independent input directions vanish."),
    Cue(6, "PCA uses this idea deliberately. Project centered data onto one principal axis, and perpendicular differences disappear."),
    Cue(7, "So remember, column space gives all possible outputs. Null space gives the inputs sent to zero."),
    Cue(7, "Rank plus nullity counts the input dimensions."),
)
SCENES = (SCENE1, SCENE2, SCENE3, SCENE4, SCENE5, SCENE6)
TITLES = ("Where do the points go?", "A matrix moves the grid", "Column space",
          "Null space", "Rank and nullity", "What a layer can see")

# Source stems are also the export names.
CLIPS = (
    ("intro", "Intro", "Introduction", INTRO),
    ("scene1_hook", "Scene1_Hook", TITLES[0], SCENE1),
    ("scene2_recap", "Scene2_Recap", TITLES[1], SCENE2),
    ("scene3_column_space", "Scene3_ColumnSpace", TITLES[2], SCENE3),
    ("scene4_null_space", "Scene4_NullSpace", TITLES[3], SCENE4),
    ("scene5_rank_nullity", "Scene5_RankNullity", TITLES[4], SCENE5),
    ("scene6_ai_recap", "Scene6_AIRecap", TITLES[5], SCENE6),
)
MASTER_FPS = 30
