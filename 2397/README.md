# One writer per project

Not merged: [rietx#2411](https://github.com/yue-here/rietx/pull/2411).

Two rietx windows on one project, each its own program, on the shipped fluorapatite example
(public data). Window 1280 × 800 at 2x. Built from the branch `wp2397-one-writer-per-project`, draft PR #2411.

**What was wrong.** Two programs could write one `.rex` folder. Each numbered its own next step, so
two steps got the same number and a reload kept one of them. Nothing was said. Two scripts that each
ran a fit kept 8 of 15 steps, so one whole fit went. A window and a script kept 8 of 10. Two browser
tabs of one window lose nothing, because both show one running program.

**What it does now.** One program writes a project at a time. A window has its project for as long as
it is open. A script has it while a fit runs. Everybody can read. A second writer is told who has the
project and since when, before it does any work. In every pairing no step is lost.

## What to decide

1. **What should a script meet when a window, or another script, has the project?** Every script
   sees this behaviour, so it is the main question.

   - **A. Opening works, and the first write raises an error (built).** `Project.open` always
     succeeds. `project.fit()`, an edit or a checkout raises `ProjectInUseError` before it starts.
     The message says who has the project and how to work in a copy. *An existing script:* one that
     only reads runs as before. One that fits while a window has the project open stops, where today
     it would lose steps.
   - **B. Opening raises.** The refusal comes one line sooner. *An existing script:* every script that
     only reads a project also stops while a window is open on it, unless it gains a new argument.
   - **C. Opening warns, and the first write raises.** *An existing script:* a reader works and
     prints a warning each time, about a write it may never make.
   - **D. Warn, and write anyway.** *An existing script:* nothing stops, and steps are still lost,
     now with a message.

   Lean: A. Word, VS Code, LibreOffice, Emacs and Vim all let you read a file somebody else is
   editing. SQLite, git and HDF5 return an error on the write. In the trial a coding agent met the
   refusal at its first fit, 8 ms in, and went on in a copy without help. It would have liked to
   hear at the open, which is the case for C.
   The crux is whether reading beside an open window is common. It is what an agent does first.
   If scripts that only read turn out to be rare, B is simpler to explain.

2. **The name `ProjectInUseError`.** A script catches it by this name, so it is new public API.
   Others: `ProjectBusyError`, `AnotherWriterError`. The field has no term. SQLite says "busy" or
   "locked", and Office and Windows say "in use". None of the three reads as a refinement term,
   where "locked" would (a locked parameter). Lean: `ProjectInUseError`, because the window says
   "in use" too.

3. **The choices and their order in the window.** The filled button goes to the window that has the
   project. Beside it are a working copy and Take over. Take over stops the other window from saving,
   and that window says so. It is left out while a fit runs there, and for a script.

   | Before: the second window opened with no word | After |
   |---|---|
   | <img src="before-1-second-window.png" width="420"> | <img src="after-1-second-window-crop.png" width="420"> |

   Lean: as drawn. The other way is to fill `Open a working copy`. It never moves you to another
   window, but it leaves copies in the temporary folder.

4. **The words.** "In use" stands in the recent list in place of the date. "Not saving" stands in the
   status bar of a window that lost its project. A click on it brings the choices back.

   | | Before | After |
   |---|---|---|
   | Recent list | <img src="before-2-start-screen-crop.png" width="380"> | <img src="after-2-start-screen-crop.png" width="380"> |
   | The window that lost it | nothing was said | <img src="after-3-first-window-taken-over-crop.png" width="380"> |
   | Its status bar after Esc | <img src="before-4-not-saving-crop.png" width="380"> | <img src="after-4-not-saving-crop.png" width="380"> |
   | A script has it | nothing was said | <img src="after-5-script-crop.png" width="380"> |

   Lean: as drawn. "Read-only" is the usual word in editors. Here the parameter boxes still take
   typing, and the refusal comes at Apply or Refine, so it would promise more than the page does.

<details>
<summary>Whole windows with the region boxed, and the dark theme</summary>

| Light | Dark |
|---|---|
| <img src="after-1-second-window.png" width="420"> | <img src="after-1-second-window-dark.png" width="420"> |
| <img src="after-2-start-screen.png" width="420"> | <img src="after-2-start-screen-dark.png" width="420"> |
| <img src="after-3-first-window-taken-over.png" width="420"> | <img src="after-3-first-window-taken-over-dark.png" width="420"> |
| <img src="after-4-not-saving.png" width="420"> | <img src="after-4-not-saving-dark.png" width="420"> |
| <img src="after-5-script.png" width="420"> | <img src="after-5-script-dark.png" width="420"> |
| before: <img src="before-2-start-screen.png" width="420"> | before: <img src="before-4-not-saving.png" width="420"> |

</details>
