# WP-2410 — icons, tooltips and the status bar

## Second round: two things to decide

**1. Which picture should Interactive have?** You asked to see the curve with a handle. There are two ways
to draw it. The sliders are what the build has now.

| Order | In the wide window |
|---|---|
| sliders, S-curve with a handle, peak with a handle | <img src="interactive-strip-light.png" width="560"> |
| the same, dark | <img src="interactive-strip-dark.png" width="560"> |

In the narrow window, in the same order from left to right:

| Light | Dark |
|---|---|
| <img src="interactive-rail-light.png" width="192"> | <img src="interactive-rail-dark.png" width="192"> |

The peak with a handle looks like the Peaks icon above it, now that Peaks has lost its inner line.
The S-curve does not look like any other icon, but it is not what the tab holds. Lean: keep the sliders,
which now have the word beside them in a wide window. The S-curve is the second choice.

**2. Where a panel is too narrow for icons and words, should the icons go?** In a side by side window
narrower than about 1220 px, the graphs panel opens too narrow for both. Its icons go and its words
stay, while the model's tabs keep both. Lean: as built. The other choice is to open the graphs about
50 px wider there, which takes that width from the atom table.

<img src="round2-narrow-strip.png" width="840">

## What the second round changed

The Peaks icon has no inner line. A wide window has the icons beside the words.

<img src="round2-wide-light.png" width="840">

A second click on the current icon hides its panel. Here is the window before and after a click on
Pattern.

<img src="round2-second-click.png" width="840">

Every tab has a key, and `?` lists them.

<img src="round2-keys.png" width="640">

---

# First round (you answered "Icons look good")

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
