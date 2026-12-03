# Column Space and Null Space of a Matrix

## Introduction · 00:00:00–00:00:10

Where can a matrix send a point?

We'll cover column space, null space, rank and nullity, and why they matter for AI.

## Scene 1 · Where do the points go? · 00:00:10–00:00:40

Where can a matrix send a point? Which inputs land at zero?

Three points go in. The pink dot starts away from the origin.

The grid flattens like a sheet seen edge on. The outputs line up.

The yellow line contains every reachable output. That's the column space.

This pink line passes through our starting dot. It maps to zero.

Column space tracks outputs. Null space tracks inputs sent to zero.

## Scene 2 · A matrix moves the grid · 00:00:40–00:01:40

How many arrows describe the movement of a grid? In two dimensions, just two.

Green points one step right. Red points one step up. Together they locate any input.

Read the first column downwards. It says two steps right and one down.

Green lands there. The second column sends red one right and one up.

Now choose the input one, one. On the original grid, that's one green step plus one red step.

Use the same recipe after the grid moves. Start with green, then slide red to its tip.

You land at three, zero. In A times x equals v, x is the input.

At the origin, both step counts are zero. That's why every matrix transformation leaves the origin fixed.

So remember, the columns tell you where the basis arrows land. Combine those arrows to find any output.

## Scene 3 · Column space · 00:01:40–00:03:10

Which targets can these columns reach? Aim for the point two units straight up.

Take two thirds of a green step backwards. Then take four thirds of a red step forwards. You're there.

Move the target. The step sizes change, but we can still reach it. These two directions aren't parallel.

Together they cover the plane. Gather every possible output into one set, and you've found the column space.

The column space has two dimensions. Its dimension is the rank, so this matrix has rank two.

Its determinant is three. For a square matrix, a nonzero determinant always gives full rank.

How does that picture change with these new columns? One ends at one, two. The other goes twice as far.

The grid squares close up like a folding sheet. Both arrows now point along the same yellow line.

Even a point just off the line is unreachable. On the line, every point is reachable.

The columns are linearly dependent. The column space is the line y equals two x. The rank is one.

Make both columns zero. Everything lands at the origin, a single point with dimension zero. That's rank zero.

So remember, the column space is the span of the columns, all their possible combinations. Rank counts its dimensions.

## Scene 4 · Null space · 00:03:10–00:04:55

Which inputs reach zero? Try two steps left and one up.

Two steps backwards along the first transformed arrow take you to minus two, minus four. Add the second arrow.

You're back at the origin. The two moves cancel exactly.

Double that input. You double both contributions, so they still cancel. The same goes for any multiple.

These multiples form a pink input line. Every arrow on it shrinks to zero.

Have we found every solution? The first output coordinate is x plus two y.

The second is twice the first. Both vanish exactly when x plus two y equals zero.

The solutions trace the same pink line. Together, these inputs form the null space.

Start off the pink line at one, zero. It lands at one, two on the yellow output line.

Add minus two, one. The new input is minus one, one. Where does it land?

At one, two again. The extra input contributes zero, so both dots land together.

Slide anywhere along this parallel line of starting points. Every one has exactly the same output.

Our first matrix fills the plane. Only the zero vector reaches zero.

For square matrices, some input direction vanishes exactly when the determinant is zero.

So remember, moving along a null direction changes the input and preserves the output.

## Scene 5 · Rank and nullity · 00:04:55–00:05:40

Where did the two input dimensions go? The flattened grid has one independent output direction.

Meanwhile, one independent input direction disappears. The dimension of the null space is called nullity.

One reachable direction plus one lost direction accounts for both dimensions we started with.

Our first matrix fills the plane. Only the zero vector maps to zero.

That's rank two and nullity zero. Two plus zero also accounts for both input dimensions.

This works for rectangular matrices too. Each column corresponds to one input dimension.

So remember, rank plus nullity equals the number of input dimensions. That's the rank-nullity theorem.

## Scene 6 · What a layer can see · 00:05:40–00:06:29

Two different sensor readings enter one neural network layer. Can it tell them apart?

Its linear part computes W times x. Readings differing by a null vector give identical outputs.

The column space of W contains exactly the outputs this multiplication can produce.

Map 784 inputs to 128 outputs. That caps the rank.

By rank-nullity, at least 656 independent input directions vanish.

PCA uses this idea deliberately. Project centered data onto one principal axis, and perpendicular differences disappear.

So remember, column space gives all possible outputs. Null space gives the inputs sent to zero.

Rank plus nullity counts the input dimensions.
