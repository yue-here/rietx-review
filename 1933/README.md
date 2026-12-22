# What the window says when it changes a CIF as it reads it

The example is a made-up rutile file that states a = 4.594 Å and c = 2.959 Å and leaves out b. The space group is P4₂/mnm, so b must equal a, and rietx fills it in. Every picture is of a working build with synthetic data.

## What to decide

1. **Where should rietx say that it changed something in a CIF while reading it?** Today the window says nothing. Lean: **C**, a line where you choose the file and a lasting record in Report.

   **Source.** A Claude session raised it on 22 December 2026, while finishing the change that fills in a missing cell length. You ruled on that filling. Its display in the window was left to you. No ruling covers it. On 12 December you ruled where the same kind of note goes for a pattern file: in Report, with a count in the status bar.

   **Why it matters.** Moderate. The filled value is the only one the space group allows, so the note does not change a fit. It tells you that the file was incomplete. If the file's space group is wrong, b = a may be wrong too, and this note is the first place you could catch it. The same silence covers about a dozen other changes. Examples are a β of 90.03° set to 90°, two atoms merged into one, and displacement parameters altered to fit the site.

   **Aim.** You can trust a refinement you did not set up by hand, because every change to your input is on record.

   ### Today: nothing is said

   | Choosing the file in New project | Report, after Create project |
   |---|---|
   | <img src="today-choose.png" width="420"> | <img src="today-after.png" width="420"> |

   b reads 4.5940 as if the file had stated it. Adding or replacing a phase from a CIF in an open project is just as silent. The step's details in History even say `No diagnostics`. Keeping this costs nothing.

   ### A. Say it once, where you choose the file

   | Choosing the file in New project | Report, after Create project |
   |---|---|
   | <img src="a-choose.png" width="420"> | <img src="a-after.png" width="420"> |

   | Adding the CIF to an open project |
   |---|
   | <img src="a-add.png" width="560"> |

   An ochre line under the phase says `b: missing cell parameter taken from the space group`. Click it for an explanation. The fold below it holds the full sentence. In an open project the line sits at the top of Parameters until you close it.

   The cost is that nothing is kept on show. After Create, or once you close the line, the window no longer mentions it. It also adds a new kind of notice to Parameters.

   ### B. Keep it in Report, with a count in the status bar

   | Choosing the file in New project | Report, after Create project |
   |---|---|
   | <img src="b-choose.png" width="420"> | <img src="b-after.png" width="420"> |

   This is what a pattern file's notes already do. The warning count at the bottom right opens Report. The row says that the file states no b and that the space group gives b = a = 4.594 Å. It is still there when you reopen the project.

   The cost is timing. The dialog where you could still pick another file says nothing.

   ### C. Both (my pick)

   | Choosing the file in New project | Report, after Create project |
   |---|---|
   | <img src="c-choose.png" width="420"> | <img src="c-after.png" width="420"> |

   | Adding the CIF to an open project |
   |---|
   | <img src="c-add.png" width="560"> |

   New project shows A's line, and Report keeps B's row. An open project has no dialog when you add or replace a phase, so there you get the count and the row, without A's notice in Parameters.

   The cost is one more line in New project, for a file that needed a change. A file that needed none looks as it does today.

   ### What other programs do

   - **GSAS-II 5.8.4** opens a window titled `Read Warning` with the reader's messages as soon as a file is read. I read this in its source. It does not read this rutile file at all, because a cell value is missing.
   - **TOPAS and FullProf:** not checked. From memory, I know of no such message in either.

   A pop-up window is left out of the options. It would stop you at each file that needed a change, and rietx shows its other reading notes without one.

   ### Recommendation

   **C, a lean.** The choice turns on when you need to know. Before Create you can still pick a better file, and B is silent then. Months later you may ask where b came from, and A has no answer. C covers both, and each half copies something the window already has.

   I would switch to B if you find the line in New project too much for a change this small.

   **To finish.** All three work now on a branch that has not been pushed. Each still needs tests and a sentence in the manual. B is the smallest, C adds the New project line, and A needs its Parameters notice as well. Any of them can be undone later, and none changes the project file's format.

   **Two other places have the same gap.** An instrument file's reading notes are dropped everywhere in the window. A series shows a pattern's notes only after the run, not when you add the files. I would give both the treatment you pick here.

<details>
<summary>The fold, the explanation, a pattern file, dark theme and whole windows</summary>

| C with the fold open | C with the line clicked |
|---|---|
| <img src="c-fold.png" width="420"> | <img src="c-help.png" width="420"> |

A pattern file's warning is hidden in the closed fold today. A and C lift it out too. The phase here is an anatase file with β = 90.03°.

| A pattern file with a warning, today | The same file in A and C |
|---|---|
| <img src="today-pattern.png" width="420"> | <img src="c-pattern.png" width="420"> |

| New project in the dark theme, A and C |
|---|
| <img src="ac-choose-dark.png" width="420"> |

Whole windows after a phase is added from the CIF:

| Today, with History open | A |
|---|---|
| <img src="today-window.png" width="420"> | <img src="a-window.png" width="420"> |

| C, with Report open | |
|---|---|
| <img src="c-window.png" width="420"> | |

| A, dark, 1280 × 800 | C, dark, 1280 × 800 |
|---|---|
| <img src="a-window-dark.png" width="420"> | <img src="c-window-dark.png" width="420"> |

</details>
