# Column Space and Null Space of a Matrix

## Scene 1 · Where do the points go? · 00:00:00–00:00:30

Where can a matrix send a point? Which inputs land at zero?

Three points go in. The pink dot starts away from the origin.

The grid flattens like a sheet seen edge on. The outputs line up.

The yellow line contains every reachable output. That's the column space.

This pink line passes through our starting dot. It maps to zero.

So remember, column space tracks reachable outputs. Null space tracks inputs sent to zero.

## Scene 2 · A matrix moves the grid · 00:00:30–00:01:30

How many arrows describe the movement of a grid? In two dimensions, just two.

The green arrow is one step right. The red arrow is one step up. Together they locate any input.

Read the first column downwards. It says two steps right and one down.

The green tip lands there. The second column sends the red tip one right and one up.

Now choose the input one, one. On the original grid, that's one green step plus one red step.

Use the same recipe after the grid moves. Start with green, then slide red to its tip.

You land at three, zero. A times x equals v means x goes in and v comes out.

At the origin, both step counts are zero. That's why every matrix transformation leaves the origin fixed.

So remember, the columns tell you where the basis arrows land. Combine those arrows to find any output.

## Scene 3 · Column space · 00:01:30–00:03:00

Which targets can these columns reach? Start at the origin and aim for the point two units straight up.

Take two thirds of a green step backwards. Then take four thirds of a red step forwards. You're there.

Move the target. The step sizes change, but we can still reach it. These two directions aren't parallel.

Together they cover the plane. Gather every possible output into one set, and you've found the column space.

Here the column space has two dimensions. Its dimension is called the rank, so this matrix has rank two.

Its determinant is three. For a square matrix, a nonzero determinant always gives full rank.

How does that picture change with these new columns? One ends at one, two. The other goes twice as far.

The grid squares close up like a folding sheet. Both arrows now point along the same yellow line.

Even a point just off the line is unreachable. On the line, every point is reachable.

The columns are linearly dependent. The column space is the line y equals two x. The rank is one.

Make both columns zero. Everything lands at the origin, a single point with dimension zero. That's rank zero.

So remember, the column space is the span of the columns, all their possible combinations. Rank counts its dimensions.

## Scene 4 · Null space · 00:03:00–00:04:45

Which inputs reach zero? Try two steps left and one up.

Two steps backwards along the first transformed arrow take you to minus two, minus four. Add the second arrow.

You're back at the origin. The two moves cancel exactly.

Double that input. You double both contributions, so they still cancel. The same goes for any multiple.

These multiples form a pink line on the input grid. Follow their tips as each arrow shrinks to zero.

Have we found every solution? The first output coordinate is x plus two y.

The second is twice the first. Both vanish exactly when x plus two y equals zero.

Plot those solutions on the input grid. There's the same pink line. It contains every input in the null space.

Start off the pink line at one, zero. It lands at one, two on the yellow output line.

Add the pink vector minus two, one to the input. You've moved to minus one, one. Where does that land?

At one, two again. The extra input contributed zero to the output. Both dots arrive at the same place.

Slide anywhere along this parallel line of starting points. Every one has exactly the same output.

Compare our first matrix. Its transformed grid still spans the plane. Only the zero vector reaches zero.

For square matrices, a zero determinant means at least one whole input direction disappears. A nonzero determinant preserves independence.

So remember, the null space lives on the input side. Moving along a null direction leaves your output unchanged.

## Scene 5 · Rank and nullity · 00:04:45–00:05:30

Where did the two input dimensions go? For the flattened grid, the outputs can move along one independent direction.

Meanwhile, one independent input direction disappears. The dimension of the null space is called nullity.

One reachable direction plus one lost direction accounts for both dimensions we started with.

For the first matrix, the output fills a plane. Nothing except the zero vector goes to zero.

That's rank two and nullity zero. Two plus zero also accounts for both input dimensions.

This works for rectangular matrices too. Each column corresponds to one input dimension.

So remember, rank plus nullity equals the number of input dimensions. That's the rank-nullity theorem.

## Scene 6 · What a layer can see · 00:05:30–00:06:15

Two different sensor readings enter one neural network layer. Can it tell them apart?

Look at its linear part, W times x. If the readings differ by a null vector, their outputs match.

The column space of W is the set of outputs this linear part can produce.

Suppose seven hundred eighty-four inputs map to one hundred twenty-eight outputs. Rank is at most one hundred twenty-eight.

Subtract that from the input dimension. By rank-nullity, the null space has at least six hundred fifty-six dimensions.

PCA uses this idea deliberately. Project centered data onto one principal axis, and perpendicular differences disappear.

So remember, column space gives all possible outputs. Null space gives the inputs sent to zero.

Rank plus nullity counts the input dimensions.
