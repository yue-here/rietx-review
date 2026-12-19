# Your GUI list of 19 December: before and after

Four pull requests, none merged. Every picture is of `rietx gui` on public example data. "Before" is `main` at 318b7f101.

## What to decide

There are 15 questions, and each has a built answer and a lean. Reply "go with your leans", or name the exceptions, such as "A1 above, D2 no".

**Worth your attention first**

- **D2.** Three built-in plans get new names on screen, because their titles began with "Standard".
- **D3.** With Standard chosen, the plan stays in the text as comments instead of disappearing.
- **C1.** Label and species cells carry the grey "you can edit this" tint all the time, or only under the pointer.
- **C2.** The parameters panel opens 50 px wider than it needs today, so refined numbers still fit.
- **A1.** The examples sit under the five recent projects, or above them.

**Smaller**

- **A2** Show all opens in place. **A3** The list keeps 20 projects.
- **B1** Status bar 28 px tall, was 24. **B2** The maximise icon. **B3** The Refine bar stays when the panel is maximised. **B4** Compare restores the panel. **B5** A long name is cut in the legend.
- **D1** The wording "Staged (plan name)". **D4** The line a run leaves behind. **D5** No marking of changed values in the table.


## A. Start screen

The page with no project open, in a 1280 × 800 window, light theme at 2x. The projects are
copies of the two public examples under made-up names.

**Your question: does the recent list extend indefinitely?** No. rietx kept the last 12 projects
and drew all 12, which was enough to push both examples out of a 1280 × 800 window. It stores
each project's path, the date you last opened it, and its phases. A project you have moved or
deleted stays on the list as "Not found". Clicking it offers Locate… and Remove from list.

**What other programs do.** VS Code's start page and Blender's both show five recents, with a
"More..." under the list. QGIS, the nearest scientific program with a start page, keeps 20. Word
lets you set the number, and puts its templates above the recents. None of the programs read puts
its samples under an uncapped list. The table is in `docs/practice.md`.

### What changed

- The screen shows the five newest projects, then a **Show all** button with the count. The
  examples now end 581 px down the window, whether you have 6 recents or 40.
- Show all opens the rest in place, and Show fewer folds them away.
- The list keeps 20 projects instead of 12.
- A folder too long for its row is cut at its start. Its end is what tells two projects of one
  name apart.
- File › Open recent adds the folder in brackets when two projects share a name.
- A first run is unchanged: it has no recents, so the examples head the list.

| Before, 12 recents | After, 20 recents |
|---|---|
| <img src="A/before-light.png" width="420"> | <img src="A/after-light.png" width="420"> |
| <img src="A/window-before-light.png" width="420"> | <img src="A/window-after-light.png" width="420"> |

### Questions

1. **A1. Where do the examples sit?** Under the five recents, as built. Or above them, as Word puts
   its templates.
   Lean: under, because a person who comes back usually wants their own project. Both fit in the
   window either way.

2. **A2. What does Show all do?** It opens the other rows in place, as built, and the examples move
   down while it is open. Or it opens a searchable pop-up, as VS Code does.
   Lean: in place, because each row keeps its folder, its date and its ⋯ menu. ⌘K already finds a
   recent project by name.

   | After Show all |
   |---|
   | <img src="A/all-after-light.png" width="420"> |

3. **A3. How many projects does the list keep?** 20, as built. Or 50, as Word and JetBrains do.
   Lean: 20, because File › Open recent lists them all and 20 rows just fit a 720 px window.

   | File › Open recent, before | After |
   |---|---|
   | <img src="A/menu-before-light.png" width="300"> | <img src="A/menu-after-light.png" width="300"> |

### Left out

- **Pinning.** Word and QGIS have it. VS Code's and Blender's start pages do not, and Word now
  moves people to a separate Favorites list. With 20 entries, a pin saves one click.
- **A search box.** JetBrains has one, over 50 projects. ⌘K does that job here.
- **Clear the list on this screen.** It stays in File › Open recent.
- **Thumbnails of each pattern.** QGIS draws them for maps. Here it would mean reading every
  listed project each time the screen opens.

<details>
<summary>Dark theme, a first run and a larger window</summary>

| Before | After |
|---|---|
| <img src="A/before-dark.png" width="420"> | <img src="A/after-dark.png" width="420"> |

| A first run, no recents | 1440 × 900, 20 recents |
|---|---|
| <img src="A/first-run-after-light.png" width="420"> | <img src="A/window-1440-after-light.png" width="420"> |

</details>


## B. Bottom panel, status bar and compare legend

`rietx gui` on the fluorapatite example, a 1440 x 900 window at 2x, default density. Before is main at 318b7f101. After is branch `wp2387-the-bottom-panel`.

### Questions

1. **B1. How tall is the status bar?** 28 px, where it was 24. Or keep 24 and rely on the larger click area alone. In both, a button takes a click anywhere in the bar's height, as in VS Code. The bar is 32 px at reading density (was 28) and 24 at compact (was 22).
   Lean: 28, because you called the bar too narrow, and 24 px is the accessibility guideline's minimum for the button itself.

   | Before | After |
   |---|---|
   | <img src="B/2-bar-before-light.png" width="420"> | <img src="B/2-bar-after-light.png" width="420"> |
   | <img src="B/2-barright-before-light.png" width="420"> | <img src="B/2-barright-after-light.png" width="420"> |

2. **B2. Which icon maximises the panel?** Four corners that open outwards, and close inwards to restore. That is VS Code's present icon. Or an arrow up, and an arrow down to restore.
   Lean: the corners, because an arrow down also reads as "hide this panel".

   | Before | After |
   |---|---|
   | <img src="B/3-strip-before-light.png" width="420"> | <img src="B/3-strip-after-light.png" width="420"> |

3. **B3. What stays on screen while the panel is maximised?** The bar with Refine stays at the foot, with Rwp and GoF on it. Or the panel covers that bar too, and only the status bar's Stop is left.
   Lean: keep it, because you can then start a run and read its log without restoring the panel.

   | Console, maximised | History, maximised |
   |---|---|
   | <img src="B/3-console-filled-light.png" width="420"> | <img src="B/3-history-filled-light.png" width="420"> |

4. **B4. What happens to Compare while History is maximised?** The panel goes back to its size, so the curve shows on the plot. Or the panel stays, and the curve waits behind it.
   Lean: go back, because the curve is what the button is for. VS Code restores its panel in the same way when a file opens.

5. **B5. What does a long step name do to the legend?** The legend keeps its width and cuts the name. The number comes first, so it always shows, and hovering shows the whole label. Or the legend widens to the name and covers more of the plot.
   Lean: keep the width, because the other labels then never move.

   | Before | After |
   |---|---|
   | <img src="B/4-legend-short-before-light.png" width="262"> | <img src="B/4-legend-short-after-light.png" width="262"> |
   | <img src="B/4-legend-long-before-light.png" width="262"> | <img src="B/4-legend-long-after-light.png" width="262"> |

### Fixed, with nothing to decide

The tab row lay over the status bar in any project whose Console was shut in the first GUI. That GUI saved the shut height, 26 px, and the new page drew it. Such a project now opens the panel at its usual 200 px.

In a window under 480 px wide, the panel's tabs also close up, so the new button stays on screen.

| Before | After |
|---|---|
| <img src="B/1-overlap-before-light.png" width="420"> | <img src="B/1-overlap-after-light.png" width="420"> |

<details>
<summary>Dark theme and whole windows</summary>

| Before | After |
|---|---|
| <img src="B/1-window-before-light.png" width="420"> | <img src="B/1-window-after-light.png" width="420"> |
| <img src="B/3-window-before-light.png" width="420"> | <img src="B/3-history-filled-light.png" width="420"> |
| <img src="B/4-window-before-light.png" width="420"> | <img src="B/4-window-after-light.png" width="420"> |
| <img src="B/1-overlap-before-dark.png" width="420"> | <img src="B/1-overlap-after-dark.png" width="420"> |
| <img src="B/1-window-before-dark.png" width="420"> | <img src="B/1-window-after-dark.png" width="420"> |
| <img src="B/2-bar-before-dark.png" width="420"> | <img src="B/2-bar-after-dark.png" width="420"> |
| <img src="B/2-barright-before-dark.png" width="420"> | <img src="B/2-barright-after-dark.png" width="420"> |
| <img src="B/3-strip-before-dark.png" width="420"> | <img src="B/3-strip-after-dark.png" width="420"> |
| <img src="B/3-window-before-dark.png" width="420"> | <img src="B/3-history-filled-dark.png" width="420"> |
| <img src="B/3-console-filled-dark.png" width="420"> | |
| <img src="B/4-legend-short-before-dark.png" width="262"> | <img src="B/4-legend-short-after-dark.png" width="262"> |
| <img src="B/4-legend-long-before-dark.png" width="262"> | <img src="B/4-legend-long-after-dark.png" width="262"> |
| <img src="B/4-window-before-dark.png" width="420"> | <img src="B/4-window-after-dark.png" width="420"> |

</details>


## C. Parameters panel

The Parameters tab of the fluorapatite example, default density, staged-plan mode as a page
opens, 1440 × 1000 window. Before is `main` at 318b7f101. After is the pull request's branch.

### Questions

1. **C1. Should an atom's label and species carry the grey tint all the time, as the numbers do, or
   only under the pointer?** With the tint, every row shows at once what can be typed. Without
   it, the two columns stay as quiet as before and the cell has to be found.
   Lean: the tint all the time, because the panel already uses it to mean "you can edit this".

   | Before: the ⋯ menu | After: typed in the row, with a refused species |
   |---|---|
   | <img src="C/names-before.png" width="420"> | <img src="C/names-after.png" width="420"> |

2. **C2. Should the panel open 50 px wider than this table needs today, so that it still fits once
   the coordinates are refined?** A refined coordinate is longer, 0.3395(12) against 0.333333.
   With the room, a refinement never brings a sideways scroll, and the graphs start at 597 px
   in place of 647. Without it, the panel opens at 793 px and the table runs about 25 px over
   after a full structure refinement, until the project is opened again.
   In a window under about 1380 px the graphs keep some or all of it, so that none of their
   controls is cut off.
   Lean: leave the room, because the numbers you scroll for are the refined ones.

   | Before: one oxygen made anisotropic | After: the same click |
   |---|---|
   | <img src="C/width-before-window.png" width="420"> | <img src="C/width-after-window.png" width="420"> |

### What changed

**U_ij belongs to its atom.** It is drawn as the panel draws any group, one step in from the
atom: an arrow that folds it away, the name, the box that refines the whole tensor, and how many
elements are free. The box was there before, and staged-plan mode hid it behind a stage mark.
It now stays in both modes, as an atom's other boxes do.

| Before | After | After, folded, with the whole tensor refined |
|---|---|---|
| <img src="C/uij-before.png" width="300"> | <img src="C/uij-after.png" width="300"> | <img src="C/uij-after-folded.png" width="300"> |

**Label and species are typed in the row.** The record said you had asked for them to be locked.
Your words of 7 November asked for a padlock on positions and for both columns to be shown, so
nothing stood in the way. A typed name waits for Apply like a number, and ⌘Z or Revert takes it
back. A label another atom has, or a species with no form factor, is refused where you typed it.
Tab goes from the label to the species. The ⋯ keeps two items, Anisotropic ADPs and Delete.

**The sideways scroll** came from one number. A U₁₃ that is zero by symmetry of the starting
value was stored as −7 × 10⁻¹⁹ and written with 24 decimal places, which made the table 480 px
too wide. It is now written 0. In a window under about 1175 px the graphs keep their smallest
width and the table still scrolls, with the Atom column fixed. A width you drag stays yours, so
a project you have already dragged opens at that width until you double-click the divider.

**Esds that went missing after a refinement.** Not in your notes, found while testing. The panel
could read its numbers in the moment between the end of a fit and its result, and then showed the
refined values with no esds until something else changed. It now reads them again when the run
ends.

<details>
<summary>Dark theme, whole windows and closer crops</summary>

| Before | After |
|---|---|
| <img src="C/uij-before-dark.png" width="420"> | <img src="C/uij-after-dark.png" width="420"> |
| <img src="C/names-before-dark.png" width="420"> | <img src="C/names-after-dark.png" width="420"> |
| <img src="C/uij-before-window.png" width="420"> | <img src="C/uij-after-window.png" width="420"> |
| <img src="C/width-before.png" width="420"> | <img src="C/width-after.png" width="420"> |

</details>


## D. Run controls, the plan in the text, and run feedback

The fluorapatite example at 1440 × 900, from branch `wp2389-the-run-controls`. "Before" is `main` on 2026-12-19 (`318b7f101`).

### Questions

1. **D1. Does the Refine choice look right?** It reads "Standard" or "Staged (&lt;plan name&gt;)". I read "the name of the stage" as the name of the selected plan. The number of stages moved to the hover text. A long name is cut inside its brackets, the whole name is on hover, and the buttons on the right do not move. "This project's plan" is what a plan is called when it matches no built-in or saved one.
   Lean: keep.

   | | |
   |---|---|
   | Before | <img src="D/toggle-before-light.png" width="640"> |
   | After | <img src="D/toggle-after-light.png" width="640"> |
   | A plan saved under 78 characters | <img src="D/longname-after-light.png" width="640"> |

2. **D2. May three built-in plans be renamed on screen?** Their titles began with "Standard", so the choice would have read "Staged (Standard (profile only))", with the same word meaning two things. I renamed them "IUCr guidelines (profile only)", "IUCr guidelines + structure" and "IUCr guidelines + structure + magnetic moments". They follow the refinement order in McCusker et al. 1999, the guidelines of the IUCr's powder diffraction commission. Python names are unchanged.
   Lean: the new titles. Their magnetic step is rietx's own, not the guidelines'. The alternative is a title from the content, such as "Profile only".

3. **D3. With Standard chosen, the plan stays in the text as comments. Is that the right half of your sentence?** You said "disappear or be commented out". As comments it is plainly off, it is not lost, and selecting the lines and pressing `⌘/` turns it back on. The button follows the text, and the text follows the button. The file format did not change.
   Lean: comments. The alternative, the block gone, is shorter but leaves no way back from the text.

   | Before, As ticked chosen | After, Standard chosen |
   |---|---|
   | <img src="D/text-before-light.png" width="420"> | <img src="D/text-after-light.png" width="420"> |

4. **D4. Does the line a run leaves say the right things?** Before, the status bar's words were on screen for about 0.15 s and then it was empty. Now the button reads "Refining…" and the bar says what is running for at least half a second. The result is drawn at once, and the next Refine need not wait. Then one line stays until the next run. The largest shift is the biggest change of a free parameter in units of its esd, the number GSAS-II reports at the end of a job. Hovering names the parameter. GUIs outside the field do the same: hold a short state briefly, then leave a result that stays.
   Lean: keep. "No value changed" is an exact comparison, not a tolerance.

   | | Before | After |
   |---|---|---|
   | While it runs | about 0.15 s on screen | <img src="D/refining-after-light.png" width="420"><br><img src="D/running-after-light.png" width="420"> |
   | First refine | <img src="D/first-before-light.png" width="300"> | <img src="D/first-after-light.png" width="420"> |
   | Nothing changed | <img src="D/still-before-light.png" width="300"> | <img src="D/still-after-light.png" width="420"> |
   | After an edit to a | <img src="D/moved-before-light.png" width="300"> | <img src="D/moved-after-light.png" width="420"> |
   | Stopped | not checked | <img src="D/stopped-after-light.png" width="420"> |
   | Failed | not checked | <img src="D/failed-after-light.png" width="420"> |

5. **D5. Should the Parameters tab also mark the values a run moved?** This is a drawing and is not built. A pale tint would sit behind each moved value until the next run, with no motion. Debuggers mark changed variables this way. A refine usually moves every free parameter, so most runs would tint every ticked row and say little.
   Lean: no. The status line already names the largest shift.

   | Now | With the mark (drawing) |
   |---|---|
   | <img src="D/params-plain-light.png" width="420"> | <img src="D/params-marked-light.png" width="420"> |

<details>
<summary>Dark theme and whole windows (the changed parts are boxed)</summary>

| Before | After |
|---|---|
| <img src="D/window-before-light.png" width="420"> | <img src="D/window-after-light.png" width="420"> |
| <img src="D/window-before-dark.png" width="420"> | <img src="D/window-after-dark.png" width="420"> |
| <img src="D/toggle-before-dark.png" width="420"> | <img src="D/toggle-after-dark.png" width="420"> |
| <img src="D/text-before-dark.png" width="420"> | <img src="D/text-after-dark.png" width="420"> |
| | <img src="D/refining-after-dark.png" width="420"> |
| | <img src="D/longname-after-dark.png" width="420"> |
| <img src="D/first-before-dark.png" width="420"> | <img src="D/first-after-dark.png" width="420"> |
| <img src="D/still-before-dark.png" width="420"> | <img src="D/still-after-dark.png" width="420"> |
| <img src="D/moved-before-dark.png" width="420"> | <img src="D/moved-after-dark.png" width="420"> |
| | <img src="D/running-after-dark.png" width="420"> |
| | <img src="D/stopped-after-dark.png" width="420"> |

</details>
