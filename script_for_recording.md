# Script for recording

Times refer to the full video. Each row matches one on-screen caption.

## Introduction · 00:00:00–00:00:10

| Start | End | Caption |
|---|---|---|
| 00:00:00,000 | 00:00:03,000 | Where can a matrix send a point? |
| 00:00:03,000 | 00:00:10,000 | We'll cover column space, null space, rank and nullity, and why they matter for AI. |

## Scene 1 · Where do the points go? · 00:00:10–00:00:40

| Start | End | Caption |
|---|---|---|
| 00:00:10,000 | 00:00:15,000 | Where can a matrix send a point? Which inputs land at zero? |
| 00:00:15,000 | 00:00:20,000 | Three points go in. The pink dot starts away from the origin. |
| 00:00:20,000 | 00:00:25,000 | The grid flattens like a sheet seen edge on. The outputs line up. |
| 00:00:25,000 | 00:00:30,000 | The yellow line contains every reachable output. That's the column space. |
| 00:00:30,000 | 00:00:35,000 | This pink line passes through our starting dot. It maps to zero. |
| 00:00:35,000 | 00:00:40,000 | Column space tracks outputs. Null space tracks inputs sent to zero. |

## Scene 2 · A matrix moves the grid · 00:00:40–00:01:40

| Start | End | Caption |
|---|---|---|
| 00:00:40,000 | 00:00:46,000 | How many arrows describe the movement of a grid? In two dimensions, just two. |
| 00:00:46,000 | 00:00:53,000 | Green points one step right. Red points one step up. Together they locate any input. |
| 00:00:53,000 | 00:01:00,000 | Read the first column downwards. It says two steps right and one down. |
| 00:01:00,000 | 00:01:06,000 | Green lands there. The second column sends red one right and one up. |
| 00:01:06,000 | 00:01:13,000 | Now choose the input one, one. On the original grid, that's one green step plus one red step. |
| 00:01:13,000 | 00:01:20,000 | Use the same recipe after the grid moves. Start with green, then slide red to its tip. |
| 00:01:20,000 | 00:01:26,000 | You land at three, zero. In A times x equals v, x is the input. |
| 00:01:26,000 | 00:01:33,000 | At the origin, both step counts are zero. That's why every matrix transformation leaves the origin fixed. |
| 00:01:33,000 | 00:01:40,000 | So remember, the columns tell you where the basis arrows land. Combine those arrows to find any output. |

## Scene 3 · Column space · 00:01:40–00:03:10

| Start | End | Caption |
|---|---|---|
| 00:01:40,000 | 00:01:47,000 | Which targets can these columns reach? Aim for the point two units straight up. |
| 00:01:47,000 | 00:01:55,000 | Take two thirds of a green step backwards. Then take four thirds of a red step forwards. You're there. |
| 00:01:55,000 | 00:02:02,000 | Move the target. The step sizes change, but we can still reach it. These two directions aren't parallel. |
| 00:02:02,000 | 00:02:10,000 | Together they cover the plane. Gather every possible output into one set, and you've found the column space. |
| 00:02:10,000 | 00:02:17,000 | The column space has two dimensions. Its dimension is the rank, so this matrix has rank two. |
| 00:02:17,000 | 00:02:24,000 | Its determinant is three. For a square matrix, a nonzero determinant always gives full rank. |
| 00:02:24,000 | 00:02:32,000 | How does that picture change with these new columns? One ends at one, two. The other goes twice as far. |
| 00:02:32,000 | 00:02:39,000 | The grid squares close up like a folding sheet. Both arrows now point along the same yellow line. |
| 00:02:39,000 | 00:02:46,000 | Even a point just off the line is unreachable. On the line, every point is reachable. |
| 00:02:46,000 | 00:02:54,000 | The columns are linearly dependent. The column space is the line y equals two x. The rank is one. |
| 00:02:54,000 | 00:03:01,000 | Make both columns zero. Everything lands at the origin, a single point with dimension zero. That's rank zero. |
| 00:03:01,000 | 00:03:10,000 | So remember, the column space is the span of the columns, all their possible combinations. Rank counts its dimensions. |

## Scene 4 · Null space · 00:03:10–00:04:55

| Start | End | Caption |
|---|---|---|
| 00:03:10,000 | 00:03:17,000 | Which inputs reach zero? Try two steps left and one up. |
| 00:03:17,000 | 00:03:25,000 | Two steps backwards along the first transformed arrow take you to minus two, minus four. Add the second arrow. |
| 00:03:25,000 | 00:03:32,000 | You're back at the origin. The two moves cancel exactly. |
| 00:03:32,000 | 00:03:39,000 | Double that input. You double both contributions, so they still cancel. The same goes for any multiple. |
| 00:03:39,000 | 00:03:46,000 | These multiples form a pink input line. Every arrow on it shrinks to zero. |
| 00:03:46,000 | 00:03:53,000 | Have we found every solution? The first output coordinate is x plus two y. |
| 00:03:53,000 | 00:04:00,000 | The second is twice the first. Both vanish exactly when x plus two y equals zero. |
| 00:04:00,000 | 00:04:07,000 | The solutions trace the same pink line. Together, these inputs form the null space. |
| 00:04:07,000 | 00:04:14,000 | Start off the pink line at one, zero. It lands at one, two on the yellow output line. |
| 00:04:14,000 | 00:04:21,000 | Add minus two, one. The new input is minus one, one. Where does it land? |
| 00:04:21,000 | 00:04:28,000 | At one, two again. The extra input contributes zero, so both dots land together. |
| 00:04:28,000 | 00:04:35,000 | Slide anywhere along this parallel line of starting points. Every one has exactly the same output. |
| 00:04:35,000 | 00:04:41,000 | Our first matrix fills the plane. Only the zero vector reaches zero. |
| 00:04:41,000 | 00:04:48,000 | For square matrices, some input direction vanishes exactly when the determinant is zero. |
| 00:04:48,000 | 00:04:55,000 | So remember, moving along a null direction changes the input and preserves the output. |

## Scene 5 · Rank and nullity · 00:04:55–00:05:40

| Start | End | Caption |
|---|---|---|
| 00:04:55,000 | 00:05:02,000 | Where did the two input dimensions go? The flattened grid has one independent output direction. |
| 00:05:02,000 | 00:05:08,000 | Meanwhile, one independent input direction disappears. The dimension of the null space is called nullity. |
| 00:05:08,000 | 00:05:14,000 | One reachable direction plus one lost direction accounts for both dimensions we started with. |
| 00:05:14,000 | 00:05:20,000 | Our first matrix fills the plane. Only the zero vector maps to zero. |
| 00:05:20,000 | 00:05:26,000 | That's rank two and nullity zero. Two plus zero also accounts for both input dimensions. |
| 00:05:26,000 | 00:05:32,000 | This works for rectangular matrices too. Each column corresponds to one input dimension. |
| 00:05:32,000 | 00:05:40,000 | So remember, rank plus nullity equals the number of input dimensions. That's the rank-nullity theorem. |

## Scene 6 · What a layer can see · 00:05:40–00:06:29

| Start | End | Caption |
|---|---|---|
| 00:05:40,000 | 00:05:46,000 | Two different sensor readings enter one neural network layer. Can it tell them apart? |
| 00:05:46,000 | 00:05:52,000 | Its linear part computes W times x. Readings differing by a null vector give identical outputs. |
| 00:05:52,000 | 00:05:57,000 | The column space of W contains exactly the outputs this multiplication can produce. |
| 00:05:57,000 | 00:06:03,000 | Map 784 inputs to 128 outputs. That caps the rank. |
| 00:06:03,000 | 00:06:09,000 | By rank-nullity, at least 656 independent input directions vanish. |
| 00:06:09,000 | 00:06:15,000 | PCA uses this idea deliberately. Project centered data onto one principal axis, and perpendicular differences disappear. |
| 00:06:15,000 | 00:06:22,000 | So remember, column space gives all possible outputs. Null space gives the inputs sent to zero. |
| 00:06:22,000 | 00:06:29,000 | Rank plus nullity counts the input dimensions. |
