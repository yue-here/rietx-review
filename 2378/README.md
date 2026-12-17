# WP-2378: every screen of the rebuilt GUI, beside the prototype

This page is the swap's fourth condition: you look at every screen of the rebuilt page before
it replaces today's GUI. Three things are asked of you. Look at the 44 screens below,
each beside the prototype's screen where one exists. Answer the six questions under What to
decide. After that, the swap's pull request comes to you for approval, because it deletes
today's page and its panels.

The pictures are of the rebuilt page served at `/next`, in a 1440 × 900 window, light theme.
Whole windows are shown at that size, and close-ups at twice it. The data is the fluorapatite
example (the GSAS-II tutorial's lab Cu Kα pattern), fitted with the default staged plan. The
Series screens use 13 patterns simulated from that fitted model: a heating ramp from 25 to
325 °C with the cell growing about 1e-5 per kelvin, and Poisson noise. The tree is
`origin/wp2378-gaps-params-plan` at 2f046b8c6 (main with gap groups 1 and 2), with its GUI
built from source. Two open pull requests change a few screens; those are shown separately,
from their own branches: #2320 at 6615d818b and #2317 at cafa8e5f9. The prototype is the
workshop's, frozen on 8 November 2026.

## What to decide

1. **Where should the › pan button sit?** (PR #2319, merged; inventory row 49.) Zoomed in,
   ‹ and › move the view sideways. The prototype puts › in the plot's lower-right corner. The
   plot's right margin here is about 23 px, narrower than a button. So › stands just before the
   axis's "°2θ" label, about 60 px in from the corner. ‹ sits in the lower-left corner, as
   drawn. Option A: keep it as built. Option B: widen the plot's right margin by about a button's
   width (roughly 30 px) on every Pattern graph, so › fits in the corner. Option C: shrink the button to the prototype's
   smaller bordered box, which the builder declined under `gui/STYLE.md` principle 9 (the icon
   buttons share one size).
   Lean: A, because the button stays beside the axis it moves along and no plot loses width.

   | New page (› boxed) | Prototype |
   |---|---|
   | <img src="q1-corner-new.png" width="420"> | <img src="q1-corner-proto.png" width="420"> |

   <img src="q1-window-new.png" width="640">

2. **Should a stage number replace every tickbox in Parameters, or only the groups' boxes?**
   (PR #2318, inventory row 97.) With Staged plan chosen in the action bar, each group's box
   shows the number of the plan stage that frees it, and a click opens that stage in the Plan
   tab. As built, only the group heads (Cell, Size and strain, and the Position, Occ and Biso
   heads of the atom table) carry a number. The rows and the atom cells keep their tickboxes.
   The prototype puts a number, or a dash, on every row and cell too. Option A: groups only, as
   built. Option B: every box, as the prototype draws it. Staged plan is the default choice, so
   under B the default Parameters panel shows no tickbox at all.
   Lean: A, because a person can still tick a single row without first switching to As ticked.

   | New page (groups only) | Prototype (every row) |
   |---|---|
   | <img src="q2-params-new.png" width="420"> | <img src="q2-params-proto.png" width="420"> |

   <details>
   <summary>Whole windows</summary>

   | New page | Prototype |
   |---|---|
   | <img src="q2-window-new.png" width="420"> | <img src="q2-window-proto.png" width="420"> |

   </details>

3. **Is this the layout for an anisotropic atom's U^ij rows?** (PR #2318, inventory row 130;
   the prototype draws no ADPs.) Ticking Anisotropic ADPs in an atom's menu opens its U^ij rows
   under the atom. There is one row per independent component, labelled by the component it
   moves (here U₃₃ and U₁₂ for Ca1 on its 4f site, in Å²). A last line states the components
   the site symmetry ties: U₁₁ = U₂₂ = 2U₁₂, U₁₃ = U₂₃ = 0. The atom's Biso then shows a
   padlock, because the tensor replaces it. This is the way the Cell group folds its held edges
   (a = b, α = β = 90°, γ = 120°). Option A: as built. Option B: one row per atom with all six
   U^ij in columns, as a CIF loop lists them, the tied ones greyed. Option C: the tensor only in
   the atom's popover, with one summary row in the table.
   Lean: A, because it is the panel's own fold and shows only what can move.
   Seen in the picture: no plan stage frees the U^ij rows, so they carry tickboxes and no stage
   number.

   | Close-up (Ca1's U^ij rows) | Whole window (region boxed) |
   |---|---|
   | <img src="q3-uij-new.png" width="420"> | <img src="q3-window-new.png" width="420"> |

4. **Where should the Map say that it is recomputing fits?** (PR #2317, pending.) A series
   saved with its project comes back when the project opens. The Map then redraws each
   pattern's fit in slices of about a second, and its title counts the fits done: "Recomputing fits 5
   of 13…". At 1440 px the Map's own controls take the title line, so the words show as
   "fap_025C Rec…". Option A: keep the words in the title and shorten them, for example
   "Fits 5/13". Option B: put the count in the status bar, where a running series already
   reports "fap_025C (1/13)" beside Stop (screen 43). Option C: keep it as built.
   Lean: B, because the status bar is where the window reports work in progress, and it has
   room.

   | Map title, reopened project (boxed) | Whole window |
   |---|---|
   | <img src="q4-map-title.png" width="420"> | <img src="q4-map-window.png" width="420"> |

5. **How should the Patterns step say that a saved series did not come back?** (PR #2317,
   pending.) Here the project's saved series was written in a newer format, which this build
   refuses to read. The Patterns step shows one line in the warning colour, under More
   settings: "the saved series is in series format 2, written by another version of rietx;
   this one reads 1. The rest of the project is open, and the series is left on disk as it
   is". It starts in lower case and ends without a full stop. Option A: as built. Option B:
   the same words as a sentence, placed above the empty list, since it explains why the list
   is empty. Option C: a toast when the project opens, plus the line.
   Lean: B, because the reader meets "No patterns yet" first and the reason belongs beside it.
   Seen in the picture: the Pattern graph and the series strip still show the last run's fit
   of fap_025C while the list is empty. Not investigated here.

   | Patterns step (line boxed) | Whole window |
   |---|---|
   | <img src="q4-note.png" width="420"> | <img src="q4-note-window.png" width="420"> |

6. **Check the visual values the builders settled under `gui/STYLE.md` and the prototype.**
   Each was settled by a written rule or the prototype and is listed in its WP-2378 handover
   entry. Reverse any you disagree with.

   | Group | What was settled | Grounds | Where to look |
   |---|---|---|---|
   | G1 | Export's labels Pattern plot (PNG)… and Structure image (PNG)…, after the server's files and before Console as a Python script | the prototype's label and order | screen 17 |
   | G1 | Structure image is greyed with no phase and outside Refinement; its tooltip says why | the G1 entry | screen 17 |
   | G1 | A chosen candidate's key entry `#n` follows the compared node and precedes Preview; its swatch is a full-height line in the chosen lines' ink | the prototype's key | screen 36 |
   | G1 | A hovered candidate's lines are dashed | STYLE § Interaction rule 9 (a hover previews the click) | screen 36 |
   | G1 | ‹ › take the icon-button size, pan by half the view, stop at the pattern's ends, and keep their place hidden where they cannot move | STYLE principle 9; the prototype's step | question 1 |
   | G1 | The empty Pattern graph's Refine is an outlined button, since the action bar holds the window's one filled button | the G1 entry | not photographed |
   | G2 | A selected atom row takes the selection tint the Candidates and Series tables use | one register for selection | not photographed |
   | G2 | The U^ij rows are ordinary rows with the cell's fold line | STYLE § Type (held rows fold) | question 3 |
   | G2 | A stage's Fix row has its own + Add, shown only while the stage fixes something | the prototype draws the Fix row only then | screen 10 |
   | G3 | The project name's tooltip: the project's path, then "FAP.XRA, 5753 points" on a second line | the first GUI's words | not photographable (a browser tooltip) |
   | G3 | Each ? box's foot reads "Show all commands ⌘K" in the muted colour | the palette command's own label | pending screen 22 |
   | G3 | Series columns "2θ" ("15.0–130.0°") and "σ" ("file" or "Poisson") | the first GUI's words | pending screen 41 |
   | G3 | Palette labels take VS Code's "File: Open…" form; a graph's commands are listed only while it shows; one Undo and one Redo; no Save command, since settings save as they change | VS Code; STYLE (no Save) | pending screen 21 |

Two calls wait on you elsewhere and are not visual. Inventory row 104: where a plan saved
under its own name should live, in rietx's settings folder (every project on the machine sees
it) or in the project (WP-2378's G2 entry). PR #2320: whether ⌘Z should also undo an edit
that is already a history node, by moving back to its parent node (the PR's last section).

## Every screen

14 of the 44 screens depart from the prototype somewhere, and each says what and
why in its line. "Matches" means no difference was seen at this size; it is not a diff.
"Not checked why" means the reason is not in WP-2378's records and was not looked for.

### Start

**01. Start screen, no project open.** Departs: no wordmark or version on the left (the wordmark was dropped by your ruling of 2026-11-10, inventory row 3; the version is in Settings). The examples carry their full titles and descriptions where the prototype has short names.

| New page | Prototype |
|---|---|
| <img src="new-01-start.png" width="420"> | <img src="proto-01-start.png" width="420"> |

**02. New project.** Departs: Where is a text box with Browse…, where the prototype offers a folder menu. The reason is not recorded in WP-2378.

| New page | Prototype |
|---|---|
| <img src="new-02-new-project.png" width="420"> | <img src="proto-02-new-project.png" width="420"> |

**03. A project opened, never fitted.** New page only: the prototype opens the example already fitted.

| New page | Prototype |
|---|---|
| <img src="new-03-opened-unfitted.png" width="420"> | no prototype screen |

### Refinement: the graphs

**04. The whole window after a staged fit.** Departs: the action bar's middle choice is As ticked where the prototype has One cycle. The Linear and Square root switch is off the title line; the √ at the top of the intensity axis is that control. Parameters has no Extinction row and no User variables link (variables wait on a server route, inventory row 94). Group boxes show stage numbers: question 2.

| New page | Prototype |
|---|---|
| <img src="new-04-refinement.png" width="420"> | <img src="proto-04-refinement.png" width="420"> |

**05. Pattern graph, zoomed.** Departs: › stands about 60 px inside the plot's lower-right corner: question 1.

| New page | Prototype |
|---|---|
| <img src="new-05-pattern-zoomed.png" width="420"> | <img src="proto-05-pattern-zoomed.png" width="420"> |

**06. Peaks graph.** Departs: six windows in two columns, where the prototype draws three. The reason is not recorded in WP-2378.

| New page | Prototype |
|---|---|
| <img src="new-06-peaks.png" width="420"> | <img src="proto-06-peaks.png" width="420"> |

**07. Background graph.** Departs: the Type switch offers Chebyshev and P-spline; the prototype also offers Points. Not checked why.

| New page | Prototype |
|---|---|
| <img src="new-07-background.png" width="420"> | <img src="proto-07-background.png" width="420"> |

**08. Structure graph.** Departs: the default drawing shows PO₄ tetrahedra on balls, where the prototype shades Ca-centred polyhedra. The new page follows the rule it shares with `render_structure` (the manual's figures page).

| New page | Prototype |
|---|---|
| <img src="new-08-structure.png" width="420"> | <img src="proto-08-structure.png" width="420"> |

### Refinement: the model panel

**09. Interactive tab.** Matches.

| New page | Prototype |
|---|---|
| <img src="new-09-interactive.png" width="420"> | <img src="proto-09-interactive.png" width="420"> |

**10. Plan tab.** Departs: stages are named by the plan's own ids (scale_bkg, disp, …) where the prototype titles them in words (Scale and background, …). Never freed is a list of chips, where the prototype writes a sentence. This shot follows a second Refine, so the closing One stage row carries the Rwp.

| New page | Prototype |
|---|---|
| <img src="new-10-plan.png" width="420"> | <img src="proto-10-plan.png" width="420"> |

**11. Text tab.** Matches.

| New page | Prototype |
|---|---|
| <img src="new-11-text.png" width="420"> | <img src="proto-11-text.png" width="420"> |

**23. Value popover (click a value).** The prototype's counterpart was not photographed. The = button is missing (inventory row 94, blocked).

| New page | Prototype |
|---|---|
| <img src="new-23-value-popover.png" width="420"> | no prototype screen |

**24. Atom menu (right-click an atom row).** Prototype counterpart not photographed.

| New page | Prototype |
|---|---|
| <img src="new-24-atom-menu.png" width="420"> | no prototype screen |

**25. U^ij rows under an anisotropic atom.** No prototype: question 3.

| New page | Prototype |
|---|---|
| <img src="new-25-uij-rows.png" width="420"> | no prototype screen |

**26. Instrument menu.** Prototype counterpart not photographed.

| New page | Prototype |
|---|---|
| <img src="new-26-instrument-menu.png" width="420"> | no prototype screen |

**27. Instrument editor (Source and geometry…).** Prototype counterpart not photographed.

| New page | Prototype |
|---|---|
| <img src="new-27-instrument-editor.png" width="420"> | no prototype screen |

**28. Phase menu.** Prototype counterpart not photographed.

| New page | Prototype |
|---|---|
| <img src="new-28-phase-menu.png" width="420"> | no prototype screen |

**29. Change space group.** Prototype counterpart not photographed.

| New page | Prototype |
|---|---|
| <img src="new-29-space-group.png" width="420"> | no prototype screen |

**30. Plan menu.** Departs: the presets carry their titles (Lab diffractometer (one pass), …). Save as new plan… is missing (inventory row 104, waits on you), and so is Delete this plan, since a project has one plan.

| New page | Prototype |
|---|---|
| <img src="new-30-plan-menu.png" width="420"> | <img src="proto-30-plan-menu.png" width="420"> |

### Refinement: the bottom panel

**12. Console.** Matches.

| New page | Prototype |
|---|---|
| <img src="new-12-console.png" width="420"> | <img src="proto-12-console.png" width="420"> |

**13. History, Graph view.** New page adds the Graph view beside the Table view (WP-2211 ruling 5).

| New page | Prototype |
|---|---|
| <img src="new-13-history-graph.png" width="420"> | <img src="proto-13-history-graph.png" width="420"> |

**14. History, Table view.** The prototype's History is this table.

| New page | Prototype |
|---|---|
| <img src="new-14-history-table.png" width="420"> | no prototype screen |

**15. Report.** New page only: the report is a bottom tab (your ruling of 2026-11-11, WP-2214 question 2).

| New page | Prototype |
|---|---|
| <img src="new-15-report.png" width="420"> | no prototype screen |

### Menus, dialogs and help

**16. File menu.** Departs: no Show in Finder. Not checked why.

| New page | Prototype |
|---|---|
| <img src="new-16-file-menu.png" width="420"> | <img src="proto-16-file-menu.png" width="420"> |

**17. File › Export.** Adds Structure image (PNG)… (inventory row 79) and a greyed Series table (CSV)….

| New page | Prototype |
|---|---|
| <img src="new-17-file-export.png" width="420"> | <img src="proto-17-file-export.png" width="420"> |

**18. Workflow menu.** Matches. Unbuilt workflows say "not built yet" where the prototype says "placeholder".

| New page | Prototype |
|---|---|
| <img src="new-18-workflow-menu.png" width="420"> | <img src="proto-18-workflow-menu.png" width="420"> |

**19. Settings.** Departs: Theme has Match system, Light and Dark, and the version shows (inventory rows 4 and 10). Density and Numbers are absent. Not checked why.

| New page | Prototype |
|---|---|
| <img src="new-19-settings.png" width="420"> | <img src="proto-19-settings.png" width="420"> |

**20. Keyboard shortcuts (?).** New page only (inventory § Keys).

| New page | Prototype |
|---|---|
| <img src="new-20-keys.png" width="420"> | no prototype screen |

**21. Command palette (⌘K).** New page only (inventory § Command palette). PR #2320 fills it: see the pending section.

| New page | Prototype |
|---|---|
| <img src="new-21-palette.png" width="420"> | no prototype screen |

**22. A ? box.** Matches. PR #2320 adds Show all commands ⌘K at its foot.

| New page | Prototype |
|---|---|
| <img src="new-22-help-box.png" width="420"> | <img src="proto-22-help-box.png" width="420"> |

### Peaks and indexing (Pattern graph zoomed to 20-40°)

**31. Pick peaks, before picking.** Matches.

| New page | Prototype |
|---|---|
| <img src="new-31-pick-peaks-empty.png" width="420"> | <img src="proto-31-pick-peaks-empty.png" width="420"> |

**32. Pick peaks, picked.** Matches, except that Intensity is relative (100 for the strongest line) where the prototype shows counts.

| New page | Prototype |
|---|---|
| <img src="new-32-pick-peaks.png" width="420"> | <img src="proto-32-pick-peaks.png" width="420"> |

**33. Fit peaks, with the Peaks graph.** Departs: the prototype shades each line's component under its window; the new page draws the fit without the shading.

| New page | Prototype |
|---|---|
| <img src="new-33-fit-peaks.png" width="420"> | <img src="proto-33-fit-peaks.png" width="420"> |

**35. Index, while searching.** Matches. Only hexagonal was ticked here, so one system is listed.

| New page | Prototype |
|---|---|
| <img src="new-35-index-running.png" width="420"> | <img src="proto-35-index-running.png" width="420"> |

**36. Index, candidates; #1 chosen, #2 hovered.** Departs: lengths and angles have a column each, where the prototype writes a = …, c = … in one cell.

| New page | Prototype |
|---|---|
| <img src="new-36-index.png" width="420"> | <img src="proto-36-index.png" width="420"> |

**37. Judge.** Departs: Adopt as a Pawley start and a Pawley check, where the prototype says Le Bail (your ruling of 2026-11-27: Pawley leads).

| New page | Prototype |
|---|---|
| <img src="new-37-judge.png" width="420"> | <img src="proto-37-judge.png" width="420"> |

**38. Judge, extinctions screened.** As screen 37.

| New page | Prototype |
|---|---|
| <img src="new-38-judge-screened.png" width="420"> | <img src="proto-38-judge-screened.png" width="420"> |

### Series (13 simulated patterns of a heating ramp)

**40. Patterns, empty.** New page only state: the prototype starts with its files loaded.

| New page | Prototype |
|---|---|
| <img src="new-40-series-empty.png" width="420"> | no prototype screen |

**41. Patterns, loaded.** Matches. The axis boxes are empty because these files carry no temperature. PR #2320 adds the 2θ and σ columns.

| New page | Prototype |
|---|---|
| <img src="new-41-series-patterns.png" width="420"> | <img src="proto-41-series-patterns.png" width="420"> |

**42. First fit.** Matches.

| New page | Prototype |
|---|---|
| <img src="new-42-series-first-fit.png" width="420"> | <img src="proto-42-series-first-fit.png" width="420"> |

**43. Run, in flight.** Matches.

| New page | Prototype |
|---|---|
| <img src="new-43-series-running.png" width="420"> | <img src="proto-43-series-running.png" width="420"> |

**44. Results.** Matches.

| New page | Prototype |
|---|---|
| <img src="new-44-series-results.png" width="420"> | <img src="proto-44-series-results.png" width="420"> |

**45. Trends.** Matches.

| New page | Prototype |
|---|---|
| <img src="new-45-series-trends.png" width="420"> | <img src="proto-45-series-trends.png" width="420"> |

**46. Map.** Matches.

| New page | Prototype |
|---|---|
| <img src="new-46-series-map.png" width="420"> | <img src="proto-46-series-map.png" width="420"> |


### Pending PR #2320: gap group 3

⌘Z across the window and the kept layout change nothing on screen. The project name's tooltip
is drawn by the browser and does not show in a screenshot (question 6 quotes it).

**21. Command palette, filled.**

<img src="pr2320-21-palette.png" width="640">

**22. A ? box with ⌘K at its foot.**

<img src="pr2320-22-help-box.png" width="640">

**41. Series Patterns with the 2θ and σ columns.**

<img src="pr2320-41-series-patterns.png" width="640">

### Pending PR #2317: the series saved with the project

Its two screens are questions 4 and 5.

<details>
<summary>Dark theme, whole windows</summary>

| | |
|---|---|
| <img src="new-01-start-dark.png" width="420"> | <img src="new-04-refinement-dark.png" width="420"> |
| <img src="new-06-peaks-dark.png" width="420"> | <img src="new-07-background-dark.png" width="420"> |
| <img src="new-08-structure-dark.png" width="420"> | <img src="new-09-interactive-dark.png" width="420"> |
| <img src="new-10-plan-dark.png" width="420"> | <img src="new-11-text-dark.png" width="420"> |
| <img src="new-13-history-graph-dark.png" width="420"> | <img src="new-15-report-dark.png" width="420"> |
| <img src="new-41-series-patterns-dark.png" width="420"> | <img src="new-44-series-results-dark.png" width="420"> |
| <img src="new-45-series-trends-dark.png" width="420"> | <img src="new-46-series-map-dark.png" width="420"> |

</details>

## Where each feature of the first GUI lives

WP-2214's inventory lists 254 features of the first GUI, each with its home on the new page.
A browser test (`tests/test_gui_inventory_browser.py`) clicks through them on `/next` with real
clicks. On this tree it reaches 203 of the 233 rows still in use. Nine are gaps. Another 21
need a project state the test's projects do not make, such as a Le Bail fit that stops
alternating; each says which. The remaining 21 rows were removed by ruling.

PR #2320 closes seven of the nine gaps. Once it merges, two remain: rows 94 and 104. (PR #2320
says "19 rows to 12" because its base lacks gap group 2.)

### The open gaps

| # | What is missing | Why |
|---|---|---|
| 6 | the project name's tooltip names the data file and its point count | Built in PR #2320 (gap group 3), open, not merged. |
| 13 | every ? box names ⌘K at its foot | Built in PR #2320 (gap group 3), open, not merged. |
| 94 | the value popover's = button, which waits on a route serving `add_variable` and an expression tie (the milestone's owed list) | Blocked. It waits on a server route for `add_variable` and an expression tie, which the milestone lists as owed. |
| 104 | plan menu › Save as new plan… | Waits on you: rietx keeps one plan per project and has nowhere to store named plans (question 6 below). |
| 117 | ⌘Z and ⇧⌘Z undo every edit in the window, not only the plan's | Built in PR #2320 (gap group 3), open, not merged. |
| 178 | the Patterns step's table shows each file's 2θ range and σ source | Built in PR #2320 (gap group 3), open, not merged. |
| 236 | ⌘Z and ⇧⌘Z undo every edit in the window, not only the plan's and the peaks' | Built in PR #2320 (gap group 3), open, not merged. |
| 242 | the palette holds every command, the view and context menus' entries among them | Built in PR #2320 (gap group 3), open, not merged. |
| 251 | the model panel's width and the bottom panel's height are kept with the project | Built in PR #2320 (gap group 3), open, not merged. |

### By screen of the first GUI

<details>
<summary>Top bar: 10 of 13 reached</summary>

| # | Feature in the first GUI | Where it lives on the new page | Walk |
|---|---|---|---|
| 1 | Hide or show the graphs | top bar, far left; ⌘1 | reached |
| 2 | Hide or show the model panel | top bar, far right; ⌘2 | reached |
| 4 | The version | Settings, as an About line | reached |
| 5 | The project name, which opens the File menu | top bar, after the workflow menu | reached |
| 6 | The data file's name and point count | removed from the bar; the project name's tooltip | **gap**, closed by PR #2320 |
| 10 | Theme | Settings: Match system, Light, Dark | reached |
| 11 | Run state (idle, stage i of n, Le Bail pass) | status bar, left, in words, only while a run is in flight | reached |
| 12 | Cancel the run | Stop beside the run state, in a slot kept for it; ⌘.; the palette | reached |
| 13 | The palette's button | removed from the bar; ⌘K, named at the foot of every `?` box | **gap**, closed by PR #2320 |
| 14 | The Le Bail alternation verdict | a finding in the report, counted in the status bar | not walked: a Le Bail alternation verdict needs a Le Bail fit that stops alternating |
| 15 | The workflow menu | top bar, after the graphs toggle | reached |
| 16 | Settings | top bar, right, before the model toggle; ⌘, | reached |
| 17 | The console toggle | status bar, far left; ⌘J | reached |

</details>

<details>
<summary>Action bar: 6 of 6 reached</summary>

| # | Feature in the first GUI | Where it lives on the new page | Walk |
|---|---|---|---|
| 18 | One cycle or a staged plan | kept | reached |
| 19 | The pending-edit count, or "invalid edit" | kept, in a slot that never resizes | reached |
| 20 | Revert | kept | reached |
| 21 | Apply | kept; it also applies the Text tab's edits and the structural edits of rows 118-131, so a window has one Apply | reached |
| 22 | Refine, or Apply and refine, ⌘Enter | kept, the one filled button | reached |
| 23 | Rwp and GoF beside Refine while the graphs are hidden | kept | reached |

</details>

<details>
<summary>Pattern graph: 29 of 33 reached</summary>

| # | Feature in the first GUI | Where it lives on the new page | Walk |
|---|---|---|---|
| 25 | Graph tabs (Pattern, Single peaks, Background) | Pattern, Peaks, Background, Structure | reached |
| 26 | The title saying what the graph shows | kept; it shrinks with an ellipsis before any control wraps | reached |
| 27 | Rwp and GoF | kept | reached |
| 28 | "Not a fit yet" | words in the danger colour, no box | not walked: 'Not a fit yet' needs a fit the report calls immature |
| 29 | A refused preview | the title's state | not walked: a refused preview needs a slider value the preview route refuses |
| 30 | The chart (crosses, calculated, background, difference, ticks) | kept on the chart module | reached |
| 31 | The difference as Δ/σ, Δ or cumulative χ² | the view menu (⋯ at the right of the title line) › Difference | reached |
| 32 | Intensity: linear, √, log | title line: Linear, Square root, Log on one segmented track | reached |
| 33 | One button per curve | the legend gutter at the plot's right; each label is its curve's switch | reached |
| 34 | A curve that cannot be drawn, with its reason | its legend label greyed, the reason in its tooltip | not walked: a curve the result carries and cannot draw (`CurveToggle.absent`); a raw project lists Observed alone |
| 35 | Data only | view menu › Show only the data | reached |
| 36 | PNG, SVG, copy image, copy data | the plot's context menu (Copy image, Copy data, Save image…) and File › Export › Pattern plot | reached |
| 37 | "N channels, lo–hi°" and the decimation note | removed; the counts go to the fitted range's selection bar; the decimation note stays where it applies | reached |
| 38 | "N predicted lines · label" for a candidate | the candidate's legend entry, "#n" | reached |
| 39 | The fitted range's typed bounds, Set and All | the range is an object on the plot: a click on its edge band selects it, and its selection bar holds the typed bounds and the channel count; view menu › Fit the whole pattern | reached |
| 40 | Arm a drag that sets the fitted range | view menu › Set the fitted range…, and the plot's context menu | reached |
| 41 | Arm a drag that excludes a region | view menu › Exclude a region…, and the plot's context menu | reached |
| 42 | One pill per excluded region, with × | shading on the plot; a click selects it, its bar holds the bounds and Delete; Delete or Option-click removes it | reached |
| 43 | "N of M channels fitted" | the selection bar of the range or a region | reached |
| 44 | "Fitted over a different set of channels" | the title's state until the next run | reached |
| 45 | A refused range or region | a toast beside the selection bar | reached |
| 46 | The hover readout (2θ, d, observed, calculated, background, difference, hkl) | the status bar's right half while the pointer is over a plot | reached |
| 47 | A crosshair shared by every pane | kept | reached |
| 48 | Drag to zoom | kept | reached |
| 49 | Wheel zoom, Shift-wheel and Alt-drag pan | kept; sideways scroll pans, and ‹ › appear while zoomed | reached |
| 50 | Double-click shows everything | kept, and Show all on the title line while zoomed | reached |
| 51 | Peak gestures on the pattern (click adds, drag moves, Shift-click excludes, right-click removes) | the peaks-and-indexing workflow, under the object grammar: click adds, drag moves, Option-click removes, a selected peak's bar holds Used, Not used and Delete, right-click opens its menu | reached |
| 53 | "Drag on the plot to …, Esc cancels" while armed | a note floating over the plot while armed, and the `col-resize` cursor | reached |
| 54 | "No fitted curves yet", "Raw pattern, no fit yet" | a one-line empty state with Refine | reached |
| 55 | A hovered peak's ring, lit in its table row and back | kept | reached |
| 56 | A candidate's lines on hover and on selection | the indexing workflow's Pattern | reached |
| 57 | The preview curve | the legend's Preview slot, kept empty until a preview exists | reached |
| 58 | A failed or loading fetch | the title's state | not walked: a failed or loading fetch of the curves |

</details>

<details>
<summary>Peaks graph (today's Single peaks): 4 of 4 reached</summary>

| # | Feature in the first GUI | Where it lives on the new page | Walk |
|---|---|---|---|
| 59 | Three peak windows at the last fit's scale | the Peaks graph, up to three windows | reached |
| 60 | Each window's 2θ, hkl and phase | the window's title | reached |
| 61 | ‹ › to the next strong reflection | kept | reached |
| 62 | "No fitted peaks to frame yet" | a one-line empty state | reached |

</details>

<details>
<summary>Background graph: 5 of 6 reached</summary>

| # | Feature in the first GUI | Where it lives on the new page | Walk |
|---|---|---|---|
| 63 | The curve over greyed data, with its band | kept | reached |
| 64 | One hold box per Chebyshev term | "Hold at last fit" term chips under the plot | reached |
| 65 | The P-spline's λ | a stiffness slider under the plot | reached |
| 66 | The band at ×1, ×5, ×20 | title line, "Band drawn" | reached |
| 67 | The background family and Chebyshev term count | title line: Chebyshev or P-spline; a terms slider under the plot | reached |
| 68 | A refused band, "waiting for the run" | the title's state | not walked: a refused band, or the band waiting for a run |

</details>

<details>
<summary>Structure graph: 13 of 14 reached</summary>

| # | Feature in the first GUI | Where it lives on the new page | Walk |
|---|---|---|---|
| 69 | The 3D view | the Structure graph tab | reached |
| 70 | Balls or ellipsoids | title line, segmented | reached |
| 71 | Which phase | a menu on the title line, drawn only with two or more phases | reached |
| 72 | Drag rotates, Shift-drag or right-drag pans, wheel zooms | kept | reached |
| 73 | Double-click an atom to show its coordination | click selects the atom; its selection bar holds Show coordination; double-click resets the view | reached |
| 74 | The atom or bond under the pointer | the status bar's right half, as row 46 | reached |
| 75 | The cell's a, b, c letters | kept | reached |
| 76 | One button per species | the colour key on the title line, each entry a switch | reached |
| 77 | Polyhedra on or off, and per formula | entries in that key | reached |
| 78 | Look down a, b, c, and reset | title line, "Look down a b c" | reached |
| 79 | PNG | the canvas's context menu (Save image…, Copy image) and File › Export | reached |
| 80 | The drawing drawer (probability, size, bond tolerance, centres and corners, disorder, images outside the cell, transparent PNG) | view menu › Drawing…, a popover; the transparent choice goes to Save image… | reached |
| 81 | The caption (draw mode, probability, exaggeration) and "space group · V" | the probability and any exaggeration in the title while ellipsoids show; the rest removed | reached |
| 82 | No WebGL2, loading, a load error | a one-line empty state | not walked: no WebGL2, or a structure that fails to load |

</details>

<details>
<summary>Parameters tab: 13 of 15 reached</summary>

| # | Feature in the first GUI | Where it lives on the new page | Walk |
|---|---|---|---|
| 83 | The filter box, `/` | kept | reached |
| 84 | "N free of M" | kept | reached |
| 85 | Free N and Fix N on the filter | drawn only while a filter is typed; `f` and `x` | reached |
| 86 | One section per phase | a phase band with its chevron | reached |
| 87 | Groups with a three-state box | groups by effect, in refinement order | reached |
| 88 | Label with help, box, value, unit | kept | reached |
| 89 | A held row's mark and reason | a row that cannot be freed folds into the crystallographer's line (`a = b = c, α = β = γ = 90°`); others keep their mark, the reason in its tooltip | reached |
| 90 | The padlock (`hold`) | kept, in a checkbox cell's geometry | reached |
| 91 | The atom table | kept, one row per atom | reached |
| 92 | Click a value to edit it | the floating editor, wide enough for the whole number | reached |
| 93 | Shift-click ranges, ⌘-click selections, one number into all | kept | reached |
| 94 | The value popover (limits, restraint) | kept, with the `=` formula button | **gap** |
| 95 | A value near its limit | text colour and a mark on the limit's side | not walked: a value at or near one of its limits |
| 96 | Loading, no parameters, nothing matches | a one-line empty state | reached |
| 97 | No group shows which stage frees it (owed) | the plan's stage badge in place of the box, in plan mode | reached |

</details>

<details>
<summary>Interactive tab: 5 of 6 reached</summary>

| # | Feature in the first GUI | Where it lives on the new page | Walk |
|---|---|---|---|
| 98 | Slider groups | kept | reached |
| 99 | The slider's name opens its range and scale | kept | reached |
| 100 | Click the number to type it | kept | reached |
| 101 | ↺ back to the last fit, and its mark on the track | kept | reached |
| 102 | The range pop-up (from, to, scale, default) | kept | reached |
| 103 | "No value here can be moved by hand" | a one-line empty state | not walked: a project with no value that can be moved by hand |

</details>

<details>
<summary>Plan tab: 11 of 14 reached</summary>

| # | Feature in the first GUI | Where it lives on the new page | Walk |
|---|---|---|---|
| 104 | The preset select | the plan menu on the plan's name (plans, presets, Save as new plan…, Revert) | **gap** |
| 105 | + Stage | kept | reached |
| 106 | Drag handle, ↑ and ↓ reorder | kept | reached |
| 107 | Run this stage, `.` | the stage's ⋯ menu and its context menu; `.` stays | reached |
| 108 | Remove a stage | the stage's delete icon | reached |
| 109 | The globs a stage frees, and an add field | the Free row with + Add, which opens a grouped picker | reached |
| 110 | The globs a stage fixes | the Fix row with + Add | reached |
| 111 | "+N → N free, N held, Rwp" with its lists | the stage's Rwp and free count at the row's right; the lists in a disclosure | reached |
| 112 | "not applied" past the first edit | kept, as words | reached |
| 113 | Iterations, tolerances, seeds, restraint weight | the stage's ⋯ › Stage settings…, a popover | reached |
| 114 | The closing stage | the plan's last row, with "Never freed" under it | reached |
| 115 | "N you freed by hand, held by the plan" | kept, a disclosure | not walked: a row freed by hand that the plan holds |
| 116 | The correlation guard's threshold | plan menu › Plan settings… | reached |
| 117 | Undo and redo a plan edit | ⌘Z and ⇧⌘Z for every edit in the window | **gap**, closed by PR #2320 |

</details>

<details>
<summary>Model tab: 15 of 16 reached</summary>

| # | Feature in the first GUI | Where it lives on the new page | Walk |
|---|---|---|---|
| 121 | Replace from CIF… | the phase band's ⋯ menu | reached |
| 122 | "No phase yet. Pick peaks and index them…" | the Parameters tab's one-line empty state, with Add a phase… | reached |
| 123 | The phase picker | the phase bands | reached |
| 124 | The phase's name | the phase band's ⋯ › Rename… | reached |
| 125 | Change the space group, with its preview card | the phase band's ⋯ › Change space group…, a dialog holding the preview | reached |
| 126 | The symmetry summary | the space group typeset in the phase band; the folded held line | reached |
| 127 | The cell, the scale, size and strain | the Parameters tab | reached |
| 128 | An atom's label and species | shown in its atom row; changed from the row's context menu (Rename…, Change species…) | reached |
| 129 | x, y, z solved onto the site, occupancy, Biso | the Parameters atom table | reached |
| 130 | Anisotropic ADPs and the U^ij expander | the atom's context menu › Anisotropic ADPs; the U^ij rows open under the atom | reached |
| 131 | Remove an atom; add an atom | the atom's context menu › Delete, or Delete on a selected row; the phase band's ⋯ › Add atom…, a popover | reached |
| 133 | Load profile…, Save profile…, "wrote <path>" | the Instrument dialog, and File › Export › Instrument profile; the path in a toast | reached |
| 134 | Source and geometry (anode, wavelengths, ratio, polarisation, geometry, radius, slits, µ) | the Instrument dialog, opened from the Instrument group's ⋯ menu, on the form New project already draws | reached |
| 135 | The profile's refinable values (U, V, W, X, Y, zero, displacement, S/L, H/L) | the Parameters tab's instrument groups | reached |
| 136 | The S/L-H/L warning | beside the pair in the Instrument dialog | not walked: S/L and H/L set so they trip the warning |
| 138 | The footer: errors, invalid edits, the edit-routing tally | errors at their field; the tally removed | reached |

</details>

<details>
<summary>Text tab: 5 of 7 reached</summary>

| # | Feature in the first GUI | Where it lives on the new page | Walk |
|---|---|---|---|
| 139 | "Project text" and ".rxt" | the file's name on the tab's title line | reached |
| 140 | The sync state (clean, dirty, stale, checking) | a word beside the name | reached |
| 141 | Apply, ⌘Enter | the action bar's Apply; a typed change is a pending edit | reached |
| 142 | Re-read | inside the stale notice, the only time it can act | not walked: a stale Text buffer, which needs a second writer |
| 143 | The editor | kept | reached |
| 144 | The stale, sync, boot and comments notices | one-line notices over the editor | not walked: a Text-tab notice, which shows only over a stale or refused buffer |
| 145 | Problems, each linked to its line | gutter marks and the list under the editor | reached |

</details>

<details>
<summary>Bottom panel: Console and History: 10 of 12 reached</summary>

| # | Feature in the first GUI | Where it lives on the new page | Walk |
|---|---|---|---|
| 147 | The console log and its echoed calls | the bottom panel's Console | reached |
| 148 | Collapse the console | the status bar's toggle, ⌘J | reached |
| 149 | Its sash | kept; double-click resets | reached |
| 150 | "N frames dropped" | kept, one line | not walked: a console ring that overflowed |
| 151 | Follow, Copy | kept | reached |
| 152 | The history graph with lanes | the History table, one row a node, its count on the tab | reached |
| 153 | Select a node; its API call | a row click; the call in the row's tooltip | reached |
| 154 | ⇄ compare | Compare on the row overlays its fit on the pattern; Compare values… on the row's context menu opens the diff | reached |
| 155 | The selected node's details | the row's disclosure | reached |
| 156 | Checkout, Tag, Branch, Label | the row's context menu; Restore loads a node as pending edits | reached |
| 158 | The diff panel (filter, metrics, ranked paths) | kept, opened from row 154 | reached |
| 159 | "No history yet" | a one-line empty state | not walked: a project always holds its creation node, so History is never empty |

</details>

<details>
<summary>Report tab: 8 of 12 reached</summary>

| # | Feature in the first GUI | Where it lives on the new page | Walk |
|---|---|---|---|
| 161 | The head line (Rwp, GoF, regions, unindexed and unobserved counts) | the Report tab of the bottom panel; its count of findings in the status bar | reached |
| 163 | The summary sentence | kept, the tab's first line | reached |
| 164 | Layer 1 abstained, gates refused | kept | not walked: a report whose Layer 1 abstained |
| 165 | "Applied <kind>", predicted and observed Δχ², Undo | a toast with Undo | not walked: a report that suggests an action; the walk's fits suggest none |
| 166 | Diagnostics, errors open and the rest folded | kept | reached |
| 167 | Suggestions with Apply, rationale, paths, refusal | kept | reached |
| 168 | The expected-Δχ² note | printed once, over the suggestions | not walked: a report that suggests an action, so a predicted Δχ² to bound |
| 169 | Worst regions, which zoom the plot | kept | reached |
| 170 | Peaks with no partner, which zoom the plot | kept | not walked: an unmatched peak in the report; the walk's fits have none |
| 171 | Trends, attribution, texture, strain (Advanced only) | a disclosure | reached |
| 172 | Loading, nothing suggested | a one-line empty state | reached |
| 173 | `?` opens the report | `?` opens the list of keys; the report from the status bar's count or the palette | reached |

</details>

<details>
<summary>Series workflow: 15 of 16 reached</summary>

| # | Feature in the first GUI | Where it lives on the new page | Walk |
|---|---|---|---|
| 174 | The direction-gap banner | the Results step's "Largest walk gap" | reached |
| 176 | Add patterns…, Sort by | the Patterns step | reached |
| 177 | Staging status, the mixed-σ warning | the Patterns step, as a state and a warning | reached |
| 178 | The pattern table (label, x, file, points, range, σ, reorder, remove) | the Patterns step's table; the label box and reorder removed (Yue, 2026-12-16; WP-2243 Q13) | **gap**, closed by PR #2320 |
| 179 | "No patterns staged" | a one-line empty state with Add files… | reached |
| 180 | The direction, Run series | the Patterns step's Order choice; the Run step | reached |
| 181 | Refit mode, carry glob, x label (Advanced only) | the Patterns step's More settings and Walk; refit mode removed (Yue, 2026-12-16; WP-2243 Q13) | reached |
| 182 | The trajectory's parameter, order and Show | the Trends graph's Plot menu | reached |
| 183 | The trajectory note | the point's tooltip | reached |
| 184 | The legend's switches | the Trends legend gutter | reached |
| 185 | The series figure's exports | the context menu of Trends and of Map (WP-2243 task 16); the Results step's Save table… | reached |
| 186 | The trajectory's hover tip | the Trends tooltip | reached |
| 187 | The steps table | the Results step's "Largest steps" disclosure | reached |
| 188 | The per-pattern table, ▸ to open a pattern | the Results step's table; a row selects its pattern on every graph. Open in Refinement is the First fit step's alone, as the prototype draws it | reached |
| 191 | Fences | the Results step's "Warnings across the series" | reached |
| 192 | "Nothing has run yet" | a one-line empty state | reached |

</details>

<details>
<summary>Peaks-and-indexing workflow: 18 of 18 reached</summary>

| # | Feature in the first GUI | Where it lives on the new page | Walk |
|---|---|---|---|
| 193 | Pick peaks, Re-pick | the Pick step, with "Picking again replaces…" asked first | reached |
| 194 | "add at 2θ…" | a typed row at the foot of the Pick step's table | reached |
| 195 | Index | the Index step | reached |
| 196 | The run's progress, a failure | the Index step's progress block, with Stop | reached |
| 197 | The search form (engines, systems and centring, preset, budgets, d and volume, formula, temperature, line counts, prior cells, prior space groups) | the Index step's short form (systems, largest volume, time limit); the rest under More settings | reached |
| 198 | Streamed shortlists | "Found so far" | reached |
| 199 | "No peak list yet. Pick peaks fits…" | a one-line empty state with Pick peaks | reached |
| 200 | "N of M lines usable", "σ assumed" | the Pick step's filter counts; σ assumed as a note | reached |
| 201 | The picker's notes | "Notes from the picker", a disclosure | reached |
| 202 | The peak table (#, 2θ that zooms, d, I, flags, use, refit, remove) | the Pick step's table; refit on each group's row of the Fit step | reached |
| 203 | Flag and origin chips with help | words in the Note column, each with its help | reached |
| 204 | What the search covered | above the list, whatever it found | reached |
| 205 | The run's diagnostics | warnings above the list; the rest in "Notes from the search" | reached |
| 206 | The candidate table | the Index step's table in eight columns | reached |
| 207 | Adopt on every row | kept | reached |
| 208 | A candidate's detail (caveats, partners, "collect to 2θ") | the Judge step | reached |
| 209 | Screen extinctions, its table, Adopt in a group | the Judge step | reached |
| 210 | "No candidate reaches the gate…" | "rietx's pick" marks the gate's choice | reached |

</details>

<details>
<summary>Start screen, New project, File menu: 13 of 15 reached</summary>

| # | Feature in the first GUI | Where it lives on the new page | Walk |
|---|---|---|---|
| 212 | The start screen | kept | reached |
| 214 | New project…, Open…, Back to the project | kept | not walked: the rebuilt page draws the start screen only with no project open, so there is no project for Back to go to |
| 215 | Manual and Tutorials links | kept | reached |
| 216 | Recent projects, their ⋯ and right-click menus, Locate… | kept | reached |
| 217 | Examples and Open a fresh copy | kept | reached |
| 218 | A refused open | kept | not walked: an open the server refuses |
| 219 | The New project dialog (pattern, how it was read, phases, ADPs, a typed cell, Add phase, instrument, name and folder, Create) | kept | reached |
| 220 | "None yet" under Phases | kept, one line | reached |
| 221 | The File menu (New, Open ⌘O, Open recent, Save a copy ⇧⌘S, Rename, Move to, Export, Close) | kept | reached |
| 222 | The toast beside the name | kept | reached |
| 223 | ⌘S answers "Saved" | kept | reached |
| 224 | Browse, the folder picker | kept for the browser build; the system dialog in the desktop app | reached |
| 225 | Export: CIF, reflections, phase fractions, report, result, instrument profile | kept, plus Pattern plot and Console as a Python script | reached |
| 226 | The export dialog | kept | reached |
| 227 | Unapplied edits offered back on reopening | kept, drawn in the new frame | reached |

</details>

<details>
<summary>Keys: 12 of 13 reached</summary>

| # | Feature in the first GUI | Where it lives on the new page | Walk |
|---|---|---|---|
| 228 | ⌘K opens the palette | kept | reached |
| 229 | ⌘Enter refines (applies, in the Text editor) | Apply and refine everywhere, the Text editor included | reached |
| 230 | Esc closes help, then cancels a run | Esc backs out of the gesture in progress and no further; ⌘. stops a run | reached |
| 231 | `r` runs the fit, applying edits first | kept | reached |
| 232 | `.` runs one stage | kept | reached |
| 233 | `f`, `x` free and fix the filtered rows | kept | reached |
| 234 | `/` focuses the filter | kept | reached |
| 235 | ⌘O, ⇧⌘S, ⌘S | kept | reached |
| 236 | ⌘Z, ⇧⌘Z in the Plan tab | every edit in the window | **gap**, closed by PR #2320 |
| 237 | Esc cancels an armed drag; Enter and Esc in editors and dialogs; ↑ and ↓ on a stage's handle; the palette's arrows; Enter on a help term | kept | reached |
| 238 | `p`, `?`, `h`, `t`, `m` open a tab | `p`, `h`, `t` and `m` dropped, their tabs one click away and in the palette; `?` lists the keys | reached |
| 239 | ⌘1, ⌘2, ⌘J, ⌘, | added | reached |
| 240 | A list of the keys | `?`, and every command's key beside it in the palette | reached |

</details>

<details>
<summary>Command palette: 1 of 2 reached</summary>

| # | Feature in the first GUI | Where it lives on the new page | Walk |
|---|---|---|---|
| 241 | The palette: a search box, ranked commands, each with its key and the Python call it makes | kept, ⌘K | reached |
| 242 | Its commands (run, run a stage, undo, redo, cancel, free, fix, filter, peak picker, run indexing, series, report, history, text, model, hide the panels, one cycle, open a project, advanced, theme, save) | each kept and renamed for its new home; "advanced" goes with row 9, "model" becomes Edit the instrument… and Change space group…; every view-menu and context-menu entry joins it | **gap**, closed by PR #2320 |

</details>

<details>
<summary>Help, and what is everywhere: 10 of 11 reached</summary>

| # | Feature in the first GUI | Where it lives on the new page | Walk |
|---|---|---|---|
| 243 | A term's help popover with its manual link | kept | reached |
| 244 | Help the server wrote about one row | kept | reached |
| 245 | Tooltips on buttons | kept, as verb phrases with the key on a second line | reached |
| 246 | A `?` box per panel | added | reached |
| 248 | The Build tab | removed; the build's facts in Settings' About line | reached |
| 249 | Ten side tabs | four model tabs, the workflows and the bottom panel | reached |
| 250 | The side column's splitter; the stacked layout | the sash; one column below the measured width | reached |
| 251 | Layout kept with the project (widths, console height) | kept | **gap**, closed by PR #2320 |
| 252 | Typeset space groups | kept | reached |
| 253 | 2θ links that zoom the plot (Report, Peaks) | kept | reached |
| 254 | Controls disabled while a run is in flight | kept | reached |

</details>


### Removed by ruling

<details>
<summary>21 rows</summary>

| # | Feature | Ruling |
|---|---|---|
| 3 | The `rietx` wordmark | removed; the maintainer, 2026-11-10 ("drop the wordmark") |
| 7 | The refinement mode (Rietveld, Le Bail, Pawley) | removed; the maintainer, 2026-11-10 (dropped from the header as clutter) and 2026-11-11 (not in the status bar) |
| 8 | Where σ comes from ("σ from file", "σ Poisson") | removed; the maintainer, 2026-11-10 (dropped from the header as clutter) and 2026-11-11 (not in the status bar) |
| 9 | Simple or Advanced | removed; each advanced field sits behind its own disclosure or popover; the maintainer, 2026-11-08 (an advanced mode "probably not needed if we're judicious"); prototype |
| 24 | The Model tab's own Apply and Revert | removed; its edits join the action bar; the owed list |
| 52 | The line naming the peak gestures | removed; the `?` box says it, and hover shows where a click lands; STYLE principle 5; interaction rule 9 |
| 118 | "Structure & instrument" | removed; "infoslop" ruling |
| 119 | The 3D toggle | removed; the Structure tab; the maintainer, 2026-11-07 |
| 120 | "A box beside a value frees it…" | removed; the `?` box; STYLE principle 5 |
| 132 | "A new atom's position decides its site…" | removed; the `?` box; STYLE principle 5 |
| 137 | Splitters between the columns | removed with the tab; | |
| 146 | The footer's prose (Alt-drag, verbs) | removed; the `?` box; STYLE principle 5 |
| 157 | The checkout warning | removed; Restore is undoable; interaction rule 11 (undo replaces a warning) |
| 160 | `h` opens History | dropped; the status bar's toggle, the palette; rows 238-240 |
| 162 | The thresholds version | removed; "infoslop" ruling |
| 175 | The paragraph explaining a series | removed; the `?` box; STYLE principle 5 |
| 189 | The iteration total | removed (Yue, 2026-12-16; WP-2243 Q13); the First fit step shows its own; ruling |
| 190 | A member's history | removed (Yue, 2026-12-16; WP-2243 Q13); ruling |
| 211 | `p` opens the peak picker | dropped; the workflow menu, the palette; rows 238-240 |
| 213 | Its wordmark and version | removed; the maintainer, 2026-11-10 |
| 247 | The first-run checklist and its Dismiss | removed; the New project dialog; prototype |

</details>

*Claude wrote this page and took its pictures.*
