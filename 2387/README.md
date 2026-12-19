# Words, buttons and icons line up: before and after

`rietx gui` on the fluorapatite example, 1440 × 900 at the default density. Crops are taken at device
scale 2 and enlarged 3 times. The thin red line is the baseline of the row's words.

You said: "The misalignment of console starting the stop button and the icon is a little janky."

Not merged: [rietx#2388](https://github.com/yue-here/rietx/pull/2388).

## What to decide

One thing: does it look right to merge?

The same fault was in most rows that put a button or an icon beside words, so all of them are fixed.
Every word in a row now shares one baseline, and an icon's middle is the capitals' middle. At the
compact and reading densities an icon is at most 0.75 px off. The bars' heights, the tab underline and
the areas that take a click are unchanged.

| | Before | After |
|---|---|---|
| Status bar during a run | <img src="bar-running-before-light.png" width="420"> | <img src="bar-running-after-light.png" width="420"> |
| Status bar after a run | <img src="bar-after-a-run-before-light.png" width="420"> | <img src="bar-after-a-run-after-light.png" width="420"> |
| Top bar, left and right ends | <img src="top-bar-before-light.png" width="420"> | <img src="top-bar-after-light.png" width="420"> |
| Tab row, left and right ends | <img src="tab-row-before-light.png" width="420"> | <img src="tab-row-after-light.png" width="420"> |
| Above a graph | <img src="graph-header-before-light.png" width="420"> | <img src="graph-header-after-light.png" width="420"> |
| An atom's row at rest | <img src="atom-row-at-rest-before-light.png" width="420"> | <img src="atom-row-at-rest-after-light.png" width="420"> |
| An atom's row during a run | <img src="atom-row-during-a-run-before-light.png" width="420"> | <img src="atom-row-during-a-run-after-light.png" width="420"> |

In the last row the label and the species jumped 2 px up when a run started and came back when it
ended. They now stay still.

The tab words stand 1 px lower than before at the default density. The small triangle after the project
name is now the chevron the workflow menu has, because the triangle was a character that sat 1 px low.

Left: at the compact density, the small chevrons after the plan's name and after the slider names sit
1 px low.

<details>
<summary>Dark theme and whole windows</summary>

| Before | After |
|---|---|
| <img src="bar-running-before-dark.png" width="420"> | <img src="bar-running-after-dark.png" width="420"> |
| <img src="bar-after-a-run-before-dark.png" width="420"> | <img src="bar-after-a-run-after-dark.png" width="420"> |
| <img src="top-bar-before-dark.png" width="420"> | <img src="top-bar-after-dark.png" width="420"> |
| <img src="tab-row-before-dark.png" width="420"> | <img src="tab-row-after-dark.png" width="420"> |
| <img src="atom-row-at-rest-before-dark.png" width="420"> | <img src="atom-row-at-rest-after-dark.png" width="420"> |
| <img src="atom-row-during-a-run-before-dark.png" width="420"> | <img src="atom-row-during-a-run-after-dark.png" width="420"> |
| <img src="window-before-light.png" width="420"> | <img src="window-after-light.png" width="420"> |
| <img src="window-panel-before-light.png" width="420"> | <img src="window-panel-after-light.png" width="420"> |

</details>
