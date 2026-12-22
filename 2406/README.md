# WP-2406 — what the graph calls a curve that no fit gave

The refinement window at 1440 × 900 on the shipped fluorapatite example. It was fitted once, then the a axis was lengthened by 0.04 % and the edit applied. The build is draft PR 2500 of rietx.

## What to decide

1. **What should the Pattern graph call a calculated curve when no fit gave its values?** The window now draws the curve of whichever history step you move to, by `Make current` or `⌘Z`. A step that ran a fit is drawn as `Last fit`, as before. A step that only edited a value was never fitted, so `Last fit` would be untrue there. The word stands in the title, in the plot's key and in the status bar's readout. Lean: **A**, because the window already uses that word for the same state.

   **Source.** WP-2406, filed on 20 December by a Claude session from your ruling of 19 December that the redraw is a separate change.

   **Why it matters.** Moderate. With the wrong word, a person who steps back past an edit could take an Rwp of 22 % for a bad refinement when nothing was refined. Everyone who uses `⌘Z` past an edit sees it.

   | A fitted step, unchanged | A. `Current values` |
   |---|---|
   | <img src="fit-light.png" width="420"> | <img src="a-light.png" width="420"> |

   | B. `Calculated` | C. `Not refined` |
   |---|---|
   | <img src="b-light.png" width="420"> | <img src="c-light.png" width="420"> |

   - **A, `Current values`.** The curve is the pattern at the values now in Parameters. A window that watches an agent's project already says this when the agent edits a value (built in WP-2391, not yet put to you). It matches History, which marks the step `current`. It is the longest of the three. The key had to grow from 112 to 132 px on every pattern, or the word was cut to `Current val…`.
   - **B, `Calculated`.** This is the field's word for the curve: TOPAS, GSAS-II, FullProf and the powder CIF dictionary all use it or `calc` (from memory, not looked up again). It is also their word for a fitted curve, so it does not say that no fit was run. The key keeps its width.
   - **C, `Not refined`.** It says outright what is missing, and the key keeps its width. The graph already says `Preview, not refined` while a slider is moved. The two then meet in one line, as the third picture below shows.

   With a slider moved from that step, the title compares the preview with the step:

   | A | B | C |
   |---|---|---|
   | <img src="a-preview-light.png" width="280"> | <img src="b-preview-light.png" width="280"> | <img src="c-preview-light.png" width="280"> |

   One case needs no picture. Press `Apply` on a further edit from that step, and the curve on screen stays as it was, now one step behind the values. The title then names the step it was drawn for, `Step n0007`, as the watching window names an older step. That holds whichever word you pick. Say so if you want it otherwise.

   **Confidence.** A lean. The choice turns on whether the word must say that no fit was run. A says whose values these are and leaves the missing fit to be inferred. If you think people will miss that, C is the pick. Changing the word later is one line of code.

<details>
<summary>Dark theme and whole windows</summary>

| A | B | C |
|---|---|---|
| <img src="a-dark.png" width="280"> | <img src="b-dark.png" width="280"> | <img src="c-dark.png" width="280"> |

| The fitted step | The edited step, A |
|---|---|
| <img src="window-fit-light.png" width="420"> | <img src="window-a-light.png" width="420"> |

The edited step in the dark theme:

<img src="window-a-dark.png" width="640">

</details>
