# The SVG structure figure beside the PNG

## What to decide

**Does the new SVG look right to you?**

`render_structure` can write a structure as a PNG or as an SVG, which stays sharp at any size. Until now the two
could be told apart: the SVG's atoms had a dark rim on their lit side, and cell edges showed through atoms.

The picture shows calcite three times.

- **Left:** the PNG, as rietx draws it today.
- **Middle:** the new SVG, converted to PDF and drawn by poppler.
- **Right:** the same PDF, drawn by Ghostscript.

![Calcite as the PNG, and as the new SVG in two PDF viewers](calcite-png-and-svg.png)

**Look at** the shading on the atoms, the cell edges where they pass behind atoms, and the fading towards the
bottom. The axis letters differ on purpose: the SVG uses a font, and the PNG draws strokes.

The change is [#2538](https://github.com/yue-here/rietx/pull/2538). Written by Claude for Yue.
