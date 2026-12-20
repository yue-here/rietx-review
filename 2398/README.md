# The agent panel

Not merged: [rietx#2413](https://github.com/yue-here/rietx/pull/2413).

The Agent tab of the rietx window, built from branch `wp2398-the-agent-panel`. The window is 1440 × 900. The data are the GSAS-II fluorapatite tutorial pattern that ships with rietx. The person's fit has Rwp 9.25 %. The agent proposes to refine the instrument's Gaussian peak width, which gives 9.06 %.

## What to decide

1. **What colour is the agent's proposed fit?** It was a dotted grey, which you found hard to see against the data. The same colour now draws any step you compare in History. Dashed, it draws the agent's fit while that still runs.
   Violet is used for nothing else on the graph. Blue is the colour of the peak marks, and is what the prototype had. Green was the first window's colour for indexing candidates, which are now grey.
   Lean: violet. It stands apart from every other line. Its perceptual distance to the nearest other plot colour is 0.16 in light and 0.18 in dark, and rietx asks for at least 0.13. Blue's distance to the peak marks is zero.

   | Violet (built) | Blue | Green |
   |---|---|---|
   | <img src="over-violet-peak-light.png" width="300"> | <img src="over-blue-peak-light.png" width="300"> | <img src="over-green-peak-light.png" width="300"> |

2. **Does the proposed fit lie over your last fit, or under it?** Over, the proposal is plain to see at full scale. It hides your own orange curve wherever the two agree. Under, your curve stays whole. Violet then shows only where the two differ, and at full scale that is almost nowhere. The observed points stay on top in both. The agent's running fit lies under in both, since you did not ask for it.
   Lean: over. Pressing Compare asks to see the proposal, and pressing it again takes it off. `Largest difference`, under the plot's key, zooms to where the two differ most.

   | Over (built), full scale | Under, full scale |
   |---|---|
   | <img src="over-violet-full-light.png" width="420"> | <img src="under-violet-full-light.png" width="420"> |
   | Over, at the largest difference | Under, at the largest difference |
   | <img src="over-violet-peak-light.png" width="420"> | <img src="under-violet-peak-light.png" width="420"> |

3. **Do Console and Report stay in the bottom panel?** The agent's work is now in the right panel, as you asked. The other two can stay along the bottom, or become tabs beside Agent.
   Lean: they stay. The console's lines are long calls that need the width. Along the bottom, they can be read beside any of the right-hand tabs.

   | Agent on the right, Console along the bottom (built) |
   |---|
   | <img src="over-bottom-light.png" width="640"> |

4. **Where does the Approval or Auto menu sit?** It is now at the head of the Agent tab, beside the line that says what the agent is doing. It was in the top bar, in view from every tab. While another tab is up, the status bar names a waiting proposal, and a click opens the Agent tab.
   Lean: the tab's head. You set it rarely, and while thinking about the agent. In the top bar it also shows to people who have no agent.

   | In the tab (built) | In the top bar (before) |
   |---|---|
   | <img src="over-window-light.png" width="420"> | <img src="main-window-light.png" width="420"> |

5. **The names an agent's script calls.** Two fresh agents saw the signatures alone and said what each does. What other programs do is from memory, and nothing was searched.

   | Built | What it does | What the two readers made of it | Other candidates | Lean |
   |---|---|---|---|---|
   | `live.working("title")` | shows what the agent is doing | both right. It can read as a yes-or-no question, or as the "working state" | `announce`, `start` | keep. `start` suggests something that must be ended |
   | `live.no_proposal("title")` | closes a try with nothing to offer | both right. It can read as a question | `finish_without_proposal`, `close_without_proposal` | `finish_without_proposal`, a close call |
   | `live.wait(seconds)` | waits for the person's next note or answer | both right. Both said it could be taken for waiting on a fit | `wait_for_reply` | `wait_for_reply`, since both offered it unasked |
   | `Reply`, with the kinds `note`, `accepted`, `declined`, `went_back`, `stopped` | one thing the person sent | both right. A note is often no reply to anything | `Message` | keep, to go with `wait_for_reply` |
   | `unread` | what the person sent and the agent has not read | both right | `unread_replies` | keep |
   | `title` on `propose` and `Proposal` | the row the person reads | both right | none | keep |
   | `settings` on `propose` and `Proposal` | the range, exclusions or mode offered with the fit | the weakest. Neither was sure whether it takes names or values. It can be taken for a space-group setting | `project_settings`, `include_settings` | `project_settings` |

   Where the lean is not the built name, nothing has been renamed yet. Chat programs and coding agents mostly call what a person sends a message. A pull request has a title and a description, as `title` and `why` do here. Of these words only `settings` could be taken for a refinement term.

<details>
<summary>Dark theme</summary>

| Violet (built) | Blue | Green |
|---|---|---|
| <img src="over-violet-peak-dark.png" width="300"> | <img src="over-blue-peak-dark.png" width="300"> | <img src="over-green-peak-dark.png" width="300"> |

| Over (built) | Under |
|---|---|
| <img src="over-violet-full-dark.png" width="420"> | <img src="under-violet-full-dark.png" width="420"> |

| The window | With the console open |
|---|---|
| <img src="over-window-dark.png" width="420"> | <img src="over-bottom-dark.png" width="420"> |

</details>
