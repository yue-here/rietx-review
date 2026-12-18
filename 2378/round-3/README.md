# WP-2378, third look: the GUI served at `/`, beside the prototype

This is the third review page for the GUI swap. The second page is
[here](../round-2/README.md). This page shows the page the swap's pull request serves at `/`.
The old page is deleted in that pull request, so these are the only screens rietx has.

One thing is asked of you: answer the question under What to decide. Skim What changed since
your last review. Then look at the screens marked **Changed**. The others are as you saw them
on 17 December.

The pictures are whole windows at 1440 × 900, light and dark. Click one to see it at full size. The data is
the fluorapatite example (the GSAS-II tutorial's lab Cu Kα pattern), fitted with the default
staged plan. Screen 54 uses the NAC + CaF₂ example, because it needs two phases. The Series
screens use 13 patterns simulated from the fitted fluorapatite model, as last time. The tree is
the swap's branch `wp2378-swap` at e54748789, with `main` at 0b672009b merged in. Its GUI was
built from source. The prototype is the workshop's, frozen on 8 November 2026.

## What to decide

1. **Do these screens clear the swap?** This is the swap's last precondition: you look at
   every screen of the page served at `/`. Option A: yes. The swap's pull request goes ready
   once the two open pull requests below have merged into it. Option B: name the screens to
   fix first. Each one becomes a checklist item before the swap merges.
   Lean: A, because every screen below is as you saw it in round 2 or carries a change you
   asked for. Questions still open from round 2's follow-ups are not repeated here.

## What changed since your last review

Built from your answers of 17 and 18 December:

- One export dialog for another program, with a short list of what each file leaves out
  (yue-here/rietx#2347; screens 17, 47 to 47c).
- The rest of the formula editor: the name list, the offers, Make equal and the variables
  section (yue-here/rietx#2360; screens 48 to 50 and 54).
- Every tab names a phase from the structure, so a History checkout no longer shows
  "Phase 1" (yue-here/rietx#2361; screen 09b).
- x, y and z head their columns. An anisotropic atom's U<sup>ij</sup> names each element and
  has one box for the whole tensor. The formula hint says a linear formula may name
  parameters. The name list is wider (yue-here/rietx#2362; screens 25, 48, 54).
- The atom row's ⋯ sits clear of the splitter and the name (yue-here/rietx#2362; screen 24a).
- The Background graph's title reads "Background (±3 esd)" (yue-here/rietx#2363; screen 07).
- Each slider opens around its value, with its two ends as fields beside the track (yue-here/rietx#2363;
  screens 09 and 09b).
- The Plan menu's headings take the style guide's heading weight (yue-here/rietx#2363; screens 30 and 52).
  Their words still wait on you.
- The model panel opens at the width the atom table needs, so Biso is no longer cut (yue-here/rietx#2366;
  screens 04 and 25).
- `/` serves this page, and `rietx gui --new` and `/next` are gone (the swap).

Not in this round, because their pull requests are still open:

- The Plan menu orders its plans by use and greys those the project cannot use (yue-here/rietx#2368).
- The Background tab's Manual type, a background through points you place (WP-2382, yue-here/rietx#2364).

## Every screen

Each screen shows the page on the left and the prototype on the right, light above dark.
**Changed** marks a screen that differs from the second page. "Matches" means no difference
from the prototype was seen at this size; it is not a diff. Six states pass during a run, so
they have a light picture only: 03, 35, 38, 40, 42 and 43.


### Start


**01. Start screen, no project open.** As in round 2. The examples carry full titles and descriptions.

| This page | Prototype |
|---|---|
| <img src="new-01-start.png" width="420"> | <img src="../proto-01-start.png" width="420"> |
| <img src="new-01-start-dark.png" width="420"> | <img src="../round-2/proto-01-start-dark.png" width="420"> |

**02. New project.** As in round 2.

| This page | Prototype |
|---|---|
| <img src="new-02-new-project.png" width="420"> | <img src="../proto-02-new-project.png" width="420"> |
| <img src="new-02-new-project-dark.png" width="420"> | <img src="../round-2/proto-02-new-project-dark.png" width="420"> |

**03. A project opened, never fitted.** As in round 2. The prototype opens the example already fitted.

| This page | Prototype |
|---|---|
| <img src="new-03-opened-unfitted.png" width="420"> | no prototype screen |

### Refinement: the graphs


**04. The whole window after a staged fit.** **Changed.** The model panel opens at the width the atom table needs (yue-here/rietx#2366), and x, y and z head their columns (yue-here/rietx#2362).

| This page | Prototype |
|---|---|
| <img src="new-04-refinement.png" width="420"> | <img src="../proto-04-refinement.png" width="420"> |
| <img src="new-04-refinement-dark.png" width="420"> | <img src="../round-2/proto-04-refinement-dark.png" width="420"> |

**05. Pattern graph, zoomed.** As in round 2.

| This page | Prototype |
|---|---|
| <img src="new-05-pattern-zoomed.png" width="420"> | <img src="../proto-05-pattern-zoomed.png" width="420"> |
| <img src="new-05-pattern-zoomed-dark.png" width="420"> | <img src="../round-2/proto-05-pattern-zoomed-dark.png" width="420"> |

**06. Peaks graph.** As in round 2: six windows in two columns, where the prototype draws three.

| This page | Prototype |
|---|---|
| <img src="new-06-peaks.png" width="420"> | <img src="../proto-06-peaks.png" width="420"> |
| <img src="new-06-peaks-dark.png" width="420"> | <img src="../round-2/proto-06-peaks-dark.png" width="420"> |

**07. Background graph.** **Changed.** The title reads "Background (±3 esd)" (your answer to question 3).

| This page | Prototype |
|---|---|
| <img src="new-07-background.png" width="420"> | <img src="../proto-07-background.png" width="420"> |
| <img src="new-07-background-dark.png" width="420"> | <img src="../round-2/proto-07-background-dark.png" width="420"> |

**08. Structure graph.** As in round 2.

| This page | Prototype |
|---|---|
| <img src="new-08-structure.png" width="420"> | <img src="../proto-08-structure.png" width="420"> |
| <img src="new-08-structure-dark.png" width="420"> | <img src="../round-2/proto-08-structure-dark.png" width="420"> |

### Refinement: the model panel


**09. Interactive tab.** **Changed.** Each slider opens around its value, and its ends are fields beside the track (questions 4 and 5).

| This page | Prototype |
|---|---|
| <img src="new-09-interactive.png" width="420"> | <img src="../proto-09-interactive.png" width="420"> |
| <img src="new-09-interactive-dark.png" width="420"> | <img src="../round-2/proto-09-interactive-dark.png" width="420"> |

**09b. Interactive tab, the phase's sliders.** **Changed.** The phase is headed by its name after a History checkout (yue-here/rietx#2361). The sliders as on screen 09.

| This page | Prototype |
|---|---|
| <img src="new-09b-interactive-lorentzian.png" width="420"> | no prototype screen |
| <img src="new-09b-interactive-lorentzian-dark.png" width="420"> | no prototype screen |

**10. Plan tab.** As in round 2.

| This page | Prototype |
|---|---|
| <img src="new-10-plan.png" width="420"> | <img src="../proto-10-plan.png" width="420"> |
| <img src="new-10-plan-dark.png" width="420"> | <img src="../round-2/proto-10-plan-dark.png" width="420"> |

**11. Text tab.** Matches.

| This page | Prototype |
|---|---|
| <img src="new-11-text.png" width="420"> | <img src="../proto-11-text.png" width="420"> |
| <img src="new-11-text-dark.png" width="420"> | <img src="../round-2/proto-11-text-dark.png" width="420"> |

**23. Value popover (click a value).** As in round 2.

| This page | Prototype |
|---|---|
| <img src="new-23-value-popover.png" width="420"> | no prototype screen |
| <img src="new-23-value-popover-dark.png" width="420"> | no prototype screen |

**48. A formula being typed, with the name list.** **Changed.** The hint says a linear formula may name parameters, and the list is wider (yue-here/rietx#2362).

| This page | Prototype |
|---|---|
| <img src="new-48-formula-names.png" width="420"> | no prototype screen |
| <img src="new-48-formula-names-dark.png" width="420"> | no prototype screen |

**48b. A refused formula, with the fix it offers.** As in round 2.

| This page | Prototype |
|---|---|
| <img src="new-48b-formula-refused.png" width="420"> | no prototype screen |
| <img src="new-48b-formula-refused-dark.png" width="420"> | no prototype screen |

**49. Two values picked: Make equal.** As in round 2.

| This page | Prototype |
|---|---|
| <img src="new-49-make-equal.png" width="420"> | no prototype screen |
| <img src="new-49-make-equal-dark.png" width="420"> | no prototype screen |

**50. User variables: the Add line.** As in round 2.

| This page | Prototype |
|---|---|
| <img src="new-50-add-variable.png" width="420"> | no prototype screen |
| <img src="new-50-add-variable-dark.png" width="420"> | no prototype screen |

**54. The name list on the two-phase NAC + CaF₂ example.** **Changed.** The wider list: no name is cut (yue-here/rietx#2362).

| This page | Prototype |
|---|---|
| <img src="new-54-nac-formula-names.png" width="420"> | no prototype screen |
| <img src="new-54-nac-formula-names-dark.png" width="420"> | no prototype screen |

**24a. An atom row under the pointer, with its ⋯.** **Changed.** The ⋯ sits clear of the splitter and the name (yue-here/rietx#2362).

| This page | Prototype |
|---|---|
| <img src="new-24a-atom-row-hover.png" width="420"> | no prototype screen |
| <img src="new-24a-atom-row-hover-dark.png" width="420"> | no prototype screen |

**24. Atom menu, opened from the ⋯.** As in round 2.

| This page | Prototype |
|---|---|
| <img src="new-24-atom-menu.png" width="420"> | no prototype screen |
| <img src="new-24-atom-menu-dark.png" width="420"> | no prototype screen |

**25. U<sup>ij</sup> of an anisotropic atom.** **Changed.** Each element is named, one box frees the whole tensor, and Biso is no longer cut (yue-here/rietx#2362, yue-here/rietx#2366).

| This page | Prototype |
|---|---|
| <img src="new-25-uij-matrix.png" width="420"> | no prototype screen |
| <img src="new-25-uij-matrix-dark.png" width="420"> | no prototype screen |

**26. Instrument menu.** Prototype counterpart not photographed.

| This page | Prototype |
|---|---|
| <img src="new-26-instrument-menu.png" width="420"> | no prototype screen |
| <img src="new-26-instrument-menu-dark.png" width="420"> | no prototype screen |

**27. Instrument editor (Source and geometry…).** Prototype counterpart not photographed.

| This page | Prototype |
|---|---|
| <img src="new-27-instrument-editor.png" width="420"> | no prototype screen |
| <img src="new-27-instrument-editor-dark.png" width="420"> | no prototype screen |

**28. Phase menu.** Prototype counterpart not photographed.

| This page | Prototype |
|---|---|
| <img src="new-28-phase-menu.png" width="420"> | no prototype screen |
| <img src="new-28-phase-menu-dark.png" width="420"> | no prototype screen |

**29. Change space group.** As in round 2.

| This page | Prototype |
|---|---|
| <img src="new-29-space-group.png" width="420"> | no prototype screen |
| <img src="new-29-space-group-dark.png" width="420"> | no prototype screen |

**29b. Change space group, "P 6" typed.** As in round 2.

| This page | Prototype |
|---|---|
| <img src="new-29b-space-group-search.png" width="420"> | no prototype screen |
| <img src="new-29b-space-group-search-dark.png" width="420"> | no prototype screen |

**30. Plan menu, no saved plan.** **Changed.** The headings take the heading weight (yue-here/rietx#2363). The order and greying of yue-here/rietx#2368 are not in this round.

| This page | Prototype |
|---|---|
| <img src="new-30-plan-menu.png" width="420"> | <img src="../proto-30-plan-menu.png" width="420"> |
| <img src="new-30-plan-menu-dark.png" width="420"> | <img src="../round-2/proto-30-plan-menu-dark.png" width="420"> |

**51. Save as new plan…** As in round 2.

| This page | Prototype |
|---|---|
| <img src="new-51-save-plan.png" width="420"> | no prototype screen |
| <img src="new-51-save-plan-dark.png" width="420"> | no prototype screen |

**52. Plan menu with a saved plan.** **Changed.** As screen 30.

| This page | Prototype |
|---|---|
| <img src="new-52-plan-menu-saved.png" width="420"> | no prototype screen |
| <img src="new-52-plan-menu-saved-dark.png" width="420"> | no prototype screen |

### Refinement: the bottom panel


**12. Console.** Matches.

| This page | Prototype |
|---|---|
| <img src="new-12-console.png" width="420"> | <img src="../proto-12-console.png" width="420"> |
| <img src="new-12-console-dark.png" width="420"> | <img src="../round-2/proto-12-console-dark.png" width="420"> |

**13. History, Graph view.** As in round 2.

| This page | Prototype |
|---|---|
| <img src="new-13-history-graph.png" width="420"> | <img src="../proto-13-history-graph.png" width="420"> |
| <img src="new-13-history-graph-dark.png" width="420"> | <img src="../round-2/proto-13-history-graph-dark.png" width="420"> |

**14. History, Table view.** As in round 2.

| This page | Prototype |
|---|---|
| <img src="new-14-history-table.png" width="420"> | no prototype screen |
| <img src="new-14-history-table-dark.png" width="420"> | no prototype screen |

**15. Report.** As in round 2.

| This page | Prototype |
|---|---|
| <img src="new-15-report.png" width="420"> | no prototype screen |
| <img src="new-15-report-dark.png" width="420"> | no prototype screen |

### Menus, dialogs and help


**16. File menu.** As in round 2, with Show in Finder (yue-here/rietx#2347, now merged).

| This page | Prototype |
|---|---|
| <img src="new-16-file-menu.png" width="420"> | <img src="../proto-16-file-menu.png" width="420"> |
| <img src="new-16-file-menu-dark.png" width="420"> | <img src="../round-2/proto-16-file-menu-dark.png" width="420"> |

**17. File › Export.** As in round 2 (yue-here/rietx#2347, now merged).

| This page | Prototype |
|---|---|
| <img src="new-17-file-export.png" width="420"> | <img src="../proto-17-file-export.png" width="420"> |
| <img src="new-17-file-export-dark.png" width="420"> | <img src="../round-2/proto-17-file-export-dark.png" width="420"> |

**47. Export for another program, FullProf picked.** **Changed.** A short list under "Not exported:", grouped under Instrument and each phase (your answer to question 9).

| This page | Prototype |
|---|---|
| <img src="new-47-export-fullprof.png" width="420"> | no prototype screen |
| <img src="new-47-export-fullprof-dark.png" width="420"> | no prototype screen |

**47b. Export for another program, TOPAS picked.** **Changed.** As screen 47.

| This page | Prototype |
|---|---|
| <img src="new-47b-export-topas.png" width="420"> | no prototype screen |
| <img src="new-47b-export-topas-dark.png" width="420"> | no prototype screen |

**47c. Export for another program, GSAS-II picked.** **Changed.** As screen 47.

| This page | Prototype |
|---|---|
| <img src="new-47c-export-gsas2.png" width="420"> | no prototype screen |
| <img src="new-47c-export-gsas2-dark.png" width="420"> | no prototype screen |

**18. Workflow menu.** Matches.

| This page | Prototype |
|---|---|
| <img src="new-18-workflow-menu.png" width="420"> | <img src="../proto-18-workflow-menu.png" width="420"> |
| <img src="new-18-workflow-menu-dark.png" width="420"> | <img src="../round-2/proto-18-workflow-menu-dark.png" width="420"> |

**19. Settings.** As in round 2.

| This page | Prototype |
|---|---|
| <img src="new-19-settings.png" width="420"> | <img src="../proto-19-settings.png" width="420"> |
| <img src="new-19-settings-dark.png" width="420"> | <img src="../round-2/proto-19-settings-dark.png" width="420"> |

**53. Settings › Density: Default.** As in round 2.

| This page | Prototype |
|---|---|
| <img src="new-53-density-default.png" width="420"> | <img src="../round-2/proto-53-density-default.png" width="420"> |
| <img src="new-53-density-default-dark.png" width="420"> | <img src="../round-2/proto-53-density-default-dark.png" width="420"> |

**20. Keyboard shortcuts (?).** As in round 2.

| This page | Prototype |
|---|---|
| <img src="new-20-keys.png" width="420"> | no prototype screen |
| <img src="new-20-keys-dark.png" width="420"> | no prototype screen |

**21. Command palette (⌘K).** As in round 2.

| This page | Prototype |
|---|---|
| <img src="new-21-palette.png" width="420"> | no prototype screen |
| <img src="new-21-palette-dark.png" width="420"> | no prototype screen |

**22. A ? box.** As in round 2.

| This page | Prototype |
|---|---|
| <img src="new-22-help-box.png" width="420"> | <img src="../proto-22-help-box.png" width="420"> |
| <img src="new-22-help-box-dark.png" width="420"> | <img src="../round-2/proto-22-help-box-dark.png" width="420"> |

### Peaks and indexing


**31. Pick peaks, before picking.** Matches.

| This page | Prototype |
|---|---|
| <img src="new-31-pick-peaks-empty.png" width="420"> | <img src="../proto-31-pick-peaks-empty.png" width="420"> |
| <img src="new-31-pick-peaks-empty-dark.png" width="420"> | <img src="../round-2/proto-31-pick-peaks-empty-dark.png" width="420"> |

**32. Pick peaks, picked.** As in round 2.

| This page | Prototype |
|---|---|
| <img src="new-32-pick-peaks.png" width="420"> | <img src="../proto-32-pick-peaks.png" width="420"> |
| <img src="new-32-pick-peaks-dark.png" width="420"> | <img src="../round-2/proto-32-pick-peaks-dark.png" width="420"> |

**33. Fit peaks.** As in round 2.

| This page | Prototype |
|---|---|
| <img src="new-33-fit-peaks.png" width="420"> | <img src="../proto-33-fit-peaks.png" width="420"> |
| <img src="new-33-fit-peaks-dark.png" width="420"> | <img src="../round-2/proto-33-fit-peaks-dark.png" width="420"> |

**35. Index, while searching.** Matches.

| This page | Prototype |
|---|---|
| <img src="new-35-index-running.png" width="420"> | <img src="../proto-35-index-running.png" width="420"> |
| no dark picture (a state that passes during a run) | <img src="../round-2/proto-35-index-running-dark.png" width="420"> |

**36. Index, candidates; #1 chosen, #2 hovered.** As in round 2.

| This page | Prototype |
|---|---|
| <img src="new-36-index.png" width="420"> | <img src="../proto-36-index.png" width="420"> |
| <img src="new-36-index-dark.png" width="420"> | <img src="../round-2/proto-36-index-dark.png" width="420"> |

**37. Judge.** As in round 2: Pawley where the prototype says Le Bail.

| This page | Prototype |
|---|---|
| <img src="new-37-judge.png" width="420"> | <img src="../proto-37-judge.png" width="420"> |
| <img src="new-37-judge-dark.png" width="420"> | <img src="../round-2/proto-37-judge-dark.png" width="420"> |

**38. Judge, extinctions screened.** As screen 37.

| This page | Prototype |
|---|---|
| <img src="new-38-judge-screened.png" width="420"> | <img src="../proto-38-judge-screened.png" width="420"> |
| no dark picture (a state that passes during a run) | <img src="../round-2/proto-38-judge-screened-dark.png" width="420"> |

### Series (13 simulated patterns of a heating ramp)


**40. Patterns, empty.** As in round 2.

| This page | Prototype |
|---|---|
| <img src="new-40-series-empty.png" width="420"> | no prototype screen |

**41. Patterns, loaded.** As in round 2.

| This page | Prototype |
|---|---|
| <img src="new-41-series-patterns.png" width="420"> | <img src="../proto-41-series-patterns.png" width="420"> |
| <img src="new-41-series-patterns-dark.png" width="420"> | <img src="../round-2/proto-41-series-patterns-dark.png" width="420"> |

**42. First fit.** Matches.

| This page | Prototype |
|---|---|
| <img src="new-42-series-first-fit.png" width="420"> | <img src="../proto-42-series-first-fit.png" width="420"> |
| no dark picture (a state that passes during a run) | <img src="../round-2/proto-42-series-first-fit-dark.png" width="420"> |

**43. Run, in flight.** Matches.

| This page | Prototype |
|---|---|
| <img src="new-43-series-running.png" width="420"> | <img src="../proto-43-series-running.png" width="420"> |
| no dark picture (a state that passes during a run) | <img src="../round-2/proto-43-series-running-dark.png" width="420"> |

**44. Results.** Matches.

| This page | Prototype |
|---|---|
| <img src="new-44-series-results.png" width="420"> | <img src="../proto-44-series-results.png" width="420"> |
| <img src="new-44-series-results-dark.png" width="420"> | <img src="../round-2/proto-44-series-results-dark.png" width="420"> |

**45. Trends.** Matches.

| This page | Prototype |
|---|---|
| <img src="new-45-series-trends.png" width="420"> | <img src="../proto-45-series-trends.png" width="420"> |
| <img src="new-45-series-trends-dark.png" width="420"> | <img src="../round-2/proto-45-series-trends-dark.png" width="420"> |

**46. Map.** Matches.

| This page | Prototype |
|---|---|
| <img src="new-46-series-map.png" width="420"> | <img src="../proto-46-series-map.png" width="420"> |
| <img src="new-46-series-map-dark.png" width="420"> | <img src="../round-2/proto-46-series-map-dark.png" width="420"> |

*Claude wrote this page and took its pictures.*
