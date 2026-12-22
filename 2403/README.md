# WP-2403 — the page that asks for a window's key

`rietx gui` prints a link that ends in a key. A browser that opens the plain address without
that key gets this page. You ruled what it says on 2026-12-22: use the printed link, or paste
the key. A cookie then remembers the key. The pictures are from commit `1fa3df73b`, in Chromium,
at 1280 × 620 px and at 420 px wide. No project is open.

## What to decide

1. **Is this page's look right?** It takes the start screen's mark, typeface, colours, field and
   button, in one column. The start screen is beside it for comparison.
   Lean: yes, because every value on it is one the app already uses.

   | The key page | The start screen |
   |---|---|
   | <img src="key-light.png" width="420"> | <img src="start-light.png" width="420"> |

   After a wrong key, and in a narrow window:

   | Wrong key | Narrow |
   |---|---|
   | <img src="wrong-light.png" width="420"> | <img src="narrow-light.png" width="210"> |

2. **Are the words right?** The heading is "This window needs its key". The sentence is "Open the
   link that `rietx gui` printed in the terminal, or paste the key from the end of it." After a wrong
   key: "That key does not open this window. Each start of `rietx gui` makes a new one."
   Lean: yes, because they name the two ways in and say why an old key fails.

<details>
<summary>Dark theme</summary>

| The key page | Wrong key | Narrow |
|---|---|---|
| <img src="key-dark.png" width="420"> | <img src="wrong-dark.png" width="420"> | <img src="narrow-dark.png" width="210"> |

</details>
