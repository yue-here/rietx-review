# Room for the agent list, and an agent that has gone quiet

Not merged: [rietx#2446](https://github.com/yue-here/rietx/pull/2446), built from commit `8ea19a962`.

These are the three designs you approved on 2026-12-21 ("Go with your leans"), built. The window shows the GSAS-II fluorapatite tutorial pattern that ships with rietx. An agent has proposed "A zero shift", which waits for you. Two of your notes and the agent's last word follow it. The agent last spoke 6.5 minutes before each picture. "Before" is `main`, and "After" is the branch. Each picture is the whole window, light theme.

## What to decide

1. **Do the three built items look right?** Nothing merges until you have seen them.

   **A short window shows one pane.** At 800 × 800 with the Console open, the Agent list was 47 px high. The waiting row and its Accept button were out of sight. Now the window is too short for both panes at their minimum heights, so the graphs show alone. The status bar names the waiting proposal. The model toggle in the top bar switches to the model, and the graphs toggle switches back.

   | Before | After: the graphs | After: the model toggle pressed |
   |---|---|---|
   | <img src="800x800-console-before.png" width="300"> | <img src="800x800-console-after.png" width="300"> | <img src="800x800-console-switched-after.png" width="300"> |

   **The head says how old its words are.** After a minute without news it reads "Agent is working, last heard 6 min ago". A comma joins the two, because your rule of 2026-12-09 puts no centre dot between two facts. The brief's example had a dot.

   **A waiting row scrolled out of the list is named on the status bar.** It uses the same words as when the Agent tab is off screen: "Agent proposes: A zero shift". A click on them scrolls the row into view. Here sixteen notes have pushed the row above the list's top edge.

   | Before | After |
   |---|---|
   | <img src="800x1135-outofview-before.png" width="420"> | <img src="800x1135-outofview-after.png" width="420"> |

   Lean: as built.

2. **The status bar cuts its right end at 800 px wide.** When the agent's words show, "2 findings" is cut to "indi". `main` does the same with the Agent tab off screen. The branch only shows the words more often. The run line takes up to half the bar, and the agent's words up to 45 %. The findings count gets what is left, 23 px here, where it needs about 60.
   Option A: the agent's words give way first and end in "…", so the findings count stays whole. Option B: the run line gives way first. Option C: leave it.
   Lean: A. The run line already ends in "…", and the findings count is the bar's one fixed readout.

   | `main`, Agent tab off screen | Branch, short window |
   |---|---|
   | <img src="800x1135-offscreen-before.png" width="420"> | <img src="800x800-console-after.png" width="420"> |

3. **WP-2409's second item, the series graphs under `--watch`, is not covered by the ruling.** At 1228 × 900 the graphs get about 440 px and the run table about 780 px. Nothing is built for it. Should it get a design of its own, or close with this WP?
   Lean: a design of its own, with pictures, in a later session.

<details>
<summary>The other sizes: both panes still show</summary>

The model now keeps a measured minimum height: one waiting row with its buttons, the note box and the action bar, 405 px at the default density. So at 800 × 800 with the Console shut, the split moves from 367 / 367 to 330 px for the graphs and 405 px for the model. At 800 × 1135 and 968 × 1135 nothing moves.

| Size | Before | After |
|---|---|---|
| 800 × 800, Console shut | <img src="800x800-shut-before.png" width="300"> | <img src="800x800-shut-after.png" width="300"> |
| 800 × 1135 | <img src="800x1135-shut-before.png" width="300"> | <img src="800x1135-shut-after.png" width="300"> |
| 968 × 1135 | <img src="968x1135-shut-before.png" width="300"> | <img src="968x1135-shut-after.png" width="300"> |

</details>
