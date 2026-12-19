# WP-2393 — switching a phase between Rietveld and Pawley

The Refinement window at 1440 × 900, on the fluorapatite example after one staged Rietveld fit.
The pictures are from the branch `wp2393-rietveld-pawley-switch` at `8b897de95`, with options B and C
drawn by a patch that is not in the branch. Every switch works as drawn. Written by Claude.

## What to decide

1. **Where does the switch sit?**

   - **A. In the phase's `⋯` menu.** `Rietveld` and `Pawley` are two rows with a tick on the one in
     use. The phase's title line says `Pawley` while that applies, and nothing while it is Rietveld.
   - **B. A word on every phase's title line.** The word is always there and opens a two-row menu.
   - **C. A row inside the phase.** `Method` is the first row, and one click switches. It scrolls
     away with the phase and is hidden when the phase is folded.

   Lean: A. Most projects stay on Rietveld, so the word appears only when it tells you something.
   The menu already holds what you can do to a phase. B is better if people will look for the
   switch and not think to open `⋯`.

   | | Rietveld | Pawley |
   |---|---|---|
   | **A** | <img src="a-rietveld-open-light.png" width="420"> | <img src="a-pawley-rest-light.png" width="420"> |
   | **B** | <img src="b-rietveld-open-light.png" width="420"> | <img src="b-pawley-rest-light.png" width="420"> |
   | **C** | <img src="c-rietveld-rest-light.png" width="420"> | <img src="c-pawley-rest-light.png" width="420"> |

Under Pawley the scale has no tick box, because Pawley holds it. The dot in its place explains why
when you press it. The atoms read the same way further down, as the whole windows show.

<details>
<summary>Dark theme and whole windows</summary>

| | Rietveld | Pawley |
|---|---|---|
| **A** | <img src="a-rietveld-open-dark.png" width="420"> | <img src="a-pawley-rest-dark.png" width="420"> |
| **B** | <img src="b-rietveld-open-dark.png" width="420"> | <img src="b-pawley-rest-dark.png" width="420"> |
| **C** | <img src="c-rietveld-rest-dark.png" width="420"> | <img src="c-pawley-rest-dark.png" width="420"> |

| A, the menu open under Pawley | B | C |
|---|---|---|
| <img src="window-a-light.png" width="420"> | <img src="window-b-light.png" width="420"> | <img src="window-c-light.png" width="420"> |

</details>
