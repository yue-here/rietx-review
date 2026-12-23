# How wide the graphs open beside a running series

## What to decide

**When you open the Series view, how should the window be divided between the graphs on the left and the
table of patterns on the right?**

You can always drag the divider, and a width you dragged still wins. This is about the width it opens at.
Today the table's side takes at least 785 px, a width chosen for the table of atoms in an ordinary refinement.

The pictures are the real program. The data are ten simulated fluorapatite patterns, heated from 25 to 700 °C.
Within a row only the divider differs. Click a picture for full size.

### A small window, 1228 × 900, watching a series that is still running

| | Today | (a) A fixed narrow table | (b) Graphs first |
|---|---|---|---|
| Pattern | <img src="run-1228-pattern-today.png" width="290"> | <img src="run-1228-pattern-a.png" width="290"> | <img src="run-1228-pattern-b.png" width="290"> |
| Trends | <img src="run-1228-trends-today.png" width="290"> | <img src="run-1228-trends-a.png" width="290"> | <img src="run-1228-trends-b.png" width="290"> |
| Map | <img src="run-1228-map-today.png" width="290"> | <img src="run-1228-map-a.png" width="290"> | <img src="run-1228-map-b.png" width="290"> |
| Graphs / table | 443 / 785 px | 708 / 520 px | 668 / 560 px |
| What is lost | The Pattern title is cut. Trends has one temperature label. Map loses its title, its "Show all" button and the plot of intensity against temperature at the chosen angle. | Only a heading whose column stays empty until the run ends. | The same heading. |

At this size (a) and (b) differ by 40 px, so they look nearly alike. The next set separates them.

### The same series when it has finished

This series was run both ways, up and down in temperature, to check that the order did not matter. The last
two columns say how far the two runs disagree, and in which parameter. A series run one way, the default,
has neither column, and its whole table fits in 425 px.

| | Today | (a) A fixed narrow table | (b) Graphs first |
|---|---|---|---|
| 1228 × 900 | <img src="done-1228-trends-today.png" width="290"> | <img src="done-1228-trends-a.png" width="290"> | <img src="done-1228-trends-b.png" width="290"> |
| 1512 × 900 | <img src="done-1512-trends-today.png" width="290"> | <img src="done-1512-trends-a.png" width="290"> | <img src="done-1512-trends-b.png" width="290"> |
| What is lost at 1228 | Most of "walks differ by up to <0.1 esd" in two graph titles | The disagreement columns, until you scroll the table sideways | The disagreeing parameter's name, until you scroll |
| What is lost at 1512 | Nothing | The same columns, beside graphs 992 px wide | Nothing |

At 1512 px, (b) looks like today's window. Its graphs are 767 px wide and today's are 669.

### The widths, measured

Each number is the smallest width at which no title, label or button is cut. The graphs' numbers are good to 4 px.
Settings offers three text sizes.

| | Large text | Default | Small text |
|---|---|---|---|
| Pattern graph | 516 px | 492 px | 472 px |
| Trends graph | 620 px | 596 px | 568 px |
| Map graph | 696 px | 668 px | 640 px |
| Table, the columns that fill during a run | 546 px | 516 px | 487 px |
| Table, every column of a finished two-way series | 790 px | 745 px | 701 px |

- Longer file names and phase names need more than this. These file names have 8 characters.
- Watched and unwatched windows need the same widths.
- With today's rule the graphs are whole from a window 1450 to 1510 px wide, depending on the table of atoms. With (b) they are whole from about 1190 px.

### The options

- **Today.** The table keeps its 785 px, and a project with a wide table of atoms takes still more.
- **(a) A fixed narrow table.** The table opens at 520 px in every window. The graphs take the rest.
- **(b) Graphs first.** The graphs get the 668 px that Map needs. The table takes the rest, between 520 px and its full 745 px.
  In a window wider than that, the graphs take the extra.
- Dropped: a half-and-half split. At 1228 px it gives the graphs 614 px, and Map is cut.

### Recommendation: (b)

(a) and (b) both cure the small window. On a larger laptop (a) hides columns while the graphs have room to spare, and (b) hides nothing.

**What would flip it.** If you want the graphs as large as they can be while you watch a run, choose (a).

### What no split cures

The Trends graph cuts the name of its temperature axis at any width, at the default and large text sizes. If you drag the
graphs to their narrowest, 382 px, titles and buttons are cut again. I will fix the drawing separately, whichever you choose.

<details>
<summary>Dark theme</summary>

| Today | (a) A fixed narrow table | (b) Graphs first |
|---|---|---|
| <img src="run-1228-map-today-dark.png" width="290"> | <img src="run-1228-map-a-dark.png" width="290"> | <img src="run-1228-map-b-dark.png" width="290"> |

</details>

<sub>Claude wrote this page. rietx main at 95fc17323, with a throwaway local change that moves the divider.
The question is the third task of the work file
<a href="https://github.com/yue-here/rietx/blob/main/docs/wp/2411-a-series-graphs-get-the-width-they-need.md">WP-2411</a>, filed by Claude on 2026-12-21 at the maintainer's request.
The patterns are simulated from the fluorapatite example that ships with rietx, with counting noise.</sub>
