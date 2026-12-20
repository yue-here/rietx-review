# WP-2399 — the space-group dialog's filters

`Change space group…` on the fluorapatite example, in a 1280 × 820 window, built from rietx pull
request [2405](https://github.com/yue-here/rietx/pull/2405). Asked for by the maintainer on
2026-12-20: filters by crystal system and centring, and a text search that reads the crystal system.

## What to decide

1. **Do the two filters look right as drop-down lists under the search field?** They take the
   search field's own border and height. Each holds one choice, so `cubic` with `F` gives the 14
   F-centred cubic settings. The alternative is a row of buttons for the centring (Any, A, B, C, F,
   I, P, R), one click each and always visible. The seven crystal systems are too long for a row of
   buttons at this width, so the two filters would then look different.
   Lean: the two drop-down lists, because they match each other and take one line.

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
