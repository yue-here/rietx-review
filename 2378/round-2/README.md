# WP-2378, second look: every screen of the rebuilt GUI, beside the prototype

This is the second review page for the GUI swap. The first page is
[here](../README.md). You answered it on 17 December. Each answer is now built, and this page
shows the result. The swap's pull request comes to you after this page, because it deletes
today's page and its panels.

Three things are asked of you. Answer the ten questions under What to decide; each takes a
word or a letter. Skim What changed since your last review. Then look at the screens marked
**Changed** or **New**. The others are as you saw them last time.

The pictures are of the rebuilt page served at `/next`, in a 1440 × 900 window, light and dark.
Whole windows are shown at that size, and close-ups at twice it. The data is the fluorapatite
example (the GSAS-II tutorial's lab Cu Kα pattern), fitted with the default staged plan.
Question 8 uses the NAC + CaF₂ example, because it needs two phases. The Series screens use 13
patterns simulated from the fitted fluorapatite model, as last time. The tree is `main` at
4c3a0f215 with two open pull requests merged in: #2347 (Show in Finder and the export dialog,
at 49883cf65) and #2359 (the manual, at a4ca3f872). Its GUI was built from source. The
prototype is the workshop's, frozen on 8 November 2026.

## What to decide


1. **Where should an atom row's ⋯ button sit?** In the Parameters tab, an atom row shows a ⋯
   button while the pointer is over it or the row is selected. It opens the atom menu: Rename,
   Change species, Anisotropic ADPs and Delete. It answers your question on screen 24 ("Is there
   any contextual clue that this exists?"). It sits in the gutter left of the atom's name, where
   a group's chevron hangs. A column of its own at the row's end was tried first. That column
   made the atom table scroll sideways at 1440 px. Option A: the name's gutter, as built.
   Option B: at the end of the row.
   Lean: A, because B made the table scroll sideways.

   <img src="q1-dots.png" width="560">

   <details><summary>Whole window (⋯ boxed)</summary>

   <img src="q1-window.png" width="720">

   </details>

2. **Keep the label "U<sub>ij</sub>", with "Å²" at the end of its first row?** Ticking
   Anisotropic ADPs shows the atom's U<sup>ij</sup> under its row, as the upper triangle of a
   3 × 3 matrix (your ruling on question 3 last time). A free element shows its value and a
   tickbox. A tied element is grey and says what it equals, such as "= ½U₁₁" or "0". The label
   in the Atom column reads U<sub>ij</sub>. The unit Å² stands once, at the end of the first
   row, under Occ. Answer Yes, or say what you want instead.
   Lean: Yes, because U<sup>ij</sup> is the CIF dictionary's name for these numbers.
   Seen in the picture: with the matrix open, the Biso column runs past the window's right
   edge. The table scrolls sideways. Without the matrix it fits (screen 04).

   <img src="q2-uij.png" width="640">

   <details><summary>Whole window (the matrix boxed)</summary>

   <img src="q2-window.png" width="720">

   </details>

3. **Keep the Background graph's title "Background and its esd band"?** The Background graph
   draws the fitted background over the greyed data, with a band of plus and minus one esd. You
   found the old title uninformative. The new one reads "Background and its esd band". It reads
   "Background" alone when no band is drawn. Answer Yes or No.
   Lean: Yes.

   <img src="q3-title.png" width="560">

   <details><summary>Whole window (title boxed)</summary>

   <img src="q3-window.png" width="720">

   </details>

4. **Keep Caglioti V's slider at −0.05 to 0?** The Interactive tab moves one value at a time
   with a slider. You found that some ranges barely changed the peaks. Under a lab source, each
   slider now opens on the typical range from rietx's own parameter descriptions (the text the
   manual's parameter page is built from). For V that range is −0.05 to 0. At its low end on
   fluorapatite, the low-angle peaks narrow to the width floor. Answer Yes, or No (then a
   narrower range, such as −0.02 to 0).
   Lean: Yes, because the range is the one the manual states.

   <img src="q4-v.png" width="640">

   <details><summary>Whole window (V's slider boxed)</summary>

   <img src="q4-window.png" width="720">

   </details>

5. **Should the Lorentzian size and strain sliders stay linear?** Both run 0 to 0.3 °2θ on a
   linear track. On fluorapatite the fitted values are 0.025 and 0.037. So the thumbs sit in the
   first eighth of the track, and that eighth does most of the visible work. Option A: linear,
   0 to 0.3, as built. Option B: a logarithmic track from 0.003 to 0.3. A log track cannot
   reach 0. Zero means no broadening.
   Lean: A, because zero broadening stays one drag away.

   <img src="q5-lor.png" width="640">

   <details><summary>Whole window (the two sliders boxed)</summary>

   <img src="q5-window.png" width="720">

   </details>

6. **Keep the three densities as drawn?** You asked about Settings' Density and Numbers. Both
   are built now, as the prototype defines them. Density moves the type sizes, the parameter
   rows' height, the bars and the tab strips together. Default is today's look. Reading is one
   step larger and Compact one step smaller. The step is the prototype's. Answer Yes or No.
   Lean: Yes.

   The model panel at Reading, Default and Compact. Top row: the new page. Bottom row: the
   prototype.

   <img src="q6-density.png" width="900">

   <details><summary>Whole windows at each density, light and dark</summary>

   | Reading | Default | Compact |
   |---|---|---|
   | <img src="new-53-density-reading.png" width="300"> | <img src="new-53-density-default.png" width="300"> | <img src="new-53-density-compact.png" width="300"> |
   | <img src="new-53-density-reading-dark.png" width="300"> | <img src="new-53-density-default-dark.png" width="300"> | <img src="new-53-density-compact-dark.png" width="300"> |
   | <img src="proto-53-density-reading.png" width="300"> | <img src="proto-53-density-default.png" width="300"> | <img src="proto-53-density-compact.png" width="300"> |
   | <img src="proto-53-density-reading-dark.png" width="300"> | <img src="proto-53-density-default-dark.png" width="300"> | <img src="proto-53-density-compact-dark.png" width="300"> |

   </details>

7. **Are the formula editor's new sentences right?** The value popover's = button makes a value
   follow a formula, as a spreadsheet cell can. A straight sum such as `1 - CA1.occ` may name
   parameters. Any other formula reads user variables only. The prototype had no words for
   these four:
   - "A straight sum may name parameters. Any other formula reads user variables only." (shown
     while a formula is typed; boxed below)
   - "{X} is fixed by the model, so it can't follow a user variable." (a refusal)
   - "{A} already follow {B}." (Make equal over values that already follow another)
   - "The first in table order carries the freedom; the others follow it" (the Make equal
     button's tooltip; the browser draws it, so no picture shows it)

   Answer Yes, or name the one to change.
   Lean: Yes.

   <img src="q7-formula.png" width="640">

   <details><summary>Whole window, a refused formula with its offer, and Make equal</summary>

   <img src="q7-window.png" width="720">

   <img src="q7-refused.png" width="560">

   <img src="q7-equal.png" width="560">

   </details>

8. **The name list cuts its middle column. Which fix?** While a formula is typed, a list offers
   the names it may use. Each line gives the name, what it is, and its value. With two phases a
   name is a full path, such as `phases.1.cell.a`. The middle column then cuts its words:
   "Lattice paramet…". Option A: keep it as built. Option B: widen the popover
   past its 420 px. Option C: drop the middle column while the names are long.
   Lean: B, because the middle column says which parameter a path is.

   <img src="q8-names.png" width="640">

   <details><summary>Whole window (popover boxed)</summary>

   <img src="q8-window.png" width="720">

   </details>

9. **Are the export dialog's words right?** This is your idea of 17 December, built in the open
   pull request #2347. File › Export now has one row, "For another program…", in place of four.
   It opens one dialog. You pick the program. The dialog lists what that program's file cannot
   hold, and Export still writes the file. The words:
   - "For another program…" (the Export menu's row)
   - "Export for another program" (the dialog's title)
   - "Program" (the picker's label: TOPAS, FullProf, GSAS-II, GSAS)
   - "What the FullProf file cannot hold" (a heading; each line is the writer's own sentence)
   - "Notes" (a heading; what the file holds exactly but rietx will not read back)
   - "The FullProf file holds every setting." (shown when nothing is lost; screen 47b)
   - "Also writes x.xye beside it." (TOPAS and FullProf write the data file too)

   Answer Yes, or name the one to change.
   Lean: Yes.
   Seen in the picture: the Notes list names parameters by their internal paths
   (`phases.0.cell.a`). It repeats one note for each cell length, so the list scrolls.

   <img src="q9-export.png" width="560">

   <details><summary>Whole window, and the Export menu</summary>

   <img src="q9-window.png" width="720">

   <img src="q9-menu.png" width="420">

   </details>

10. **Keep the Plan menu's headings "Plans" and "rietx presets"?** You ruled that named plans
    live in rietx's settings folder. The Plan tab's menu now lists your saved plans above
    rietx's presets. It heads the two groups "Plans" and "rietx presets", the prototype's
    words. "Plans" shows only while a saved plan exists. The ghostshift lead settled these
    words from the prototype; this asks you to confirm them. Answer Yes or No.
    Lean: Yes.

    <img src="q10-plans.png" width="420">

    <details><summary>Whole window (menu boxed)</summary>

    <img src="q10-window.png" width="720">

    </details>

Two calls wait on you elsewhere and are not on this page. The background drawn through points
the user places has its own brief (WP-2382). A change to a user variable's limits records
several History nodes; one node would need a new Python verb. That verb is a new API name (WP-2378's
formula-editor entry).

## What changed since your last review

Built from your answers and notes of 17 December:

- The start screen shows the rietx mark, the wordmark and the version again (screen 01).
- ‹ and › sit at the plot's two edges, in line with the 2θ tick labels (screen 05).
- The Background graph has a new title (screen 07, question 3).
- The Interactive tab's sliders open on typical ranges under a lab source (screen 09, questions 4 and 5).
- Every tickbox has one drawing, so peak picking's boxes match Parameters (screen 32).
- A placeholder in a number box is set in the words' face.
- The value popover has its = button again (screen 23).
- The whole formula editor is built: the name list, the offers, Make equal (screens 48 to 49).
- User variables have their own section with an Add line (screen 50).
- An atom row shows ⋯ while hovered or selected (screen 24a, question 1).
- On a Mac, Control-click opens a row's menu.
- An anisotropic atom shows U<sup>ij</sup> as a matrix (screen 25, question 2).
- The space-group dialog searches every setting by number or symbol (screens 29 and 29b).
- The space-group dialog names each setting's crystal system.
- A plan can be saved under a name and reused in any project (screens 30, 51, 52).
- The Plan menu heads its groups "Plans" and "rietx presets" (screen 52, question 10).
- ⌘Z steps back across applied edits, runs and merges. Nothing on screen shows it.
- Settings has Density and Numbers (screens 19 and 53, question 6).
- Numbers now reaches the sliders, History's comparison and a series' values.
- Hovering a peak in the Pick list rings it on the plot, and the reverse.
- The command palette holds every command (screen 21).
- Each ? box names ⌘K at its foot (screen 22).
- The Series Patterns table shows each file's 2θ range and σ source (screen 41).
- The Map's recompute count moved to the status bar. Not photographed: see the note under Every screen.
- The note about a saved series that cannot be read sits above the Patterns list, in short sentences. Not photographed.

In the open pull request #2347:

- The File menu has Show in Finder (screen 16).
- One export dialog for another program (screens 17, 47 to 47c, question 9).

## Every screen

Each screen shows the new page on the left and the prototype on the right, light above dark.
**Changed** marks a screen that differs from the first page. **New** marks a screen the first page
did not have. The rest are unchanged since the first page, and their notes are the first page's.
"Matches" means no difference from the prototype was seen at this size; it is not a diff.

Not photographed: the Map's recompute count. It shows in the status bar for under a second per
pattern after a project with a saved series opens, and the driver missed it twice. Nor the note
for a saved series that cannot be read. It needs a series file written by a newer rietx. Six
states pass during a run, so they have a light picture only: 03, 35, 38, 40, 42 and 43.


### Start


**01. Start screen, no project open.** **Changed.** The mark, the wordmark and the version are back, as the prototype draws them (your note of 17 December). Departs as before: the examples carry full titles and descriptions.

| New page | Prototype |
|---|---|
| <img src="new-01-start.png" width="420"> | <img src="../proto-01-start.png" width="420"> |
| <img src="new-01-start-dark.png" width="420"> | <img src="proto-01-start-dark.png" width="420"> |

**02. New project.** Departs as before: Where is a text box with Browse…, where the prototype offers a folder menu. A placeholder is now in the words' face.

| New page | Prototype |
|---|---|
| <img src="new-02-new-project.png" width="420"> | <img src="../proto-02-new-project.png" width="420"> |
| <img src="new-02-new-project-dark.png" width="420"> | <img src="proto-02-new-project-dark.png" width="420"> |

**03. A project opened, never fitted.** New page only: the prototype opens the example already fitted.

| New page | Prototype |
|---|---|
| <img src="new-03-opened-unfitted.png" width="420"> | no prototype screen |

### Refinement: the graphs


**04. The whole window after a staged fit.** Departs as before: As ticked where the prototype has One cycle; no Extinction row. Group boxes show stage numbers (your ruling A on question 2 last time).

| New page | Prototype |
|---|---|
| <img src="new-04-refinement.png" width="420"> | <img src="../proto-04-refinement.png" width="420"> |
| <img src="new-04-refinement-dark.png" width="420"> | <img src="proto-04-refinement-dark.png" width="420"> |

**05. Pattern graph, zoomed.** **Changed.** ‹ and › sit at the plot's two edges, in line with the tick labels (your ruling). A tick label under a button is not drawn. Matches the prototype's place.

| New page | Prototype |
|---|---|
| <img src="new-05-pattern-zoomed.png" width="420"> | <img src="../proto-05-pattern-zoomed.png" width="420"> |
| <img src="new-05-pattern-zoomed-dark.png" width="420"> | <img src="proto-05-pattern-zoomed-dark.png" width="420"> |

**06. Peaks graph.** Departs as before: six windows in two columns, where the prototype draws three.

| New page | Prototype |
|---|---|
| <img src="new-06-peaks.png" width="420"> | <img src="../proto-06-peaks.png" width="420"> |
| <img src="new-06-peaks-dark.png" width="420"> | <img src="proto-06-peaks-dark.png" width="420"> |

**07. Background graph.** **Changed.** The title: question 3. Departs as before: no Points type. That is the separate decision on a background through points you place.

| New page | Prototype |
|---|---|
| <img src="new-07-background.png" width="420"> | <img src="../proto-07-background.png" width="420"> |
| <img src="new-07-background-dark.png" width="420"> | <img src="proto-07-background-dark.png" width="420"> |

**08. Structure graph.** Departs as before: PO₄ tetrahedra on balls, where the prototype shades Ca-centred polyhedra.

| New page | Prototype |
|---|---|
| <img src="new-08-structure.png" width="420"> | <img src="../proto-08-structure.png" width="420"> |
| <img src="new-08-structure-dark.png" width="420"> | <img src="proto-08-structure-dark.png" width="420"> |

### Refinement: the model panel


**09. Interactive tab.** **Changed.** Under a lab source each slider opens on its typical range: questions 4 and 5.

| New page | Prototype |
|---|---|
| <img src="new-09-interactive.png" width="420"> | <img src="../proto-09-interactive.png" width="420"> |
| <img src="new-09-interactive-dark.png" width="420"> | <img src="proto-09-interactive-dark.png" width="420"> |

**09b. Interactive tab, the phase's sliders.** **New.** The Lorentzian size and strain sliders of question 5. Seen in the picture: here the phase is headed "Phase 1" where Parameters says fluorapatite. This picture was taken after a History checkout. Not investigated.

| New page | Prototype |
|---|---|
| <img src="new-09b-interactive-lorentzian.png" width="420"> | no prototype screen |
| <img src="new-09b-interactive-lorentzian-dark.png" width="420"> | no prototype screen |

**10. Plan tab.** Departs as before: stages are named by the plan's own ids (scale_bkg, disp, …).

| New page | Prototype |
|---|---|
| <img src="new-10-plan.png" width="420"> | <img src="../proto-10-plan.png" width="420"> |
| <img src="new-10-plan-dark.png" width="420"> | <img src="proto-10-plan-dark.png" width="420"> |

**11. Text tab.** Matches.

| New page | Prototype |
|---|---|
| <img src="new-11-text.png" width="420"> | <img src="../proto-11-text.png" width="420"> |
| <img src="new-11-text-dark.png" width="420"> | <img src="proto-11-text-dark.png" width="420"> |

**23. Value popover (click a value).** **Changed.** The Formula line with its = button is back (your note "What happened to the equals button?").

| New page | Prototype |
|---|---|
| <img src="new-23-value-popover.png" width="420"> | no prototype screen |
| <img src="new-23-value-popover-dark.png" width="420"> | no prototype screen |

**48. A formula being typed, with the name list.** **New.** Question 7.

| New page | Prototype |
|---|---|
| <img src="new-48-formula-names.png" width="420"> | no prototype screen |
| <img src="new-48-formula-names-dark.png" width="420"> | no prototype screen |

**48b. A refused formula, with the fix it offers.** **New.** "Make CA1.biso a user variable" creates the variable and ties the value to it.

| New page | Prototype |
|---|---|
| <img src="new-48b-formula-refused.png" width="420"> | no prototype screen |
| <img src="new-48b-formula-refused-dark.png" width="420"> | no prototype screen |

**49. Two values picked: Make equal.** **New.** ⌘-click picks a second value.

| New page | Prototype |
|---|---|
| <img src="new-49-make-equal.png" width="420"> | no prototype screen |
| <img src="new-49-make-equal-dark.png" width="420"> | no prototype screen |

**50. User variables: the Add line.** **New.** A section of its own under the last band, as you ruled on 8 November.

| New page | Prototype |
|---|---|
| <img src="new-50-add-variable.png" width="420"> | no prototype screen |
| <img src="new-50-add-variable-dark.png" width="420"> | no prototype screen |

**54. The name list on the two-phase NAC + CaF₂ example.** **New.** Question 8.

| New page | Prototype |
|---|---|
| <img src="new-54-nac-formula-names.png" width="420"> | no prototype screen |
| <img src="new-54-nac-formula-names-dark.png" width="420"> | no prototype screen |

**24a. An atom row under the pointer, with its ⋯.** **New.** Question 1.

| New page | Prototype |
|---|---|
| <img src="new-24a-atom-row-hover.png" width="420"> | no prototype screen |
| <img src="new-24a-atom-row-hover-dark.png" width="420"> | no prototype screen |

**24. Atom menu, opened from the ⋯.** **Changed.** The ⋯ opens it, and so does Control-click on a Mac.

| New page | Prototype |
|---|---|
| <img src="new-24-atom-menu.png" width="420"> | no prototype screen |
| <img src="new-24-atom-menu-dark.png" width="420"> | no prototype screen |

**25. U<sup>ij</sup> of an anisotropic atom.** **Changed.** The matrix of your ruling: question 2. No plan stage frees the U<sup>ij</sup>, so their boxes are unticked.

| New page | Prototype |
|---|---|
| <img src="new-25-uij-matrix.png" width="420"> | no prototype screen |
| <img src="new-25-uij-matrix-dark.png" width="420"> | no prototype screen |

**26. Instrument menu.** Prototype counterpart not photographed.

| New page | Prototype |
|---|---|
| <img src="new-26-instrument-menu.png" width="420"> | no prototype screen |
| <img src="new-26-instrument-menu-dark.png" width="420"> | no prototype screen |

**27. Instrument editor (Source and geometry…).** Prototype counterpart not photographed.

| New page | Prototype |
|---|---|
| <img src="new-27-instrument-editor.png" width="420"> | no prototype screen |
| <img src="new-27-instrument-editor-dark.png" width="420"> | no prototype screen |

**28. Phase menu.** Prototype counterpart not photographed.

| New page | Prototype |
|---|---|
| <img src="new-28-phase-menu.png" width="420"> | no prototype screen |
| <img src="new-28-phase-menu-dark.png" width="420"> | no prototype screen |

**29. Change space group.** **Changed.** A list of every setting gemmi knows: number, symbol, any origin or axes choice, and the crystal system (your note on screen 29).

| New page | Prototype |
|---|---|
| <img src="new-29-space-group.png" width="420"> | no prototype screen |
| <img src="new-29-space-group-dark.png" width="420"> | no prototype screen |

**29b. Change space group, "P 6" typed.** **New.** Typing a number or part of a symbol narrows the list.

| New page | Prototype |
|---|---|
| <img src="new-29b-space-group-search.png" width="420"> | no prototype screen |
| <img src="new-29b-space-group-search-dark.png" width="420"> | no prototype screen |

**30. Plan menu, no saved plan.** **Changed.** Save as new plan…, Revert to “My plan” and Delete this plan are built. The presets carry their titles.

| New page | Prototype |
|---|---|
| <img src="new-30-plan-menu.png" width="420"> | <img src="../proto-30-plan-menu.png" width="420"> |
| <img src="new-30-plan-menu-dark.png" width="420"> | <img src="proto-30-plan-menu-dark.png" width="420"> |

**51. Save as new plan…** **New.** The name form, "My plan" by default, as the prototype has it. A name already taken is refused.

| New page | Prototype |
|---|---|
| <img src="new-51-save-plan.png" width="420"> | no prototype screen |
| <img src="new-51-save-plan-dark.png" width="420"> | no prototype screen |

**52. Plan menu with a saved plan.** **New.** The headings of question 10. Matches the prototype (its screen 30).

| New page | Prototype |
|---|---|
| <img src="new-52-plan-menu-saved.png" width="420"> | no prototype screen |
| <img src="new-52-plan-menu-saved-dark.png" width="420"> | no prototype screen |

### Refinement: the bottom panel


**12. Console.** Matches.

| New page | Prototype |
|---|---|
| <img src="new-12-console.png" width="420"> | <img src="../proto-12-console.png" width="420"> |
| <img src="new-12-console-dark.png" width="420"> | <img src="proto-12-console-dark.png" width="420"> |

**13. History, Graph view.** New page adds the Graph view beside the Table view.

| New page | Prototype |
|---|---|
| <img src="new-13-history-graph.png" width="420"> | <img src="../proto-13-history-graph.png" width="420"> |
| <img src="new-13-history-graph-dark.png" width="420"> | <img src="proto-13-history-graph-dark.png" width="420"> |

**14. History, Table view.** The prototype's History is this table.

| New page | Prototype |
|---|---|
| <img src="new-14-history-table.png" width="420"> | no prototype screen |
| <img src="new-14-history-table-dark.png" width="420"> | no prototype screen |

**15. Report.** New page only: the report is a bottom tab.

| New page | Prototype |
|---|---|
| <img src="new-15-report.png" width="420"> | no prototype screen |
| <img src="new-15-report-dark.png" width="420"> | no prototype screen |

### Menus, dialogs and help


**16. File menu.** **Changed** (open pull request #2347). Show in Finder is built. Matches.

| New page | Prototype |
|---|---|
| <img src="new-16-file-menu.png" width="420"> | <img src="../proto-16-file-menu.png" width="420"> |
| <img src="new-16-file-menu-dark.png" width="420"> | <img src="proto-16-file-menu-dark.png" width="420"> |

**17. File › Export.** **Changed** (open pull request #2347). One row, For another program…, replaces the four program rows.

| New page | Prototype |
|---|---|
| <img src="new-17-file-export.png" width="420"> | <img src="../proto-17-file-export.png" width="420"> |
| <img src="new-17-file-export-dark.png" width="420"> | <img src="proto-17-file-export-dark.png" width="420"> |

**47. Export for another program, FullProf picked.** **New** (open pull request #2347). Question 9. The prototype has no such dialog.

| New page | Prototype |
|---|---|
| <img src="new-47-export-fullprof.png" width="420"> | no prototype screen |
| <img src="new-47-export-fullprof-dark.png" width="420"> | no prototype screen |

**47b. Export for another program, TOPAS picked.** **New.** Nothing is lost, so it says "The TOPAS file holds every setting."

| New page | Prototype |
|---|---|
| <img src="new-47b-export-topas.png" width="420"> | no prototype screen |
| <img src="new-47b-export-topas-dark.png" width="420"> | no prototype screen |

**47c. Export for another program, GSAS-II picked.** **New.**

| New page | Prototype |
|---|---|
| <img src="new-47c-export-gsas2.png" width="420"> | no prototype screen |
| <img src="new-47c-export-gsas2-dark.png" width="420"> | no prototype screen |

**18. Workflow menu.** Matches.

| New page | Prototype |
|---|---|
| <img src="new-18-workflow-menu.png" width="420"> | <img src="../proto-18-workflow-menu.png" width="420"> |
| <img src="new-18-workflow-menu-dark.png" width="420"> | <img src="proto-18-workflow-menu-dark.png" width="420"> |

**19. Settings.** **Changed.** Density and Numbers, as the prototype draws them. Theme keeps Match system, and the version shows.

| New page | Prototype |
|---|---|
| <img src="new-19-settings.png" width="420"> | <img src="../proto-19-settings.png" width="420"> |
| <img src="new-19-settings-dark.png" width="420"> | <img src="proto-19-settings-dark.png" width="420"> |

**53. Settings › Density: Default.** **New.** Reading and Compact are under question 6.

| New page | Prototype |
|---|---|
| <img src="new-53-density-default.png" width="420"> | <img src="proto-53-density-default.png" width="420"> |
| <img src="new-53-density-default-dark.png" width="420"> | <img src="proto-53-density-default-dark.png" width="420"> |

**20. Keyboard shortcuts (?).** New page only.

| New page | Prototype |
|---|---|
| <img src="new-20-keys.png" width="420"> | no prototype screen |
| <img src="new-20-keys-dark.png" width="420"> | no prototype screen |

**21. Command palette (⌘K).** **Changed.** It holds every command, the view and context menus' entries among them. New page only.

| New page | Prototype |
|---|---|
| <img src="new-21-palette.png" width="420"> | no prototype screen |
| <img src="new-21-palette-dark.png" width="420"> | no prototype screen |

**22. A ? box.** **Changed.** "Show all commands ⌘K" at its foot.

| New page | Prototype |
|---|---|
| <img src="new-22-help-box.png" width="420"> | <img src="../proto-22-help-box.png" width="420"> |
| <img src="new-22-help-box-dark.png" width="420"> | <img src="proto-22-help-box-dark.png" width="420"> |

### Peaks and indexing


**31. Pick peaks, before picking.** Matches.

| New page | Prototype |
|---|---|
| <img src="new-31-pick-peaks-empty.png" width="420"> | <img src="../proto-31-pick-peaks-empty.png" width="420"> |
| <img src="new-31-pick-peaks-empty-dark.png" width="420"> | <img src="proto-31-pick-peaks-empty-dark.png" width="420"> |

**32. Pick peaks, picked.** **Changed.** The list's tickboxes take the Parameters panel's drawing (your note). The driver's zoom to 20-40° did not take this time, so the whole pattern shows.

| New page | Prototype |
|---|---|
| <img src="new-32-pick-peaks.png" width="420"> | <img src="../proto-32-pick-peaks.png" width="420"> |
| <img src="new-32-pick-peaks-dark.png" width="420"> | <img src="proto-32-pick-peaks-dark.png" width="420"> |

**33. Fit peaks.** Departs as before: no shading under each line's component.

| New page | Prototype |
|---|---|
| <img src="new-33-fit-peaks.png" width="420"> | <img src="../proto-33-fit-peaks.png" width="420"> |
| <img src="new-33-fit-peaks-dark.png" width="420"> | <img src="proto-33-fit-peaks-dark.png" width="420"> |

**35. Index, while searching.** Matches.

| New page | Prototype |
|---|---|
| <img src="new-35-index-running.png" width="420"> | <img src="../proto-35-index-running.png" width="420"> |
| no dark picture (a state that passes during a run) | <img src="proto-35-index-running-dark.png" width="420"> |

**36. Index, candidates; #1 chosen, #2 hovered.** Departs as before: lengths and angles have a column each.

| New page | Prototype |
|---|---|
| <img src="new-36-index.png" width="420"> | <img src="../proto-36-index.png" width="420"> |
| <img src="new-36-index-dark.png" width="420"> | <img src="proto-36-index-dark.png" width="420"> |

**37. Judge.** Departs as before: Pawley where the prototype says Le Bail (your ruling of 27 November).

| New page | Prototype |
|---|---|
| <img src="new-37-judge.png" width="420"> | <img src="../proto-37-judge.png" width="420"> |
| <img src="new-37-judge-dark.png" width="420"> | <img src="proto-37-judge-dark.png" width="420"> |

**38. Judge, extinctions screened.** As screen 37.

| New page | Prototype |
|---|---|
| <img src="new-38-judge-screened.png" width="420"> | <img src="../proto-38-judge-screened.png" width="420"> |
| no dark picture (a state that passes during a run) | <img src="proto-38-judge-screened-dark.png" width="420"> |

### Series (13 simulated patterns of a heating ramp)


**40. Patterns, empty.** New page only state.

| New page | Prototype |
|---|---|
| <img src="new-40-series-empty.png" width="420"> | no prototype screen |

**41. Patterns, loaded.** **Changed.** The 2θ and σ columns are built.

| New page | Prototype |
|---|---|
| <img src="new-41-series-patterns.png" width="420"> | <img src="../proto-41-series-patterns.png" width="420"> |
| <img src="new-41-series-patterns-dark.png" width="420"> | <img src="proto-41-series-patterns-dark.png" width="420"> |

**42. First fit.** Matches.

| New page | Prototype |
|---|---|
| <img src="new-42-series-first-fit.png" width="420"> | <img src="../proto-42-series-first-fit.png" width="420"> |
| no dark picture (a state that passes during a run) | <img src="proto-42-series-first-fit-dark.png" width="420"> |

**43. Run, in flight.** Matches.

| New page | Prototype |
|---|---|
| <img src="new-43-series-running.png" width="420"> | <img src="../proto-43-series-running.png" width="420"> |
| no dark picture (a state that passes during a run) | <img src="proto-43-series-running-dark.png" width="420"> |

**44. Results.** Matches.

| New page | Prototype |
|---|---|
| <img src="new-44-series-results.png" width="420"> | <img src="../proto-44-series-results.png" width="420"> |
| <img src="new-44-series-results-dark.png" width="420"> | <img src="proto-44-series-results-dark.png" width="420"> |

**45. Trends.** Matches.

| New page | Prototype |
|---|---|
| <img src="new-45-series-trends.png" width="420"> | <img src="../proto-45-series-trends.png" width="420"> |
| <img src="new-45-series-trends-dark.png" width="420"> | <img src="proto-45-series-trends-dark.png" width="420"> |

**46. Map.** Matches.

| New page | Prototype |
|---|---|
| <img src="new-46-series-map.png" width="420"> | <img src="../proto-46-series-map.png" width="420"> |
| <img src="new-46-series-map-dark.png" width="420"> | <img src="proto-46-series-map-dark.png" width="420"> |

## Where each feature of the first GUI lives

The first page's inventory is unchanged, and it is [there](../README.md#where-each-feature-of-the-first-gui-lives).
Its nine open gaps are all built now. Rows 6, 13, 117, 178, 236, 242 and 251 came with gap
group 3. Row 94 (the = button) and row 104 (Save as new plan…) followed your answers of
17 December. The inventory walk's list of gaps is empty.

*Claude wrote this page and took its pictures.*
