# The uncertainty band on the Background graph of a Pawley fit

## What to decide

**On a Pawley fit, should the shaded band around the background curve count the smoothness we impose on
the curve, as it does today, or show only what the data say?**

The background here is a P-spline, a flexible curve that the fit is told to keep smooth. Today's band
counts that instruction as if it were evidence. In a Pawley fit every peak height is free. Where peaks
crowd together, they can take up the background's counts, and the curve sinks at almost no cost in Rwp.
The smoothness still holds the sunken curve steady, so today's band around it stays narrow.

The pictures are the real program after pressing Refine, at 1440 × 900, with the band at its default
±3 esd. Within a case only the band differs. Click a picture for full size. In (c), the shades and the
key under the graph are a sketch.

### A healthy fit: corundum, a measured lab pattern

| | Today | (a) The data alone | (c) Both |
|---|---|---|---|
| Whole window, graph boxed | <img src="corundum-today-window.png" width="290"> | <img src="corundum-a-window.png" width="290"> | <img src="corundum-c-window.png" width="290"> |
| The graph | <img src="corundum-today-graph.png" width="290"> | <img src="corundum-a-graph.png" width="290"> | <img src="corundum-c-graph.png" width="290"> |
| Zoom, high angle | <img src="corundum-today-zoom.png" width="290"> | <img src="corundum-a-zoom.png" width="290"> | <img src="corundum-c-zoom.png" width="290"> |
| | Today: the band counts the smoothness. | (a): the band is wider and bumpier. | (c): today's band inside a paler one from the data alone. |

| Half-width of the ±3 esd band, % of the fitted background | Today | (a) |
|---|---|---|
| Middle value over the whole pattern | 15 % | 28 % |
| Middle value over the last tenth, 135-150° | 40 % | 53 % |

- In the full graph, today and (a) differ little until the last few degrees. The zoom shows the difference.
- In (a), the band runs off the top in the last 1° of the pattern, where few data are left to hold the curve.
  It is drawn as it would really look. Its lower edge also leaves the bottom of the graph over about a fifth of the pattern.
- "Healthy" means that this background is on average 9 % from the one a Rietveld fit of the same pattern gives,
  and 3 % below it at high angle.

### A sunken fit: a simulated crowded pattern

This is Nb₁₈W₁₆O₉₃, a large cell with hundreds of overlapping peaks. It is simulated, so the true
background is known. Over the last tenth of the pattern the true background is about 205 counts, and the
fitted one is 26. The fit converged with Rwp 5.8 %.

| | Today | (a) The data alone | (c) Both |
|---|---|---|---|
| Whole window, graph boxed | <img src="crowded-today-window.png" width="290"> | <img src="crowded-a-window.png" width="290"> | <img src="crowded-c-window.png" width="290"> |
| The graph | <img src="crowded-today-graph.png" width="290"> | <img src="crowded-a-graph.png" width="290"> | <img src="crowded-c-graph.png" width="290"> |
| Zoom, high angle | <img src="crowded-today-zoom.png" width="290"> | <img src="crowded-a-zoom.png" width="290"> | <img src="crowded-c-zoom.png" width="290"> |
| | Today: a narrow band around a wrong curve. | (a): the band opens where the data stop holding the curve. | (c): the same warning, with today's narrow band still inside it. |

| Half-width of the ±3 esd band | Today | (a) |
|---|---|---|
| Middle value over the whole pattern, % of the fitted background | 4 % | 8 % |
| Middle value over the last tenth, 29-32° | 22 counts (85 %) | 6400 counts (24 000 %) |
| Does it contain the true background over the last tenth? | At no point | At every point |

- In (a) the band leaves the bottom of the graph from about 23.6° and the top from about 26.6°. It is drawn as it would
  really look, so its true size there cannot be read from the picture.

### How much wider a healthy fit gets

I measured both bands on the same fit, for seven measured standards with this kind of background. The
band from the data alone is **1.6 to 1.9 times** as wide over the whole pattern. Over the last tenth it
is **1.6 to 2.6 times** as wide. For corundum the two figures are 1.8 and 2.3. On the sunken fit the
second figure is about 290.

These compare the two bands with the same parameters free. Corundum's (a) looks only 1.3 times wider in the
last-tenth row above. Today's graph also counts three peak-width parameters that the fit had held at its last step,
and they widen today's band there.

### The other options, without a picture

- **(b) Change nothing on screen.** The manual would say that this band can look narrow on a sunken background.
- **(e) Keep today's band and put the data-only number in the tooltip.** You would see it only by hovering over the band switch.
- **(f) Draw no band on a Pawley fit with this kind of background.** The misleading band goes, and nothing warns you.
- Dropped: (d), the data-only band on Rietveld fits too. There the structure fixes the peak heights, so
  the peaks cannot take up the background.

### Recommendation: (a)

The pictures make me surer of (a). On the sunken fit nobody could miss the warning. On corundum the
band is wider, and it stays close to the curve up to about 145°.

(c) is the runner-up. It gives the same warning in a paler shade, and it keeps the narrow band that misleads.
It also needs a key.

**What would flip it.** If corundum's band under (a) looks alarming to you, choose (c).

**One consequence of (a).** The data-only number comes from a finished fit. A reopened project does not
have it until the next Refine. How the graph fills that gap is a detail for whoever builds it.

<details>
<summary>Dark theme</summary>

| Today | (a) The data alone | (c) Both |
|---|---|---|
| <img src="corundum-today-graph-dark.png" width="290"> | <img src="corundum-a-graph-dark.png" width="290"> | <img src="corundum-c-graph-dark.png" width="290"> |
| <img src="crowded-today-graph-dark.png" width="290"> | <img src="crowded-a-graph-dark.png" width="290"> | <img src="crowded-c-graph-dark.png" width="290"> |

</details>

<sub>Claude wrote this page. rietx main at 87bb88cb1, with a throwaway local change that swaps the band.
The question is Decision 3 in the work file
<a href="https://github.com/yue-here/rietx/blob/main/docs/wp/2368-a-pawley-background-that-falls-is-shown-and-can-be-stopped.md">WP-2368</a>, raised by Claude on 2026-12-10.
Corundum is the round-robin pattern in rietx's test data. The simulation is seed 1 of the case named "crowded" there.</sub>
