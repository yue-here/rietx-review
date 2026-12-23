# How rietx draws a figure when you give it no settings

## What to decide

Four questions, each about what a call with no settings gives every user. My pick is marked. **To take every pick, answer “all picks”.** Otherwise answer like “1c, 2b, 3a, 4b”.

The figures are rietx's own, on public data: NAC from beamline 11-BM and the GSAS-II tutorial's fluorapatite. Nothing in rietx has changed yet. “Real size” means about real size on a laptop at 100 % zoom. A phone shows it smaller.

### 1. How sharp is a saved figure?

This is the file `plot(path="fit.png")` writes. Today two functions write 300 dots per inch, six write 150 and one writes 140. They should share one number. 140 looks like 150, so it is not drawn.

Notebook pictures do not change. They have a fixed sharpness, whatever `dpi` says.

**Real size.** Whether you see a difference here depends on your screen.

| (a) 150 | (b) 300, my pick | (c) 600 |
|---|---|---|
| <img src="q1-nac-real-150.png" width="288"> | <img src="q1-nac-real-300.png" width="288"> | <img src="q1-nac-real-600.png" width="288"> |

**About four times larger**, as when you zoom into a PDF.

| (a) 150 | (b) 300, my pick | (c) 600 |
|---|---|---|
| <img src="q1-nac-zoom-150.png" width="340"> | <img src="q1-nac-zoom-300.png" width="340"> | <img src="q1-nac-zoom-600.png" width="340"> |

| One saved fit | (a) 150 | (b) 300 | (c) 600 |
|---|---|---|---|
| Pixels across | 1051 | 2100 | 4201 |
| File | 82 kB | 185 kB | 409 kB |
| Time to draw and save | 0.3 s | 0.4 s | 1.1 s |
| Dots per inch across two columns | 150 | 300 | 600 |
| Dots per inch across one column | 302 | 603 | 1207 |

> **My pick: (b) 300.** It is sharp on a phone and a laptop, and it meets the 300 that ACS asks for colour. It doubles the file and adds about 0.1 s. For a journal the better answer is a drawing with no pixels: `path="fit.pdf"` or `"fit.eps"`, which work today.
>
> I would pick 600 if you usually send journals the PNG itself. IUCr asks 400 for colour.

<details>
<summary>The 3-D figure, and the picture drawn for an AI</summary>

The strain figure, real size.

| (a) 150 | (b) 300 | (c) 600 |
|---|---|---|
| <img src="q1-surf-real-150.png" width="326"> | <img src="q1-surf-real-300.png" width="326"> | <img src="q1-surf-real-600.png" width="326"> |

About four times larger.

| (a) 150 | (b) 300 | (c) 600 |
|---|---|---|
| <img src="q1-surf-zoom-150.png" width="340"> | <img src="q1-surf-zoom-300.png" width="340"> | <img src="q1-surf-zoom-600.png" width="340"> |

| The strain figure | (a) 150 | (b) 300 | (c) 600 |
|---|---|---|---|
| Pixels across | 970 | 1938 | 3879 |
| File | 293 kB | 670 kB | 1465 kB |
| Time to draw and save | 2.1 s | 2.5 s | 3.3 s |

rietx also draws a sheet of panels for an AI to read, today at 140. At 300 it is 3840 pixels wide. Claude shrinks that to 2361, or to 1350 on its smaller models. The larger models then read it for 4760 tokens where today's takes 2752. The smaller ones pay the same as today. I would let it follow the shared number.

</details>

### 2. How wide is a figure, and how big is its type?

Today the fit is 7.6 in wide with 11 pt type. The indexing figures are 11 in wide with 7.5 to 10 pt type. The width matters because a wide figure is shrunk to fit a page, and its type shrinks with it.

The test figure is the crowded one: five candidate cells for fluorapatite, with every line each cell predicts.

**In a notebook**, a piece at real size.

| (a) Today: 11 in, 7.5 to 10 pt | (b) 7.6 in, 11 pt, my pick | (c) 7.0 in, 9 pt |
|---|---|---|
| <img src="q2-notebook-a.png" width="340"> | <img src="q2-notebook-b.png" width="340"> | <img src="q2-notebook-c.png" width="340"> |

**Across two journal columns** (7.0 in), a piece at real size.

| (a) Today | (b) 7.6 in, 11 pt, my pick | (c) 7.0 in, 9 pt |
|---|---|---|
| <img src="q2-twocol-a.png" width="340"> | <img src="q2-twocol-b.png" width="340"> | <img src="q2-twocol-c.png" width="340"> |

**In one journal column** (3.5 in), whole, at real size.

| (a) Today | (b) 7.6 in, 11 pt, my pick | (c) 7.0 in, 9 pt |
|---|---|---|
| <img src="q2-onecol-a.png" width="334"> | <img src="q2-onecol-b.png" width="334"> | <img src="q2-onecol-c.png" width="334"> |

**On a slide**, whole.

| (a) Today | (b) 7.6 in, 11 pt, my pick | (c) 7.0 in, 9 pt |
|---|---|---|
| <img src="q2-slide-a.png" width="340"> | <img src="q2-slide-b.png" width="340"> | <img src="q2-slide-c.png" width="340"> |

| Smallest type, as read | (a) Today | (b) 7.6 in, 11 pt | (c) 7.0 in, 9 pt |
|---|---|---|---|
| Notebook | 7.5 pt | 11 pt | 9 pt |
| Two columns | 4.9 pt | 10.1 pt | 9.0 pt |
| One column | 2.4 pt | 5.0 pt | 4.5 pt |
| Slide | 8.6 pt | 10.9 pt | 11.2 pt |

In (a) the longest sentences run past the frame. In (b) and (c) I wrapped them by hand, as the build would. That makes (b) 6.3 in tall, against 5.2 today.

> **My pick: (b) 7.6 in and 11 pt everywhere.** It is what the fit already uses, so the figures you see most do not change. Its type is close to a notebook's own text, and still reads at 10 pt across two columns.
>
> I would pick (c) if most of these figures go straight into papers. Nature allows 5 to 7 pt, so even (c) needs its type set for Nature.

**No default suits a single column.** Whichever you pick, a one-column figure needs its own call. Every function will take these two settings, as you already ruled.

The fit in one column, real size.

| (a) and (b): the default, shrunk. 5.5 pt | (c): the default, shrunk. 4.9 pt | `figsize=(3.0, 2.75), font_size=8`. 8 pt |
|---|---|---|
| <img src="q2-fit-onecol-ab.png" width="334"> | <img src="q2-fit-onecol-c.png" width="334"> | <img src="q2-fit-onecol-call.png" width="334"> |

<details>
<summary>The fit on a slide, and the 3-D figure</summary>

The fit on a slide.

| (a) and (b): 15.6 pt | (c): 13.9 pt |
|---|---|
| <img src="q2-fit-slide-ab.png" width="340"> | <img src="q2-fit-slide-c.png" width="340"> |

The strain figure in one column. It keeps its own 6.4 in page, being nearly square.

| (a) and (b): 11 pt, shrunk to 5.9 | (c): 9 pt, shrunk to 4.9 |
|---|---|
| <img src="q2-surf-onecol-ab.png" width="334"> | <img src="q2-surf-onecol-c.png" width="334"> |

The sheet drawn for an AI also keeps its own page, 12.8 in, since nobody prints it.

</details>

### 3. Should the structure picture take `style="dark"`, like the other figures?

Every other figure for people takes `style="dark"`. The structure picture takes a colour, `background=`, so a dark one means knowing the exact colour. “black” is close but does not match.

A dark fit with the structure under it, as on a dark slide.

| Today: `background="black"` | (a) `style="dark"`, my pick |
|---|---|
| <img src="q3-today.png" width="340"> | <img src="q3-style.png" width="340"> |

**(a)** Add `style=`. `"dark"` picks the matching dark colour. `background=` stays, for any other colour or a transparent picture, and wins when both are given.

**(b)** Leave it. A dark structure picture needs `background="#1d1813"`.

> **My pick: (a).** The word a person learned on the fit then works here. The default picture stays white.
>
> I would pick (b) if two settings for one colour seem worse than one.

### 4. Should the structure picture take a title?

The other figures take `title="…"`, and none is drawn unless you give one. The structure picture takes none.

| (a) `title="NAC, Na2Ca3Al2F14"`, my pick | (b) No title, as today |
|---|---|
| <img src="q4-title.png" width="340"> | <img src="q4-none.png" width="340"> |

**(a)** A line above the picture, only when you ask. The picture's own lettering has no °, Å or subscript numbers yet, so the build would add them.

**(b)** `title=` stops with a message. You add the words in your slide or caption.

> **My pick: (a), but it is close.** It helps when you draw several structures in a notebook, and the same word then works on every figure. In a paper the caption does the job.
>
> I would pick (b) if you would never title one yourself. That also saves drawing the new characters.

### Background

<details>
<summary>What the journals ask, read 23 December 2026</summary>

|  | One column | Two columns | Smallest type | Dots per inch |
|---|---|---|---|---|
| [IUCr](https://journals.iucr.org/j/services/help/artwork/guide.html) * | 8.85 cm | not found | about 8 pt, as a typical size | 400 colour, 600 black and white |
| [ACS](https://researcher-resources.acs.org/publish/author_guidelines?coden=jacsat) | 3.33 in | up to 7 in | 4.5 pt | 300 colour, 600 grey, 1200 black and white |
| Elsevier ([sizes](https://www.elsevier.com/about/policies-and-standards/author/artwork-and-media-instructions/artwork-sizing), [dots](https://www.elsevier.com/about/policies-and-standards/author/artwork-and-media-instructions/artwork-types)) | 90 mm | 190 mm | 7 pt | 300 photographs, 500 mixed, 1000 line drawings |
| Nature ([type](https://research-figure-guide.nature.com/figures/preparing-figures-our-specifications/), [sizes](https://research-figure-guide.nature.com/figures/building-and-exporting-figure-panels/)) | 89 mm | 183 mm | 5 pt, and at most 7 | 300 photographs; prefers PDF or EPS |
| [matplotlib](https://matplotlib.org/stable/users/explain/customizing.html)'s own default |  | 6.4 in wide | 10 pt | 100 |

* IUCr's page refuses automatic readers. Its row comes from a search engine's extract of that page, so check it before relying on it.

The page uses 3.48 in (8.85 cm) for one column and 7.0 in for two. The slide is PowerPoint's 13.33 × 7.5 in. Times are the middle of five runs on this shared PC, and a single run can take twice as long.

</details>
