# WP-2410 — icons in the narrow window, tooltips, and the status bar

The fluorapatite example after one fit, with an agent's proposals waiting. "Before" is `main` at
`e691aedab`. "After" is the branch `wp2410-icons-and-tooltips`. Light theme at 2x.

## What to decide

1. **Do the narrow window's icons work for you?** Both rows of tabs become one column of icons.
   The current graph and the current panel each have a bar at the left.
   The second icon group starts with a table for Parameters, then sliders for Interactive.
   You said sliders often mean settings. Lean: keep them, because Interactive is the tab that holds
   sliders. The other choice is a different picture for Interactive, such as a curve with a handle.

   | Before, 800 px | After, 800 px |
   |---|---|
   | <img src="narrow-before-light.png" width="420"> | <img src="narrow-after-light.png" width="420"> |

   | Before, 420 px | After, 420 px |
   |---|---|
   | <img src="w420-before-light.png" width="300"> | <img src="w420-after-light.png" width="300"> |

2. **Does the status bar read well?** `>_` opens the console. The triangle counts warnings, and
   errors get their own symbol when there are any. Before, a waiting proposal pushed the count off
   the bar. Lean: as built.

   | Before | After |
   |---|---|
   | <img src="bar-before-light.png" width="420"> | <img src="bar-after-light.png" width="420"> |

3. **Is half a second the right wait for a tooltip?** Try it in the build. VS Code waits 1.5 s on a
   Mac and 0.5 s elsewhere. Lean: 0.5 s, because you asked for a short hover.

   | A tab's icon | Refine, with its keys |
   |---|---|
   | <img src="tip-rail-after-light.png" width="300"> | <img src="tip-refine-after-light.png" width="420"> |

<details>
<summary>Dark theme and the wide window, which keeps its words</summary>

| Before | After |
|---|---|
| <img src="narrow-before-dark.png" width="420"> | <img src="narrow-after-dark.png" width="420"> |

<img src="tip-refine-after-dark.png" width="420">

<img src="wide-after-light.png" width="840">

</details>

*Written by Claude.*
