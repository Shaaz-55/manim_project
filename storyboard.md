# Storyboard · 6:15 target

The six fixed windows total 6:15. The cue durations in config.py drive both the animation and the recording script. A dark teal title bar names each scene. A separate bottom strip holds one or two caption lines, and each scene ends on a Key idea box. Yellow identifies the column space and pink identifies the null space. Each moving grid is drawn once, with no ghost grid behind it.

## Scene 1 · 0:00–0:30

**0:00** Two teal panels show matching input and output grids with three marked points. **0:05** Emphasize the pink starting point on the left. **0:10** Flatten the right grid and carry its points onto one line, sending the pink point to zero. **0:15** Trace the output line in yellow and label it “Column space.” **0:20** Draw the pink null line through the original input and label it “Null space.” **0:25** Close with a Key idea box pairing each space with its meaning. Each reveal ends with a two-second hold.

## Scene 2 · 0:30–1:30

**0:30** Draw the two unit arrows and label their tips with î and ĵ. **0:43** Display A = [[2,1],[−1,1]] in a reserved strip above the grid. Animate the whole transformation once, following the green tip to (2,−1). **0:50** Highlight the first column in green, then the second in red beside the red tip label (1,1). **0:56** A small input inset marks (1,1). On the output grid slide a copy of the red arrow to the green tip, reaching (3,0). **1:10** Show Ax = v with x beside the input and v beside the endpoint. **1:16** Pulse the fixed origin and hold.

## Scene 3 · 1:30–3:00

**1:30** Place a target at (0,2). Trace the walk backwards along two thirds of the green arrow, then forwards along four thirds of the red arrow. **1:45** Move the target across the plane while both contributions adjust. Hold the nonparallel directions on screen. **1:52** A translucent yellow fill spreads across the plane. Reveal Col(A) = ℝ², then rank A = 2 and det A = 3. **2:14** Restore the input grid and introduce B = [[1,2],[2,4]], det B = 0. **2:22** Deform the entire grid, lingering on one outlined square until it closes. **2:29** Trace y = 2x in yellow, compare the collinear arrows, and mark an unreachable target just off the line. Reveal rank B = 1. **2:44** On a fresh grid apply the zero matrix. Mark the surviving origin in yellow and show rank = 0. **2:51** Hold three small output pictures, a plane, a line and a point, beneath the span and rank identities.

## Scene 4 · 3:00–4:45

**3:00** Restore B and its input grid. Draw a pink arrow to (−2,1). **3:07** In an output inset, walk twice backwards along the green column to (−2,−4), then once along the red column back to zero. **3:22** On the main grid mark positive and negative multiples in pink. Apply B to the grid and arrows together until their tips meet the origin. **3:36** Reveal B(x,y)ᵀ = (x+2y, 2(x+2y))ᵀ one coordinate at a time. **3:50** Restore the input grid and draw x+2y = 0 through those starting points. Add “Null space.” **3:57** Keep an input copy on the left. On the right deform a duplicate, tracking (1,0) and (−1,1) to the same yellow point (1,2). **4:18** Replay for the translated line through (1,0), drawn dashed white with a pink displacement arrow. Its image is the same single point. **4:25** Switch to A on a fresh grid, apply it, and pulse the origin. Hold Null(A) = {0}.

## Scene 5 · 4:45–5:30

**4:45** Show B’s yellow output line and pink input line in separate panels. Place a 1 beneath each as its independent direction is counted. **4:52** Label the second count “Nullity” and assemble 1 + 1 = 2. **5:04** Replace the panels with A’s yellow plane and pink origin, assembling 2 + 0 = 2. **5:16** Replace the numbers with dim Col(A) + dim Null(A) = n. **5:22** Hold the theorem in the Key idea box.

## Scene 6 · 5:30–6:15

**On “two different sensor readings”** show two distinct input vectors entering the same layer. Isolate its linear part with Wx. Draw their pink displacement and merge their outputs on the yellow column space. **On “seven hundred eighty-four”** show W mapping ℝ⁷⁸⁴ to ℝ¹²⁸. Reveal rank W ≤ 128, then nullity W ≥ 784 − 128 = 656. Hold silently. **On “PCA”** project a centered cloud onto its first principal axis. Track two points with the same projected coordinate. **On the closing three sentences** reveal the three recap lines in sequence and hold the final frame.

## Time-budget choices

- Omit the optional 3D animation. The two 2D examples already show both sides of rank-nullity.
- Give the zero matrix one collapse and a rank label. Keep the longer input-space demonstration for B, where students can compare vanished and surviving directions.
- Keep the equal-output example and its translated line. Omit a separate derivation of the general solution xₚ + n.
- Use one PCA projection of centered data. Omit covariance calculations and eigenvector derivations.
