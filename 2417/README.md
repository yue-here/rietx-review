# WP-2417 — One History tab, as a timeline, a graph or a table

One tab on the right, History, now holds every step and the agent's work. The Agent tab is gone.
It is built, on branch `wp2417-one-history-tab`. The first pictures are of a history made to be
hard to read: 60 steps with 12 tries that were left, 2 of them inside other tries, and 5 offers
from an agent. Its Rwp values are invented. The last ones are of rietx's fluorapatite example.
The page before this one compared two tabs with one:
[2417 at 0088763](https://github.com/yue-here/rietx-review/blob/0088763ff91ae303f67c11ff92c15536e9272129/2417/README.md).

## What to decide

1. **Does the Graph stay readable with this much backtracking?** The way to the current fit is
   drawn whole. The other tries from one step fold into one row, such as "3 other tries from here,
   10 steps, lowest Rwp 8.71 %". A click opens it in place, and Unfold all opens every one. A
   branch with an offer that waits, or with a note of yours, stays drawn. Nothing is deleted.

   Lean: yes. The 60 steps take 21 rows, with 5 notes and
   agent lines under them, and three lanes. Unfolded, they still take three lanes.

   | Graph, folded | Graph, the first fold open |
   |---|---|
   | <img src="heavy-graph-wide-light.png" width="420"> | <img src="heavy-graph-open-wide-light.png" width="420"> |

2. **Are Timeline, Graph and Table the right names for the three views?** Timeline opens first,
   and the window keeps your choice. A note or offer has the same row and buttons in Timeline and
   in Graph. Table has one row for each step, and a click on a heading sorts it.

   Lean: yes. Timeline says that the list is in order of time. The other two are your words.

   | Timeline, 34 rows | Table, 60 rows |
   |---|---|
   | <img src="heavy-timeline-wide-light.png" width="420"> | <img src="heavy-table-wide-light.png" width="420"> |

Two choices to know of. A fold says "lowest Rwp" and does not say "best", because the lowest Rwp is
not always the best model. A try is drawn directly under the step it left, so the Graph is not in
order of time. The Timeline is.

The whole window at 1440 × 900. The pictures above are of a taller window, to show more of each list.

<img src="heavy-window-wide-light.png" width="850">

## The small example

A plan run, an offer accepted and then left, an offer declined, a note and one later edit.

| Timeline | Graph | Table |
|---|---|---|
| <img src="small-timeline-wide-light.png" width="300"> | <img src="small-graph-wide-light.png" width="300"> | <img src="small-table-wide-light.png" width="300"> |

## The narrowest window, 382 px

| Graph, folded | Graph, a fold open | Timeline | Table |
|---|---|---|---|
| <img src="heavy-graph-narrow-light.png" width="210"> | <img src="heavy-graph-open-narrow-light.png" width="210"> | <img src="heavy-timeline-narrow-light.png" width="210"> | <img src="heavy-table-narrow-light.png" width="210"> |

| Small example: Timeline | Graph | Table |
|---|---|---|
| <img src="small-timeline-narrow-light.png" width="210"> | <img src="small-graph-narrow-light.png" width="210"> | <img src="small-table-narrow-light.png" width="210"> |

<details>
<summary>Dark theme</summary>

| Graph, folded | Timeline |
|---|---|
| <img src="heavy-graph-wide-dark.png" width="420"> | <img src="heavy-timeline-wide-dark.png" width="420"> |

| Small example: Timeline | Graph |
|---|---|
| <img src="small-timeline-wide-dark.png" width="420"> | <img src="small-graph-wide-dark.png" width="420"> |

</details>
