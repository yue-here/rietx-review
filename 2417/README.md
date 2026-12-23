# WP-2417 — History in the right-hand panel, as two tabs or as one

rietx's window on its fluorapatite example, with a plan run, two offers from an agent and one
later edit. The person accepted the first offer and then went back from it. They declined the
second. Pictures are at 1440 px and at 382 px, the narrowest window. "Today" is the window on
`main`. "Two tabs" is built, on branch `wp2417-history-right-panel`. "One tab" is a prototype
that is in no branch. Its Compare works and its Restore does nothing yet.

## What to decide

1. **Should History and Agent be two tabs, or one?** With two tabs, History lists every step with
   its branches drawn, and Agent lists runs, offers and notes. With one tab, the list of runs,
   offers and notes is the history. Each row opens to its steps, and every row and step has
   Compare and Restore. The agent's status line and note box show only while an agent is attached.

   Lean: one tab, because the two lists hold the same steps and a person has to match them up by
   eye. It gives up two things. The branch lines are not drawn, and a single stage is one click
   further away. If you read the branches from those lines, two tabs is the better answer.

   | Two tabs: History | Two tabs: Agent |
   |---|---|
   | <img src="built-history-wide-light.png" width="420"> | <img src="built-agent-wide-light.png" width="420"> |

   | One tab, an agent attached | One tab, the first offer opened | One tab, no agent |
   |---|---|---|
   | <img src="onetab-list-wide-light.png" width="300"> | <img src="onetab-opened-wide-light.png" width="300"> | <img src="onetab-alone-wide-light.png" width="300"> |

## Today, and what is built

Today the first offer reads "declined" though the person had accepted it, and neither offer has a
button. In History the long note pushes every row's Rwp, Compare and Restore out of the window.

| Today: Agent tab | Today: History, scrolled to its end |
|---|---|
| <img src="today-agent-wide-light.png" width="420"> | <img src="today-history-wide-light.png" width="420"> |

In the built version a click opens a step under its row, with Make current and Compare values….

<img src="built-opened-wide-light.png" width="420">

At 382 px:

| Today | Two tabs: History | Two tabs: a step opened | Two tabs: Agent |
|---|---|---|---|
| <img src="today-history-narrow-light.png" width="210"> | <img src="built-history-narrow-light.png" width="210"> | <img src="built-opened-narrow-light.png" width="210"> | <img src="built-agent-narrow-light.png" width="210"> |

| Today: Agent | One tab | One tab, opened | One tab, no agent |
|---|---|---|---|
| <img src="today-agent-narrow-light.png" width="210"> | <img src="onetab-list-narrow-light.png" width="210"> | <img src="onetab-opened-narrow-light.png" width="210"> | <img src="onetab-alone-narrow-light.png" width="210"> |

<details>
<summary>Dark theme</summary>

| Two tabs: History | Two tabs: Agent |
|---|---|
| <img src="built-history-wide-dark.png" width="420"> | <img src="built-agent-wide-dark.png" width="420"> |

| One tab | One tab, opened | One tab, no agent |
|---|---|---|
| <img src="onetab-list-wide-dark.png" width="300"> | <img src="onetab-opened-wide-dark.png" width="300"> | <img src="onetab-alone-wide-dark.png" width="300"> |

</details>
