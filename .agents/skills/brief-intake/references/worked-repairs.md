# Brief-intake worked repairs

All cases are **hypothetical**. Failure descriptions are simulated editorial
judgments, not observed generated-media results.

## A hybrid brief reduced to a genre preset

- **Brief:** A bright noir comedy in a bakery. Viewers should notice the baker
  concealing a missing pastry while the inspector remains oblivious.
- **Initial proposal:** Neon shadows, fearful acting, handheld push-in, teal-orange.
- **Simulated failure:** The palette contradicts the bright request; camera motion
  distracts from who can see the empty tray. Genre has displaced the joke.
- **Smallest repair:** Keep cheerful morning light. Use a stable two-shot where
  the baker slides a receipt over the empty tray while answering the inspector.
  Hold long enough for the viewer to see the concealment before the inspector turns.
- **Tradeoff:** Less overt noir iconography; stronger audience complicity. Borrow
  noir's withheld information without copying its familiar lighting treatment.
- **Acceptance:** A viewer can identify the hidden fact, who knows it, and why the
  framing reveals it, while all supplied tonal constraints remain intact.

## Two treatments that are only palette variants

- **Brief:** Explore ways to make first-time community-dinner guests feel welcome.
- **Initial proposals:** Warm handheld dinner footage; cool handheld dinner footage.
- **Simulated failure:** Both use the same idea and viewpoint. Choosing a color
  temperature does not help the user choose a creative direction.
- **Smallest repair:** A: guest-eye doorway view as diners make room, emphasizing
  personal invitation. B: overhead empty table accumulating each person's object
  and a final extra place setting, emphasizing collective contribution.
- **Tradeoff:** A needs legible ensemble performance; B loses facial connection
  but offers a simpler visual pattern. Neither is selected automatically.
- **Acceptance:** Each treatment explains a different emotional mechanism and a
  concrete feasibility tradeoff; both serve the same audience reaction.

## Two linked prompts, one paste-ready block

**Brief:** "A neighbor's first supper. Wordless, fixed wide in both. Arrival:
the table is full. Supper: the diners make room. Draft the direction and give
me just the Supper prompt. I'll choose the sound later."

**Supplied:** The brief's "Wordless, fixed wide in both" is `user_confirmed`
for both prompts. Its `Arrival` and `Supper` lines fix when space opens up.
Sound is undecided; wordless does not mean silent.

**Inline mini-bible (proposed):** Welcome is something people do with the
space they have. **R1:** Let the width of bare tabletop show whether there
is room for the neighbor. This gives the fixed view something to reveal
without cutting to a face. The plates and their placement are authored
staging, not details supplied by the brief.

| Prompt | How R1 reads here | What to check in playback |
| --- | --- | --- |
| Arrival | Plates fill the near edge; the neighbor stands beside it. | Can we see there is no place yet, without a diner turning the neighbor away? |
| Supper | Two diners draw their plates apart, leaving one place between them. | Do we see both diners make space for one more place without a cut or a word? |

**Supper prompt (draft using the proposal):**

```text
Hold a fixed wide view of the supper table. In front of the waiting neighbor, two diners slide their plates apart along the near edge, leaving bare tabletop wide enough for another place setting. No dialogue.
```

**Outside the block:** No sound treatment was selected. The text specifies
the widening gap; only playback can show whether the invitation reads. If
the user says "only the left diner should move a plate in Supper," revise
that action and its check. Leave Arrival, R1 and the fixed wide unchanged.

## From an interview to an untitled sequence

**User:** "Help me shape a short about a repair cafe. Interview me first.
I'd like shared direction and one prompt for the ending."

**Assistant:** "Who will watch it? What do you want them to take away?"

**User:** "People who are afraid they'll look foolish asking for help.
I want them to feel they could try it. Wordless. I have a last image in mind."

**Assistant:** "We'll keep it wordless and make trying the repair feel
possible. What's the last image you want to keep?"

**User:** "The visitor sews the last button onto their blue coat while the
volunteer watches. You choose how we get there. Keep the coat blue throughout."

**Assistant:** "The wordless format, blue coat and final action are
`user_confirmed`. The lead-up is mine to propose. Let the offer of help read
through whose hands do the work: the volunteer makes the tools available;
the visitor makes the repair."

| Beat, in proposed order | What happens and why | What to check |
| --- | --- | --- |
| 1. At the door | Proposed: the visitor stops with the loose button cupped against the coat. Trying still feels like a decision. | Can we see both the loose button and the pause at the threshold? |
| 2. At the worktable | Proposed: the volunteer slides a sewing kit within reach and draws their hands back. The invitation leaves the choice open. | Does the kit cross the table without the coat passing to the volunteer? |
| 3. Last stitch | Your ending: the visitor sews on the last button; the volunteer watches. | Can we tell it is the visitor pulling the thread through the blue coat? |

**Ending prompt:**

```text
At the repair cafe worktable, the visitor sews the last button onto their blue coat. Keep the visitor's hands and the watching volunteer in view as the visitor draws the thread snug. No dialogue.
```

The first answer supplied an audience and a purpose, not the last image.
Drafting then, even as a suggestion, would have chosen the user's ending.
After the second answer, the untitled lead-up was delegated; asking for scene
names or more approvals would add nothing.

**Two narrower requests:** "Same brief, ending prompt text only" gets just
the text in the block, with no beat map. "Make a still reference of the coat
and button instead" uses visible design checks, such as whether the button
can be distinguished from the blue fabric, not three scenes about sewing.
