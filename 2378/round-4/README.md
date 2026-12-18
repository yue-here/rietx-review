# WP-2378, fourth look: the screens that changed since round 3

This is the fourth review page for the GUI swap. Round 3 is
[here](../round-3/README.md). This page shows only the screens that changed after your round-3
notes of 18 December, each beside its round-3 picture. The Plan menu's new order and the
Background tab's Manual type are here too, since round 3 lacked them. Every other screen is as
round 3 showed it.

The pictures are whole windows at 1440 × 900, light above dark. Click one to see it at full
size. The data is the fluorapatite example (the GSAS-II tutorial's lab Cu Kα pattern), fitted
with the default staged plan. Screen 54 uses the NAC + CaF₂ example, because it needs two
phases. Screens 02, 02b and 54 were taken after the project was reopened, so their graphs show
the observed pattern only. Screens 07b and 25 show CA1 made anisotropic, as round 3 did for 25.
The tree is the swap's branch `wp2378-swap` at 43dd9a1ca, with `main` at a2363db65 and the
round-3 shell fixes (yue-here/rietx#2371, at 8222d9162) merged in. Its GUI was built from
source.

## What to decide

1. **Do these screens clear the swap?** This is the swap's last precondition. Option A: yes.
   The swap's pull request (yue-here/rietx#2369) goes ready to merge. Option B: name the
   screens to fix first. Each becomes a checklist item before the swap merges.
   Lean: A, because each screen below carries the change your note asked for. One defect was
   seen and is not fixed: on screen 07 the graph's title is cut (below).
2. **May the style guide's findings-list rule be amended?** `gui/STYLE.md` said each line of
   a findings list names the thing and its state. On screen 47, a setting the file leaves out
   wholly now shows its name alone under "Cannot be exported:", since the heading states it.
   Option A: amend the rule to say so. Option B: keep the rule, and write the state on each
   line again. Lean: A, because repeating the heading on every line is what you found hard to
   parse.
3. **Should the formula name list show an instrument value by its short accepted name?** The
   name list writes `instrument.geometry.sample_displacement`. The formula reader already
   accepts `geometry.sample_displacement`. Option A: show the short name, so fluorapatite's
   list narrows from 48.9em to about 42em (screen 48). Option B: keep the full path, which is
   what the Text tab and the Python API print. This changes the names a person sees and types.
   Lean: none; it is your call on naming.

## Seen, not fixed

**The Background graph's title is cut.** At 1440 × 900 it now reads "Background (±3 e…".
Round 3 showed "Background (±3 esd)" whole. Two changes widened the row: the Type choice
gained Manual (WP-2382), and the Band choice reads `±3 ±15 ±60 esd` (round-3 note 7). The
manual's narrower screenshot cuts it the same way. Fixing it is a layout choice, so it is
left for you: for example the controls could move to a second row, or the title could drop
its "±3 esd", which the Band choice now states.

<img src="new-07-background.png" width="640">

## The screens

### Start and dialogs
**02. New project.**

> Choose a pattern file button is a button within a box. Do we need both? Also, choose a pattern file is written twice, once in the pattern section and once at the bottom. Finally, just to confirm, are the text fields for project consistent with our other text field formats?

What changed: The dashed box is the file control itself, and the button inside it went. The footer's "Choose a pattern file." is hidden while the box asks; Create's hover gives the reason. The Name and Where fields did not match the others. They now take one drawing (yue-here/rietx#2371).

Rejected: rewording the footer line, which still says the same thing twice.

| Round 4 | Round 3 |
|---|---|
| <img src="new-02-new-project.png" width="420"> | <img src="../round-3/new-02-new-project.png" width="420"> |
| <img src="new-02-new-project-dark.png" width="420"> | <img src="../round-3/new-02-new-project-dark.png" width="420"> |

**02b. Choose a folder (Save a copy › Browse…). New to the review.**

What changed: Its text field now takes the one drawing every dialog field takes, as New project's Name and Where do: the strong rule, an 8 px radius and a button's height. The Use this directory button also kept wrapping onto two lines beside a long path, cut by its own height. It now keeps its words on one line, and the path wraps.

Rejected: each dialog keeps its own field drawing, which made two drawings for one job.

| Light | Dark |
|---|---|
| <img src="new-02b-folder-browser.png" width="420"> | <img src="new-02b-folder-browser-dark.png" width="420"> |

**10b. Plan settings. New to the review.**

What changed: Its text field now takes the one drawing every dialog field takes, as New project's Name and Where do: the strong rule, an 8 px radius and a button's height.

Rejected: each dialog keeps its own field drawing, which made two drawings for one job.

| Light | Dark |
|---|---|
| <img src="new-10b-plan-settings.png" width="420"> | <img src="new-10b-plan-settings-dark.png" width="420"> |

**27. Instrument editor (Source and geometry…).**

What changed: Its text field now takes the one drawing every dialog field takes, as New project's Name and Where do: the strong rule, an 8 px radius and a button's height.

Rejected: each dialog keeps its own field drawing, which made two drawings for one job.

| Round 4 | Round 3 |
|---|---|
| <img src="new-27-instrument-editor.png" width="420"> | <img src="../round-3/new-27-instrument-editor.png" width="420"> |
| <img src="new-27-instrument-editor-dark.png" width="420"> | <img src="../round-3/new-27-instrument-editor-dark.png" width="420"> |

**28b. Rename… from the phase menu. New to the review.**

What changed: Its text field now takes the one drawing every dialog field takes, as New project's Name and Where do: the strong rule, an 8 px radius and a button's height. Change species…, Add atom… and Save as new plan use the same small form.

Rejected: each dialog keeps its own field drawing, which made two drawings for one job.

| Light | Dark |
|---|---|
| <img src="new-28b-rename-phase.png" width="420"> | <img src="new-28b-rename-phase-dark.png" width="420"> |

**51. Save as new plan…**

What changed: Its text field now takes the one drawing every dialog field takes, as New project's Name and Where do: the strong rule, an 8 px radius and a button's height.

Rejected: each dialog keeps its own field drawing, which made two drawings for one job.

| Round 4 | Round 3 |
|---|---|
| <img src="new-51-save-plan.png" width="420"> | <img src="../round-3/new-51-save-plan.png" width="420"> |
| <img src="new-51-save-plan-dark.png" width="420"> | <img src="../round-3/new-51-save-plan-dark.png" width="420"> |

### Graphs

**07. Background graph.**

> The total reads ± 3 ESD, but band drawn is indicated at X1. What does that mean? Can the user adjust the ESD?

What changed: The band is drawn at 3 esd, and ×5 and ×20 multiplied it to 15 and 60 esd. The Band choice now reads `±3 ±15 ±60 esd`, the numbers the title carries. Yes, the width can be chosen, among those three. The Type choice also gained Manual (WP-2382). The title is now cut; see above.

Rejected: keeping `×1 ×5 ×20` and writing both numbers in the title, which is more words for one number.

| Round 4 | Round 3 |
|---|---|
| <img src="new-07-background.png" width="420"> | <img src="../round-3/new-07-background.png" width="420"> |
| <img src="new-07-background-dark.png" width="420"> | <img src="../round-3/new-07-background-dark.png" width="420"> |

**07b. Background graph, Type › Manual. New to the review.**

What changed: A background drawn through points you place (WP-2382, yue-here/rietx#2364). Choosing Manual seeds points on the current curve. A click on empty space adds a point, a drag moves one, Option-click deletes one. Each point's bar holds it or lets it refine. The Curve row switches between a cubic spline and straight lines.

Rejected: none recorded on this screen; WP-2382 holds the design record.

| Light | Dark |
|---|---|
| <img src="new-07b-background-manual.png" width="420"> | <img src="new-07b-background-manual-dark.png" width="420"> |

**08. Structure graph.**

> I don't like that polyhedra is in line with the atom options. It currently looks like it's a type of atom or something.

What changed: The polyhedra follow a rule after the species, and `Polyhedra` is a checkbox with the word beside it. The species stay switches.

Rejected: the polyhedra on a second line under the species, which costs the graph a line of height.

| Round 4 | Round 3 |
|---|---|
| <img src="new-08-structure.png" width="420"> | <img src="../round-3/new-08-structure.png" width="420"> |
| <img src="new-08-structure-dark.png" width="420"> | <img src="../round-3/new-08-structure-dark.png" width="420"> |

### The model panel

**25. U<sup>ij</sup> of an anisotropic atom.**

> The UIJ matrix looks good now. The angstrom squared symbol should sit in the middle of the matrix rather than at the top, vertical alignment wise. In terms of refinement, can these terms be refined separately, or are they always refined together? If so, do we have enough refinement toggles?

What changed: `Å²` is one cell spanning the matrix's three rows, within half a pixel of its middle. The answer: each element the site lets move is its own parameter, so they refine separately. The box left of the bracket frees or fixes the whole tensor. The matrix's ⋯ lists Refine U₁₁ and the rest, one per independent element. GSAS-II has one flag per atom; FullProf and TOPAS take one per element.

Rejected: adding a toggle per element on the matrix itself; the box covers the usual case and the menu the rare one.

| Round 4 | Round 3 |
|---|---|
| <img src="new-25-uij-matrix.png" width="420"> | <img src="../round-3/new-25-uij-matrix.png" width="420"> |
| <img src="new-25-uij-matrix-dark.png" width="420"> | <img src="../round-3/new-25-uij-matrix-dark.png" width="420"> |

**29. Change space group.**

> For the space group selection panel, can we show some headings on the columns? Give me one second. There's also something off about the aesthetics. Can you have a think about it?

What changed: The list heads its columns `No.`, `Symbol` and `Crystal system`, and the heads stay in view while it scrolls. A setting is a muted word after its symbol, so the empty fourth column went. The list sits on the dialog's ground between two rules, where it was a bordered white box inside the dialog's box. The search field takes the one dialog-field drawing.

Rejected: the heads over the old bordered box, which is the box-inside-a-box of screen 02.

| Round 4 | Round 3 |
|---|---|
| <img src="new-29-space-group.png" width="420"> | <img src="../round-3/new-29-space-group.png" width="420"> |
| <img src="new-29-space-group-dark.png" width="420"> | <img src="../round-3/new-29-space-group-dark.png" width="420"> |

**29b. Change space group, "P 6" typed.**

What changed: As screen 29.

Rejected: as screen 29.

| Round 4 | Round 3 |
|---|---|
| <img src="new-29b-space-group-search.png" width="420"> | <img src="../round-3/new-29b-space-group-search.png" width="420"> |
| <img src="new-29b-space-group-search-dark.png" width="420"> | <img src="../round-3/new-29b-space-group-search-dark.png" width="420"> |

**30. Plan menu, no saved plan.**

> It's almost impossible to see the difference between the heading and the actual plans. Can we use structural elements instead to separate them out?

What changed: A rule stands above each group's heading after the first, and the heading is set out to the tick's column, left of the labels (yue-here/rietx#2371). From your ruling of 18 December ("we should order the plans by usefulness … can we auto-hide plans that aren't applicable", then "dim unavailable items"), the built-in plans run general-purpose, then lab, then series, then magnetic, and a plan this project cannot use is greyed. Its hover says why. On fluorapatite the series plan and the two magnetic plans grey (yue-here/rietx#2368).

Rejected: a tinted band behind each heading, which reads as a hovered row; and hiding a plan the project cannot use, which you replaced with dimming.

| Round 4 | Round 3 |
|---|---|
| <img src="new-30-plan-menu.png" width="420"> | <img src="../round-3/new-30-plan-menu.png" width="420"> |
| <img src="new-30-plan-menu-dark.png" width="420"> | <img src="../round-3/new-30-plan-menu-dark.png" width="420"> |

**52. Plan menu with a saved plan.**

What changed: As screen 30, with the Saved plans group first.

Rejected: as screen 30.

| Round 4 | Round 3 |
|---|---|
| <img src="new-52-plan-menu-saved.png" width="420"> | <img src="../round-3/new-52-plan-menu-saved.png" width="420"> |
| <img src="new-52-plan-menu-saved-dark.png" width="420"> | <img src="../round-3/new-52-plan-menu-saved-dark.png" width="420"> |

**48. A formula being typed, with the name list.**

> Is there no way of defining formulas such as CA1 plus CA2 and then parsing it internally?

What changed: There is: a sum already worked, and any formula linear in its names is a tie. The hint now shows one, `(CA1.biso + CA2.biso)/2`. A bare atom label is refused by name: "CA1 is an atom. Name one of its values, such as CA1.occ." Before, `CA1` read as an unknown user variable.

Rejected: reading a bare `CA1` as the edited value's own field. It was not built, because the input leaves a choice open, and design rule 1 surfaces such a choice.

| Round 4 | Round 3 |
|---|---|
| <img src="new-48-formula-names.png" width="420"> | <img src="../round-3/new-48-formula-names.png" width="420"> |
| <img src="new-48-formula-names-dark.png" width="420"> | <img src="../round-3/new-48-formula-names-dark.png" width="420"> |

**50. The links row, with User variables.**

> If we have a user variables heading, should there also be a user variables hyperlink at the top?

What changed: The links row under the filter ends with `User variables`, before any variable exists as well as after. Round 3's picture is the Add line it jumps to.

Rejected: none recorded.

| Round 4 | Round 3 |
|---|---|
| <img src="new-50-user-variables-link.png" width="420"> | <img src="../round-3/new-50-add-variable.png" width="420"> |
| <img src="new-50-user-variables-link-dark.png" width="420"> | <img src="../round-3/new-50-add-variable-dark.png" width="420"> |

**54. The name list on the two-phase NAC + CaF₂ example.**

> The panel is currently too wide in the example. Can we auto-scale the width up to a maximum? Otherwise, the value is very far from the name of the parameter and description

What changed: The popover takes the width its whole name list needs, up to the 50em it had, and typing never resizes it. On this example it is 42.4em, where it was 50em. Fluorapatite's still asks 48.9em for `instrument.geometry.sample_displacement` (question 3).

Rejected: moving the value next to the name, which leaves a short name far from its value, since the name column is as wide as the longest name.

| Round 4 | Round 3 |
|---|---|
| <img src="new-54-nac-formula-names.png" width="420"> | <img src="../round-3/new-54-nac-formula-names.png" width="420"> |
| <img src="new-54-nac-formula-names-dark.png" width="420"> | <img src="../round-3/new-54-nac-formula-names-dark.png" width="420"> |

### The bottom panel and the export dialog

**13. History, Graph view, a row picked.**

> In the history graph view, I don't like how the orange line highlight touches the graph node. There should definitely be some space between them.

What changed: The rails sit 10 px further in, so the node's ring stands 8 px clear of the picked row's 3 px bar (yue-here/rietx#2371).

Rejected: none recorded.

| Round 4 | Round 3 |
|---|---|
| <img src="new-13-history-graph.png" width="420"> | <img src="../round-3/new-13-history-graph.png" width="420"> |
| <img src="new-13-history-graph-dark.png" width="420"> | <img src="../round-3/new-13-history-graph-dark.png" width="420"> |

**47. Export for another program, FullProf picked.**

> I don't like how the program selection bar extends far beyond the text. There's too much empty gray on the right. Instead of not exported, should we say cannot be exported? The text blocks below is still quite difficult to parse. Can you have a think about how to make it more aesthetically pleasing? It looks like a lot of similar text, and there's not enough to distinguish where the eye should be drawn.

What changed: The Program choice is as wide as its words. The heading reads `Cannot be exported:`. A setting the file leaves out wholly is its name alone, and those come first in their group; one stated in part follows, with `partly: …` beside it in the muted ink. Group names take the muted ink, settings the ink, the heading the heading weight (question 2).

Rejected: `cannot be exported` on every line, which repeats the heading down the list; and the right-hand column `partly` had, which put the detail far from its name.

| Round 4 | Round 3 |
|---|---|
| <img src="new-47-export-fullprof.png" width="420"> | <img src="../round-3/new-47-export-fullprof.png" width="420"> |
| <img src="new-47-export-fullprof-dark.png" width="420"> | <img src="../round-3/new-47-export-fullprof-dark.png" width="420"> |

**47b. Export for another program, TOPAS picked.**

What changed: As screen 47. TOPAS keeps every setting.

Rejected: as screen 47.

| Round 4 | Round 3 |
|---|---|
| <img src="new-47b-export-topas.png" width="420"> | <img src="../round-3/new-47b-export-topas.png" width="420"> |
| <img src="new-47b-export-topas-dark.png" width="420"> | <img src="../round-3/new-47b-export-topas-dark.png" width="420"> |

**47c. Export for another program, GSAS-II picked.**

What changed: As screen 47.

Rejected: as screen 47.

| Round 4 | Round 3 |
|---|---|
| <img src="new-47c-export-gsas2.png" width="420"> | <img src="../round-3/new-47c-export-gsas2.png" width="420"> |
| <img src="new-47c-export-gsas2-dark.png" width="420"> | <img src="../round-3/new-47c-export-gsas2-dark.png" width="420"> |

## Round 4b: the fixes for your round-4 notes

Built on the swap's branch, [PR #2369](https://github.com/yue-here/rietx/pull/2369). Whole windows at 1440 × 900, the page served at `/`. Each pair sets round 4b beside round 4. Claude wrote this section.

**07. Background graph.**

Your note: "background: drop the title completely, since it's aleady in the tab. Can we drop the +- in the band size too? looks cluttered. Either use it once or not at all."

What changed: The title is gone, so nothing is cut at this width. The band reads `Band ± 3 15 60 esd`, with the ± once. Once rather than never, so the numbers still read as half-widths without a hover. While pending holds redraw the band, the title line says `Preview`.

| Round 4b | Round 4 |
|---|---|
| <img src="4b-07-background.png" width="420"> | <img src="new-07-background.png" width="420"> |
| <img src="4b-07-background-dark.png" width="420"> | <img src="new-07-background-dark.png" width="420"> |

**02b. Choose a folder.**

Your note: "for choose a folder, does every existing folder get a edge-connected rounded rectangle? this feels inconsistent with our aesthetics."

What changed: Yes, each was an outlined button. Each folder is now a row, drawn as the start screen's Recent list draws one. A row has no outline and no ground at rest. The row under the pointer takes the hover ground, as `nac.rex/` does here.

| Round 4b | Round 4 |
|---|---|
| <img src="4b-02b-folder-browser.png" width="420"> | <img src="new-02b-folder-browser.png" width="420"> |
| <img src="4b-02b-folder-browser-dark.png" width="420"> | <img src="new-02b-folder-browser-dark.png" width="420"> |

**08. Structure viewer.**

Your note: "structure viewer: are the atoms toggle-able? aside from balls or ellipsoids, we should also be able to switch them on/off."

What changed: They were not, as a whole. Each species could be hidden alone. An `Atoms` box now heads the species in the key, as `Polyhedra` heads its group. It starts ticked. Untick it and the balls or ellipsoids go, while the bonds and polyhedra stay. The species switches still hide a species' bonds.

| Round 4b, atoms on | Round 4 |
|---|---|
| <img src="4b-08-structure.png" width="420"> | <img src="new-08-structure.png" width="420"> |
| <img src="4b-08-structure-dark.png" width="420"> | <img src="new-08-structure-dark.png" width="420"> |

| Round 4b, atoms off, light | Round 4b, atoms off, dark |
|---|---|
| <img src="4b-08b-structure-atoms-off.png" width="420"> | <img src="4b-08b-structure-atoms-off-dark.png" width="420"> |

**48. The formula name list's instrument names.**

Your answer to round 3's question: "go on all".

What changed: An instrument value is listed by the short name the formula reader takes, `geometry.sample_displacement` for `instrument.geometry.sample_displacement`. A short name is used only where the reader takes it back to the same value. Fluorapatite's popover is now 42.4em wide, down from 48.9em, and no name is cut.

| Round 4b, light | Round 4b, dark |
|---|---|
| <img src="4b-48-formula-names.png" width="420"> | <img src="4b-48-formula-names-dark.png" width="420"> |
