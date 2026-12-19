# Approval and auto modes for an agent: what you would see

The Refinement workflow at 1440 × 900, on the fluorapatite example. The agent refined the atom
positions in a copy and proposed the result. Before is main; after is
[rietx#2383](https://github.com/yue-here/rietx/pull/2383), not merged.

## What to decide

Five questions, each with a lean. Reply "go with your leans", or name the exceptions, such as "1 card".

1. **Where the notice goes.** A: in the empty middle of the top bar, beside the menu that sets the
   mode. It covers nothing, and nothing moves when it arrives. A long reason is cut short, and its
   tooltip holds the rest. B: a card over the bottom right corner. It shows the whole reason and
   covers part of the parameters and `Refine`. (B is mocked up with styling.) Lean: A, because an
   agent in Auto may propose every few minutes, and a card would cover the work each time.

   | Before: nothing says a proposal arrived | A, in the top bar | B, a card |
   |---|---|---|
   | <img src="window-before-light.png" width="420"> | <img src="window-approval-light.png" width="420"> | <img src="window-card-light.png" width="420"> |

   | | The top bar |
   |---|---|
   | Before | <img src="before-light.png" width="900"> |
   | Approval, a proposal waits | <img src="approval-light.png" width="900"> |
   | After Accept | <img src="accepted-light.png" width="900"> |
   | Auto, nothing proposed | <img src="rest-auto-light.png" width="900"> |
   | Auto, the proposal became the current step | <img src="auto-light.png" width="900"> |
   | Auto, held back by edits not applied | <img src="held-light.png" width="900"> |

2. **Whether the `Agent` menu is always there.** A: always, as three of the four coding agents
   surveyed keep their mode in view. B: only once an agent has attached or proposed, so a person
   who uses no agent never meets it. Lean: A, because the choice has to be made before the first
   proposal.

   <img src="menu-light.png" width="540">

3. **The words.** `Agent: Approval` and `Agent: Auto`; `Agent proposes`; `Agent's fit is current`;
   `Accept`, `Decline`, `Go back`. Lean: keep them. The two modes are your words, and `current` is
   the word History already uses.

4. **The names an agent reads in Python.** `live.proposal_mode` gives `"approval"` or `"auto"`.
   `proposal.status` is `"waiting"` or `"accepted"`, and `proposal.waiting_because` gives the
   reason in a sentence. In a trial, one agent noted that `accepted` sounds as if you had agreed,
   when Auto did it. Lean: change `"accepted"` to `"current"`, and keep the other two.

5. **Whether `Make current` and ⌘Z should also redraw the fit.** Today both leave the graph
   without a curve until the next fit. Accept, Auto and Go back now redraw it, in about 0.13 s on
   this example. Lean: yes, in a separate change, because both can also land on a step that only
   edited a value, and the graph needs a word for that curve.

`Compare` draws the proposed fit over yours:

<img src="window-compare-light.png" width="800">

<details>
<summary>Dark theme and whole windows</summary>

| | The top bar |
|---|---|
| Before | <img src="before-dark.png" width="900"> |
| Approval, a proposal waits | <img src="approval-dark.png" width="900"> |
| After Accept | <img src="accepted-dark.png" width="900"> |
| Auto, nothing proposed | <img src="rest-auto-dark.png" width="900"> |
| Auto, the proposal became the current step | <img src="auto-dark.png" width="900"> |
| Auto, held back by edits not applied | <img src="held-dark.png" width="900"> |

<img src="menu-dark.png" width="540">

| Before | Approval | Auto |
|---|---|---|
| <img src="window-before-dark.png" width="420"> | <img src="window-approval-dark.png" width="420"> | <img src="window-auto-dark.png" width="420"> |
| | <img src="window-compare-dark.png" width="420"> | <img src="window-auto-light.png" width="420"> |

The card of question 1, close up: <img src="card-light.png" width="420">

</details>
