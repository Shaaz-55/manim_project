# Script for recording

Times refer to the full video. Each row matches one on-screen caption.

## Scene 1 · Where do the points go? · 00:00:00–00:00:30

| Start | End | Caption |
|---|---|---|
| 00:00:00,000 | 00:00:05,000 | Where can a matrix send a point? Which inputs land at zero? |
| 00:00:05,000 | 00:00:10,000 | Three points go in. The pink dot starts away from the origin. |
| 00:00:10,000 | 00:00:15,000 | The grid flattens like a sheet seen edge on. The outputs line up. |
| 00:00:15,000 | 00:00:20,000 | The yellow line contains every reachable output. That's the column space. |
| 00:00:20,000 | 00:00:25,000 | This pink line passes through our starting dot. It maps to zero. |
| 00:00:25,000 | 00:00:30,000 | So remember, column space tracks reachable outputs. Null space tracks inputs sent to zero. |

## Scene 2 · A matrix moves the grid · 00:00:30–00:01:30

| Start | End | Caption |
|---|---|---|
| 00:00:30,000 | 00:00:36,000 | How many arrows describe the movement of a grid? In two dimensions, just two. |
| 00:00:36,000 | 00:00:43,000 | The green arrow is one step right. The red arrow is one step up. Together they locate any input. |
| 00:00:43,000 | 00:00:50,000 | Read the first column downwards. It says two steps right and one down. |
| 00:00:50,000 | 00:00:56,000 | The green tip lands there. The second column sends the red tip one right and one up. |
| 00:00:56,000 | 00:01:03,000 | Now choose the input one, one. On the original grid, that's one green step plus one red step. |
| 00:01:03,000 | 00:01:10,000 | Use the same recipe after the grid moves. Start with green, then slide red to its tip. |
| 00:01:10,000 | 00:01:16,000 | You land at three, zero. A times x equals v means x goes in and v comes out. |
| 00:01:16,000 | 00:01:23,000 | At the origin, both step counts are zero. That's why every matrix transformation leaves the origin fixed. |
| 00:01:23,000 | 00:01:30,000 | So remember, the columns tell you where the basis arrows land. Combine those arrows to find any output. |

## Scene 3 · Column space · 00:01:30–00:03:00

| Start | End | Caption |
|---|---|---|
| 00:01:30,000 | 00:01:37,000 | Which targets can these columns reach? Start at the origin and aim for the point two units straight up. |
| 00:01:37,000 | 00:01:45,000 | Take two thirds of a green step backwards. Then take four thirds of a red step forwards. You're there. |
| 00:01:45,000 | 00:01:52,000 | Move the target. The step sizes change, but we can still reach it. These two directions aren't parallel. |
| 00:01:52,000 | 00:02:00,000 | Together they cover the plane. Gather every possible output into one set, and you've found the column space. |
| 00:02:00,000 | 00:02:07,000 | Here the column space has two dimensions. Its dimension is called the rank, so this matrix has rank two. |
| 00:02:07,000 | 00:02:14,000 | Its determinant is three. For a square matrix, a nonzero determinant always gives full rank. |
| 00:02:14,000 | 00:02:22,000 | How does that picture change with these new columns? One ends at one, two. The other goes twice as far. |
| 00:02:22,000 | 00:02:29,000 | The grid squares close up like a folding sheet. Both arrows now point along the same yellow line. |
| 00:02:29,000 | 00:02:36,000 | Even a point just off the line is unreachable. On the line, every point is reachable. |
| 00:02:36,000 | 00:02:44,000 | The columns are linearly dependent. The column space is the line y equals two x. The rank is one. |
| 00:02:44,000 | 00:02:51,000 | Make both columns zero. Everything lands at the origin, a single point with dimension zero. That's rank zero. |
| 00:02:51,000 | 00:03:00,000 | So remember, the column space is the span of the columns, all their possible combinations. Rank counts its dimensions. |

## Scene 4 · Null space · 00:03:00–00:04:45

| Start | End | Caption |
|---|---|---|
| 00:03:00,000 | 00:03:07,000 | Which inputs reach zero? Try two steps left and one up. |
| 00:03:07,000 | 00:03:15,000 | Two steps backwards along the first transformed arrow take you to minus two, minus four. Add the second arrow. |
| 00:03:15,000 | 00:03:22,000 | You're back at the origin. The two moves cancel exactly. |
| 00:03:22,000 | 00:03:29,000 | Double that input. You double both contributions, so they still cancel. The same goes for any multiple. |
| 00:03:29,000 | 00:03:36,000 | These multiples form a pink line on the input grid. Follow their tips as each arrow shrinks to zero. |
| 00:03:36,000 | 00:03:43,000 | Have we found every solution? The first output coordinate is x plus two y. |
| 00:03:43,000 | 00:03:50,000 | The second is twice the first. Both vanish exactly when x plus two y equals zero. |
| 00:03:50,000 | 00:03:57,000 | Plot those solutions on the input grid. There's the same pink line. It contains every input in the null space. |
| 00:03:57,000 | 00:04:04,000 | Start off the pink line at one, zero. It lands at one, two on the yellow output line. |
| 00:04:04,000 | 00:04:11,000 | Add the pink vector minus two, one to the input. You've moved to minus one, one. Where does that land? |
| 00:04:11,000 | 00:04:18,000 | At one, two again. The extra input contributed zero to the output. Both dots arrive at the same place. |
| 00:04:18,000 | 00:04:25,000 | Slide anywhere along this parallel line of starting points. Every one has exactly the same output. |
| 00:04:25,000 | 00:04:31,000 | Compare our first matrix. Its transformed grid still spans the plane. Only the zero vector reaches zero. |
| 00:04:31,000 | 00:04:38,000 | For square matrices, a zero determinant means at least one whole input direction disappears. A nonzero determinant preserves independence. |
| 00:04:38,000 | 00:04:45,000 | So remember, the null space lives on the input side. Moving along a null direction leaves your output unchanged. |

## Scene 5 · Rank and nullity · 00:04:45–00:05:30

| Start | End | Caption |
|---|---|---|
| 00:04:45,000 | 00:04:52,000 | Where did the two input dimensions go? For the flattened grid, the outputs can move along one independent direction. |
| 00:04:52,000 | 00:04:58,000 | Meanwhile, one independent input direction disappears. The dimension of the null space is called nullity. |
| 00:04:58,000 | 00:05:04,000 | One reachable direction plus one lost direction accounts for both dimensions we started with. |
| 00:05:04,000 | 00:05:10,000 | For the first matrix, the output fills a plane. Nothing except the zero vector goes to zero. |
| 00:05:10,000 | 00:05:16,000 | That's rank two and nullity zero. Two plus zero also accounts for both input dimensions. |
| 00:05:16,000 | 00:05:22,000 | This works for rectangular matrices too. Each column corresponds to one input dimension. |
| 00:05:22,000 | 00:05:30,000 | So remember, rank plus nullity equals the number of input dimensions. That's the rank-nullity theorem. |

## Scene 6 · What a layer can see · 00:05:30–00:06:15

| Start | End | Caption |
|---|---|---|
| 00:05:30,000 | 00:05:36,000 | Two different sensor readings enter one neural network layer. Can it tell them apart? |
| 00:05:36,000 | 00:05:42,000 | Look at its linear part, W times x. If the readings differ by a null vector, their outputs match. |
| 00:05:42,000 | 00:05:47,000 | The column space of W is the set of outputs this linear part can produce. |
| 00:05:47,000 | 00:05:53,000 | Suppose seven hundred eighty-four inputs map to one hundred twenty-eight outputs. Rank is at most one hundred twenty-eight. |
| 00:05:53,000 | 00:05:59,000 | Subtract that from the input dimension. By rank-nullity, the null space has at least six hundred fifty-six dimensions. |
| 00:05:59,000 | 00:06:05,000 | PCA uses this idea deliberately. Project centered data onto one principal axis, and perpendicular differences disappear. |
| 00:06:05,000 | 00:06:10,000 | So remember, column space gives all possible outputs. Null space gives the inputs sent to zero. |
| 00:06:10,000 | 00:06:15,000 | Rank plus nullity counts the input dimensions. |
