# The roof on a circle · final film review

9/10  
ACCEPT

**10. Resolved.** At 0:18.30 the dots change size around the same fixed state, with their weight labels hidden. The outgoing pair (0.417, 0.583) and incoming trio (0.533, 0.207, 0.260) each sum to one. The pair’s last labelled frame is 536 and the trio’s first is 564 in both encodes. [Blend at 720p](../scratch/critic-film-r3/frames/small-0549.png)

**11. Resolved.** “The least cost among these matrices is the roof.” The cost formula and the constraint fixing the state remain visible above the caption. The two lines fit at 720p and hold over a still diagram from 1:42.2 to 1:49.2, giving 18.4 characters per second after the reading allowance. Averaging powers of the rim point would explain where the diagonal entries come from. The minimum-cost statement reads clearly on its own. [First frame of the cue](../scratch/critic-film-r3/frames/small-3066.png)

| Round-2 finding | Final state |
|---|---|
| 1. Operator and coordinates | Resolved. The header names the pair operator and state. The rescaling is explicit. |
| 2. Matrix comparison | Resolved. The zeros and common normalisation are legible. The energy −1/3 carries through to the staircase without the suggested six pair signs. |
| 3. Gap and weights | Resolved. The gap stays nonnegative during subtraction, and its three contact weights clear the angle axis. |
| 4. Entropy chord | Resolved. Both rings stay level with the bar at 0.469 bits. The height caption still arrives during the slide. |
| 5. Continuity and pace | Resolved. The state reaches the centre before the energy comparison. The rescaling caption runs at 15.6 characters per second over a stationary grid. |
| 6. Matrix notation | Resolved. The lower diagonals show the conjugates, and the cost sums both frequency signs. |
| 7. Depth | Partial. The plumb line is hard to place and the caption briefly covers the rising surface. The settled ring sits inside the labelled face at −1. |
| 8. Crossing | Partial. The caption draws attention just before the crossing. The third spoke disappears and the count changes from three to two. |
| 9. Colour and stills | Partial. Both crossing stills show two atoms. The checkerboard also uses vermilion, but its label identifies the diagonal. |
| 12. Sidecar order | Open, minor. Cue 6 jumps back to 0:09.8 in the transcript. All 20 texts match their on-screen intervals. |

I inspected 630 decoded frames per encode, including every frame around both edits and one per second elsewhere. I found no new on-screen or caption error. The frame check passed all 4,980 frames. It reads the drawn weight labels at any positive opacity, allowing 0.0005 per label for rounding. Restoring the extra trio at 1% opacity made it report five weights totalling 2.000.

**One existing build issue surfaced.** In an isolated copy, `make.py --no-data --check` passed but deleted all 17 saved stills. Moving its check branch above the stills cleanup would preserve them. [Build script](../rebit/film/make.py)
