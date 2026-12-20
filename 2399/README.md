# WP-2399 — the space-group dialog's filters

`Change space group…` on the fluorapatite example, in a 1280 × 820 window, built from rietx pull
request [2405](https://github.com/yue-here/rietx/pull/2405). Asked for by the maintainer on
2026-12-20: filters by crystal system and centring, and a text search that reads the crystal system.

## What to decide

1. **Does the filter row look right now?** On the first round the maintainer said the arrows sat
   too close to the edge, and that the two boxes looked haphazard with white space on their right
   (2026-12-20). Each arrow is now the one the GUI's menu buttons use, set as far from the right
   edge as the words are from the left. The two boxes are equal, and together as wide as the search
   field and its Preview button.
   Lean: yes, because both edges now line up with the row above and the list below.

   | As the dialog opens | `cubic` and `F` set, a row clicked |
   |---|---|
   | <img src="open-light.png" width="420"> | <img src="picked-light.png" width="420"> |

   | `cubic F` typed instead | Enter on `cubic` alone asks for a pick |
   |---|---|
   | <img src="typed-light.png" width="420"> | <img src="enter-light.png" width="420"> |

<details>
<summary>Dark theme and the whole window</summary>

| Dark | Whole window |
|---|---|
| <img src="cubicF-dark.png" width="420"> | <img src="window-light.png" width="420"> |

</details>
