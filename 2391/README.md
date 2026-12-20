# Watching an agent refine, now with series

Not merged: [rietx#2381](https://github.com/yue-here/rietx/pull/2381).

`rietx gui --watch PATH` opens the ordinary window on work another Python process does, and changes nothing. New since the last version of this page: give it a folder, and it draws a series. The pictures show a series of twelve patterns made from the fluorapatite example that ships with rietx, its peaks shifted a little further in each. A second process ran it while the window was open.

## A series while it runs

| Pattern | Trends |
|---|---|
| <img src="series-1-running-pattern.png" width="420"> | <img src="series-2-running-trends.png" width="420"> |
| Map | The list: each file, its place, its axis value, and who gave them |
| <img src="series-3-running-map.png" width="420"> | <img src="series-4-running-patterns.png" width="420"> |

## The same series when it ends

| Run | One pattern and its fit |
|---|---|
| <img src="series-5-ended-run.png" width="420"> | <img src="series-8-ended-pattern.png" width="420"> |
| Trends | Map |
| <img src="series-6-ended-results.png" width="420"> | <img src="series-7-ended-map.png" width="420"> |
| Stopped from this window | The other process crashed |
| <img src="stopped-5-ended-run.png" width="420"> | <img src="crashed-5-ended-run.png" width="420"> |

## A single fit in a project

The status bar counts a stage as it starts, and the curve arrives as it ends. So it now says which stage the curve is of: "… (3/6), showing stage 2".

| Running | Looking back at an older step |
|---|---|
| <img src="fit-3-running.png" width="420"> | <img src="fit-5-older-step.png" width="420"> |

A run with no view of its own, such as one fit of a batch, shows its name, its state and its last curve. A joint fit (one model refined against several patterns at once) records no curve, so it shows its name and state.

## What to decide

1. **What a series writes to disk.** A series has always recorded itself in a folder under `.rietx/runs/`. That record held the curve of the last stage alone, so no window could draw the other patterns. I added new files beside it: the list of patterns, each pattern's values and esds, and each pattern's points and fit, thinned for drawing. No existing file changed, an older rietx still reads the folder, and a project's own saved files are untouched. Switching recording off leaves none of them. If one cannot be written, the series carries on without them.

   | | Laboratory pattern, 5753 points | Synchrotron pattern, 59 498 points |
   |---|---|---|
   | Time per pattern | 7 ms, 1.6 % of the fit | 25 ms, 5.1 % of the fit |
   | Disk, 100 patterns | 17 MB | 10 MB |
   | Disk, 1000 patterns | 170 MB | 100 MB |

   The share of time is against the quickest fit there is, one stage per pattern, so a real series pays less. rietx's own limit for recording is 5 %. rietx deletes runs older than a week once the folder passes 1 GB.
   The other choice is to write the values and no curves. Trends would still fill, and Pattern and Map would stay empty.
   Lean: keep the curves, because you said you scroll through the fits after a series ends.

2. **A series recorded inside a project keeps its values and no curves.** You ruled on 2026-12-16 that a project saves a series without curves. I read that as covering this record too, because a project's run folders are never deleted. So a series you run in one GUI window, watched from another, fills Trends and the tables, and its Pattern and Map stay empty.
   Lean: keep it so. Say if you would sooner have the curves there.

3. **What the option is called.** `--watch` takes a project or a folder. It matches `rietx watch`, which lists and draws runs today. `--view` and `--follow` say less. `--read-only` is taken: on `rietx watch` it also removes Stop.
   A crystallographer could not take "watch" for a refinement term, and an agent that knows `rietx watch` will guess it right.
   Lean: `--watch`.

4. **How the window shows that it only watches.** The top bar is tinted and starts with an eye and the word Watching. Controls that edit are gone.
   Lean: keep the tint, because an editing window and this one can sit side by side.

## Kept as built, unless you say otherwise

- A click on an older step stops the window from following, and `Back to live` follows again. Grafana, VS Code Live Share and Figma work this way.
- `Open a working copy` stays in the top bar of a project's window.
- While a series runs, the graph shows the pattern being fitted, as your own Series window does. That pattern has no fit yet, so only its points are drawn. A click on a finished row shows its fit and holds it.

## Not built

- A note from this window to the agent. You ruled it is the most this window should send, so it is listed as later work.
- A batch has no list of its own. The window shows the newest run. `rietx watch` lists them all.
