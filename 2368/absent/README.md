# The Pawley background band, where there is none to draw

The Background graph of `rietx gui` at 1440 × 900, light theme, after pressing Refine. Built from branch
`wp2368-band-data-only` at `4d9699a06`. The crowded pattern is simulated (Nb₁₈W₁₆O₉₃); corundum is measured.

## What to decide

**Three looks, each built in its plainest form. Keep it, or take the alternative?**

You ruled on 23 December that a Pawley fit's shaded background band shows only what the data say.
A finished Refine measures that band, and the project file does not store it. So there are times when
there is a curve and no band. The pictures are the real program, pressed with real clicks. The
alternatives are the same window with the drawing altered by hand.

### 1. No band yet: is the tooltip enough?

This happens in a project just reopened, at an older step, and after a changed value, a hold, a new
fit range or a cancelled fit. The next Refine brings the band back.

| After Refine | Reopened, as built | With the mouse on `Band` | Alternative: a word on the title line |
|---|---|---|---|
| <img src="crowded-fitted-graph.png" width="220"> | <img src="crowded-reopened-graph.png" width="220"> | <img src="crowded-reopened-tooltip.png" width="220"> | <img src="crowded-word-graph.png" width="220"> |

As built, the band buttons go grey and the reason is in the tooltip. That is how the graph already
says that no background term is free. The risk is in this picture: the sunken curve looks like a sure one.
**Recommended: the word.** It costs a few characters, and this is the case the band exists for. It is a lean.

### 2. A term held but not yet applied

| After Refine | Term 3 held, as built: no band | Alternative: keep the last fit's band |
|---|---|---|
| <img src="cheb-fitted-graph.png" width="290"> | <img src="cheb-pending-graph.png" width="290"> | <img src="cheb-pending-kept-graph.png" width="290"> |

On other fits the band redraws as the hold would leave it. A stored Pawley band cannot. It was measured
with the term free, and applying the hold drops it. Releasing the chip brings it back.
**Recommended: as built.** The title line says `Preview`, and last fit's band is no preview of the hold.

### 3. A stretch the data do not fix at all

| As built: a gap | Alternative: full height |
|---|---|
| <img src="corundum-gap-graph.png" width="290"> | <img src="corundum-fill-graph.png" width="290"> |

Both pictures are staged. The missing stretch, 118 to 126°, was put in by hand, because neither real fit
here has one. **Recommended: as built.** The band is absent where nothing was measured. Full height reads
better as "could be anywhere", but it would draw a size nobody measured. It is a lean.

*Written by Claude.*
