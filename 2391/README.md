# The rietx window as a live viewer: what you would see

`rietx gui --watch fap.rex`, at 1440 × 900, on the fluorapatite example that ships with rietx. A second Python process refines the project while the window is open. The "before" pictures are main at `b3325c217`. The example sat in a scratch folder, and the pictures show that folder as `/data`.

Not merged: [rietx#2381](https://github.com/yue-here/rietx/pull/2381).

## What to decide

Five questions, each with a built answer and a lean. Reply "go with your leans", or name the exceptions, such as "2 no tint".

**Known slip, being fixed:** when you look back at an older step, the graph's legend still says "Last fit". It will name the step, as the title does.

1. **What the option is called.** The window starts with `rietx gui --watch my_sample.rex`. The word matches `rietx watch`, which does the same job today. `--view` and `--follow` say less. `--read-only` is taken: on `rietx watch` it also removes Stop, and here Stop stays.
   Lean: `--watch`.

2. **How the window shows that it only watches.** The top bar is tinted and starts with an eye and the word Watching. The workflow menu, the File menu, the Interactive tab and the Refine row are gone. Values stay readable and cannot be typed in. Without the tint, the eye and the word are the only marks.
   Lean: keep the tint, because an editing window and this one can sit side by side.

   | Before: the ordinary window on the same project | After |
   |---|---|
   | <img src="top-before-light.png" width="420"> | <img src="top-after-light.png" width="420"> |

3. **Looking at an older step.** History gets a Show button on each step. Pressing it draws that step in every panel, and the window stops following. The graph's title then names the step. The bar counts what has landed since, and Back to live follows again. Grafana, VS Code Live Share and Figma work this way. The other choice is to jump back to the newest step whenever one lands, which takes the page away from someone reading it.
   Lean: stay, as built.

   | Following | Looking back |
   |---|---|
   | <img src="top-after-light.png" width="420"> | <img src="top-back-light.png" width="420"> |
   | | <img src="history-back-light.png" width="420"> |

4. **Stop stays.** You did not ask for it. It is the status bar's own Stop. A press opens one line, "Stop the other process's fit", and the second press stops it. In the agent's process the fit raises an error, and the finished stages are kept.
   Lean: keep it, because `rietx watch` has it and a runaway fit needs it.

   <img src="stop-crop-light.png" width="420">

5. **Open a working copy.** The button starts an ordinary window on a copy of the project, as `rietx watch` does today. You can try something there while the agent carries on.
   Lean: keep it in the top bar.

## What `rietx watch` still does that this window does not

- It lists every run under a folder, and follows whichever is newest.
- It shows a fit made without a project, and a series or joint fit. A bare fit records its curve and statistics and no model, so the Parameters, History and Report tabs would be empty here.
- It serves with no Stop at all (`--read-only`).

`rietx watch` is unchanged.

## What an ordinary window does today

Opened on a project an agent has fitted, the ordinary window draws only the measured points, and it writes a line into the project's history. The new window draws the fit and writes nothing.

## What the window cannot show yet

- The reason a fit failed. The status bar says "Last fit failed", because rietx records that state and not the message. The agent's own output has it.
- Correlations, and esds on distances and phase fractions. They need the covariance, which stays in the agent's process. Each refined parameter's esd is there.

## Whole windows

The box marks the part each crop shows.

| Before | After |
|---|---|
| <img src="window-before-light.png" width="420"> | <img src="window-after-light.png" width="420"> |
| What `rietx watch` shows today: <img src="watch-before-light.png" width="420"> | Looking back: <img src="back-after-light.png" width="420"> |
| | Before the agent has made the project: <img src="waiting-after-light.png" width="420"> |

<details>
<summary>Dark theme</summary>

| Before | After |
|---|---|
| <img src="window-before-dark.png" width="420"> | <img src="window-after-dark.png" width="420"> |
| <img src="watch-before-dark.png" width="420"> | <img src="back-after-dark.png" width="420"> |
| <img src="report-after-dark.png" width="420"> | <img src="stop-after-dark.png" width="420"> |
| | <img src="waiting-after-dark.png" width="420"> |

</details>
