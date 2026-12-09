8/10  
CHANGES

The opening experiment now gives the reader a prediction to take to the matrices. At two bosons the black preparation always gives one of each outcome. The red one gives independent outcomes. Two captions still contradict the quantities beside them.

## Round-1 findings

1. **Entropy — partly resolved, blocking at the product states.** At $m=i$, $N=2$, the matrices coincide, the entropy roof is one bit and the yield per pair is zero. The page now explains all three, and the chart distinguishes increase along multiples from the computed neighbouring levels. Use the disc’s arrow keys to reach $m=1$ or $-1$. Plate 2 then says that a yield of 0.0000 is below a roof of 0.0000 and calls the pair entangled. These are $|00⟩$ and $|11⟩$. Both quantities are exactly zero for every $N$ by Statement 9. Give these endpoints their own sentence in the readout and matrix caption, and qualify the strict inequality in the footer. [Product-state screenshot](../scratch/critic-web-bosons-r2/entropy-product.png) · [Statement 9](../nodes/rb-bosons.md)

2. **State cache and disc input — resolved.** For $\cos4\theta$, $N=4$, the level at $0.999996i$ is 0.989825 both directly and after visiting $i$. Outside presses leave the state in place on both devices. A nearby mixed state can still display radius 1.0000 through rounding. Adding “mixed” there would clarify why a gap remains. [Recorded states](../scratch/critic-web-bosons-r2/observations.json)

3. **Pinned phone cell — resolved.** At 360 px I tapped cell $(8,8)$, then the low end of the slider. The selection moved to $(2,2)$ and both cost readouts changed from −0.1429 to −1.0000 without an exception.

4. **False plateau — resolved.** At the quartic centre, the four- and five-boson points now occupy distinct heights, −8 and approximately −3.578. The axis starts at four. Hover previews, and clicking selects. The new enlargement has one scale-label error below. [Quartic chart](../scratch/critic-web-bosons-r2/levels-quartic.png)

5. **Diagonal comparison — resolved.** At 360 px the strips show $2,0,2$ and $1,1,1$ together with their costs above the two matrices. Right then Down on a focused matrix selected $(1,2)$ and updated both strips. The disc explains the weighted mean and the basis formula sits in a disclosure. [Phone comparison](../scratch/critic-web-bosons-r2/phone-matrices.png)

6. **Opening experiment — resolved.** Three bosons give counts one or two, each with probability ½. The matrix link, activated by keyboard from the entropy example, restored the square cost, centre, three bosons and main diagonal. The phone chart works below the text because the text gives both predictions before the reader scrolls. Scope the heading “always disagree” to two bosons. At three, a chosen pair agrees one third of the time. [Three-boson experiment](../scratch/critic-web-bosons-r2/three-bosons.png)

7. **Theme and labels — resolved.** The roof line and label share vermilion in light and dark. The key is legible and the cost choices have lost their subtitles.

8. **Coefficient editor — resolved.** Raising the square’s constant by one step raises the roof by 0.01. The editor now identifies both changes, and the rail names the operator used after the edit.

## New findings, in priority order

9. **Blocking — the default matrix caption teaches the wrong corner values.** Plate 2 says a condensate has “almost nothing” at the corners. Every entry of a single condensate in the displayed, rescaled matrix has magnitude one. Even the *mixture* on the opening screen has magnitude one in all four corners. Remove the corner claim. The strips already show the distinction that matters, namely constancy along each diagonal. [Opening matrices](../scratch/critic-web-bosons-r2/phone-matrices.png)

10. **Minor — the phone enlargement factor assumes equal panel heights.** At the quartic centre the label says ×8.7. The vertical distance between the same two marks ($N=8,24$) grows by ×8.74 on desktop and ×7.40 at 360 px. Use the rendered plotting heights. The selected label also touches the curve at $N=12$, but its ring and enlarged panel remain readable. [Phone chart](../scratch/critic-web-bosons-r2/phone-quartic-n12.png)

11. **Minor — small entries can look blank.** At 360 px, $N=24$, square cost and $m=0.2$, the mixture’s $(0,8)$ entry is about −0.040. Its dot falls below the drawing threshold. The disclosure should direct readers to the strip to distinguish a small entry from zero.

**Checks.** Inspected the rebuilt page in Chromium on desktop and a 360 px phone in both themes, and reviewed the author’s shots. All 21 Node tests passed, including 9,005 comparisons with the run data. Single-file rules 1–9 passed. The author’s regression probe passed 2/11 checks on the archived build and 11/11 on this one. [Independent probe](../scratch/critic-web-bosons-r2/probe.py) · [Reference levels](../runs/rebit/rb-bosons/levels.json)

The seed’s known omission in §6.2 remains corrected in the node. Occupying only the plus circular mode gives unit trace and $m=0$ but $Y=1$. Statement 2 includes the necessary $Y=0$ condition for a rebit marginal.
