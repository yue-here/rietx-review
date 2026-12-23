# WP-2401 — the window says what an attached agent sees

The refinement window at 1440 by 900 with the fluorapatite example that ships with rietx. An
agent on the same computer is attached. The build is from commit `df2a04879`, rietx pull request
[2537](https://github.com/yue-here/rietx/pull/2537).

A coding agent attached to the window can read the 2θ range you have zoomed to and what you have
selected, so you can ask it "What is this peak?" This follows Claude Code's VS Code extension. It
names what it sends, an X drops one selection, and a setting turns it off for good.

## What to decide

1. **Is the status bar the right place for this line?** It is there because an atom is on screen
   only while the Parameters tab is up, and the Agent tab is then hidden. The other place is the
   head of the Agent tab, beside the words that say an agent is attached. You would then see the
   line only after leaving your selection. Lean: the status bar.

   | Something selected | After a click on the × |
   |---|---|
   | <img src="bar-selected-light.png" width="480"> | <img src="bar-withheld-light.png" width="480"> |

   The × withholds the range and the selection until you zoom elsewhere or select something else.
   The line is absent when no agent is attached. A click on its words opens Settings, where the
   last row turns the view off for good:

   <img src="settings-light.png" width="420">

<details>
<summary>Dark theme and whole windows</summary>

| Something selected | After a click on the × |
|---|---|
| <img src="bar-selected-dark.png" width="480"> | <img src="bar-withheld-dark.png" width="480"> |

<img src="settings-dark.png" width="420">

| Light | Dark |
|---|---|
| <img src="window-selected-light.png" width="480"> | <img src="window-selected-dark.png" width="480"> |

</details>
