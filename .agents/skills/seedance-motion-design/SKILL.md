---
name: seedance-motion-design
description: Write Seedance motion-design prompts for exhibits, title sequences, explainers, product motion and advertising. Describe the movement and route exact graphics to deterministic finishing. Prompt writing only.
---

# Seedance Motion Design

Start with what the audience should notice. A public exhibit might use two
marks moving uniformly until they align. A launch film might reveal its
product and finish on a requested CTA. Choose the timing and visual order
that make the intended event legible.

## Core principle

**Separate exact graphics from generated motion.** Seedance cannot reliably
render or preserve readable text, numbers, charts, logos, or UI. Exact copy
and geometry are out of scope in this workspace; deterministic finishing
happens outside this workspace. Use Seedream only
for synthesized visual layers such as illustration, photography, texture, or
keyframes. Generate text-free Seedance footage; exact-graphic compositing
happens in the destination workflow. If the user intentionally accepts
model-driven plate motion, bind the selected plate explicitly and still inspect
the result; image conditioning does not guarantee text fidelity.

## Choosing the motion

Describe the elements, their relationship over time and the intended landing
state. Use only the camera, sound and styling choices needed for the brief.
A constant rate can make a comparison readable. Stagger, easing, speed
contrast and anticipation can clarify a sequence or add weight when useful.
For a persuasion brief, show the supported product fact and the requested
next action. For an opener, installation or abstract piece, attend to the
experience the audience came for.

## Example modes (menu, not taxonomy)

These six are worked examples. Treat them as a starting point for the category;
the custom-mode procedure below extends the skill to any text/graphic-driven
motion.

| Mode | What it is | Plates to lock first | Motion emphasis |
|---|---|---|---|
| **Launch video (SaaS)** | Product launch or feature reveal, screen-led | App UI screens, feature labels, hero headline | Screen-in-screen transitions, UI state changes, headline reveal |
| **Motion-on-footage** | Talking head with graphics synced to the speaker | Lower-thirds, stat cards, callouts, logo bug | Graphics entrances timed to speech beats, subtle drift |
| **Hypermotion product ad** | Product hero with dramatic camera and material motion | Product sheet, logo, headline, spec labels | Macro orbit, speed ramps, material glints, CTA lock |
| **3D real-estate flythrough** | Architectural walkthrough of a space | Floor plan / render stills, room labels, unit numbers | Continuous camera path, room-to-room reveals, caption plates |
| **2D explainer** | Flat-illustration concept explainer | Illustration frames, icon set, key terms | Scene morphs, icon choreography, kinetic type |
| **Editorial explainer** | Dense text/chart/number story (data journalism) | Full infographic plates, charts, figure callouts | Chart draws-in, figure count-ups, section reveals |

## Prompting workflow

### 1. Resolve the motion design intent

Map the user's request to a dominant intent rather than a fixed label. Separate
materially different treatments:

- screen-led product motion reads as launch/showcase;
- speaker plus synced graphics reads as motion-on-footage;
- product-as-hero with aggressive camera reads as hypermotion;
- space-led camera traversal reads as flythrough;
- illustration-led concept reads as 2D explainer;
- chart-and-number-led reads as editorial explainer.

For a hybrid, choose one dominant treatment and state how the secondary
influence appears. **Default when unspecified:** pick the treatment that best
carries the message with the least text the model must animate.

### 2. Classify the plates and name their finishing owner

For a prompt-only request, return text-free footage direction and a finishing
handoff. Require an existing plate only when the requested prompt binds it.
For the finishing handoff, enumerate every on-screen word, number, chart, logo,
screen, product, and keyframe, then route by fidelity:

- **Logo lockups, headlines, taglines, numbers, prices, CTAs, kinetic type** →
  a deterministic HTML entrypoint with local CSS/SVG and exact DOM/SVG text.
- **Exact app UI, dashboards, charts, and infographics** → deterministic
  HTML-entrypoint graphics. Use Seedream only for intentionally invented or
  illustrative UI where exact copy and data are not required.
- **Real products and logos** → approved official/user assets first; arrange
  exact lineups deterministically. Keep transparent delivery and solid model
  reference derivatives separate.
- **Illustrative or photographic plates** → `seedream-prompt` without exact
  typography; select before deterministic finishing.
- **Storyboard panels, grids and analysis sketches** → planning-only; translate
  their useful choreography into text and omit them from conditioning.
- **Independent text-free production stills** → optionally selected first/last
  frames or references only after approval and model/operation capability checks.

Only eligible production stills, not storyboard panels, may become a `reference_image`,
`first_frame`, or `last_frame` with a stable `@Image N` binding. Exact graphic
plates stay in post when fidelity is required. **The submitted reference array
must match the `@Image N` bindings in the prompt 1:1 — same files, same order.**
Submit only what the prompt actually binds.

### 3. Establish the attention hierarchy before the story

Identify what the viewer can perceive first and what the motion reveals.
Simultaneous elements can invite comparison. For a requested sales sequence,
carry the product claim and CTA in their agreed order.

### 4. Write the action beat (direct, don't describe)

Write the *moment the message lands*, not a static description of the layout.
For each stage, give one primary event, a motive, and a visible end state. A
motion-design prompt that reads like a list of "headline appears, chart
appears, logo appears" is not yet directed — say *why* each element moves and
what the viewer should conclude when it settles.

### 5. Choreograph the motion language

Choose the movement that makes the event legible. State direction and speed
when they matter, and describe where elements meet, separate, stop or continue.
Preserve a requested steady rate, shared timing, camera path or hold. Add
stagger, easing, or weight only when it helps the intended reading.

### 6. Compress reality, don't fake it

A product demo must depict a workflow that could plausibly exist in the
product. Simplification and shortened wait times are fine; impossible fluidity
is not — a one-click transformation that skips every step the user will actually
take erodes trust. Show the steps the buyer will recognize, just tightened.

### 7. Carry decisions into the handoff

For a longer sequence, a compact design seal can record the chosen motion
and any exact graphics reserved for post. Omit it when the prompt already
carries those decisions.

## Which Seedance mode to animate visual plates

The plate classification decides *what* Seedance animates; the mode decides
*how*. Match synthesized or intentionally non-exact visual plates to one mode
(structure via `seedance-prompt`; special syntax and roles require exact
operation and destination evidence). Exact type and UI remain deterministic post
layers unless the user explicitly accepts model-driven fidelity risk:

| Plate set | Mode | Notes |
|---|---|---|
| One locked hero frame (open and/or close) | First/last frame (FLF2V) | Locks the exact composition; first and last images must share aspect ratio |
| A stack of plates in order | One-click video | Material roles → image order → motion amount → editing style → audio; the canonical "still plates → paced video" path |
| Staged reveal across beats | Keyframe sequence / `[Stage N]` | Independent keyframe images per stage, continuous transitions |
| Plates + live presenter or product identity | R2V | Plates as `reference_image` + canonical identity sheets; bind `@Image N` roles |

Prefer **one-click video** when the deliverable is a self-contained paced ad from
a stack of visual plates. Prefer **first/last frame** when only the open and
close compositions matter and the middle is a continuous, model-driven move.
Record the chosen mode and ordered roles in chat or a requested shot manifest (see `seedance-prompt`
storyboard-to-video handoff).

## Output formats

### Motion-design block

Use when the user only wants the motion/graphic wording:

```text
[Motion Design]
<Mode-first sentence naming treatment, plate set, and attention hierarchy.>

[Motion Language]
<Movement and timing that make the intended event legible.>

[Action Beat]
<The moment the message lands, one event, and a visible end state.>

[Design Seal]
<Include only essential locks or finishing handoffs.>
```

### Full motion-design prompt

Use when the user asks for a complete Seedance 2.5 prompt. The full-prompt form
overlays the six-part formula (see `seedance-prompt` for the grammar). The
`[Motion Design]` block is this skill's front-matter for the **Subject + Action**
slot — the message and the moment it lands — plus the attention hierarchy. It is
**not** the Visual Style slot, which stays lighting → lens → grade → sensor.
Plate bindings are declared up front as `[Material Roles]`:

```text
[Material Roles]
@Image 1 defines <selected visual plate> — use its composition and art direction.
@Image 2 defines <independently selected text-free production still> — use only its approved visible attributes.
@Image N defines <product / identity sheet> — use its identity and material only.

[Motion Design]
<What the viewer should notice and when.>

[Subject + Action]
<The product, brand, or message> performs <the event that lands the message> in
<environment and observable tone>. Name the moment the idea lands and what the
viewer concludes.

[Visual Style]
<Lighting → lens → grade → sensor/film look, composed via `seedance-prompt`
and axis presets. Include only when the user names a look.>

[Motion Language]
<Describe the path and timing of the moving elements, including any requested
constant or changing speed.> Keep generated footage text-free where exact graphics will be
composited in post. Preserve bound visual plates rigid, sharp, and undeformed
through every move.

[Camera]
<Locked-off, or named camera move with direction and speed.>

[Audio]
<Voice, music, SFX approach. Dialogue in {curly braces} for lip-sync when
requested.>

[Design Seal]
<Include only essential locks or finishing handoffs.>
```

For multi-beat reveals, use `seedance-prompt`'s optional stage grammar when it
clarifies ordered events or a sustained state. Preserve a supplied shot list.

Keep duration and aspect ratio aligned with the brief, separate from creative
text. Verify all controls against the selected exact model, operation and
destination; the parameter reference is historical, not a source of defaults.

Return the prompt directly. Do not add production workflow, tool selection,
asset management, approval gates, or generation instructions unless the user
explicitly asks for them.

## Composition (never generates)

This skill is prompt-only. It **never calls generation tools.** It composes:

- **`seedance-prompt`** — consolidated creative composition without selecting a model.
  Special syntax, reference roles, duration,
  preview and audio controls require evidence for the selected operation.
- **`seedream-prompt`** — author synthesized
  photographic, illustrative, texture, and keyframe plates. Do not ask it to
  reproduce exact typography or layout; those are out of scope here.
- **`seed-audio-prompt`** — voice and music for the piece, or the audio-first
  pipeline when the user requests lip-synced dialogue.
- Axis presets (`seedance-camera-presets`, `seedance-lighting-presets`,
  `seedance-pacing-presets`, `seedance-acting-console`) — only when the user
  names a specific axis or a supplied shot plan includes one. Preserve compatible
  requested choreography and interval-scoped lighting and grade transitions.
  Clarify actual simultaneous conflicts; move, source and grade counts are
  not family quotas.

## Reference discipline

- **Keyframes as first/last frames.** Lock the exact opening and/or ending
  composition with `first_frame` / `last_frame` (FLF2V). First and last images
  must share the same aspect ratio.
- **Exact graphics as post layers.** Headlines, charts, logos, and UI stay
  deterministic when fidelity matters. A selected solid-background derivative
  may guide model motion, but it does not replace the final exact overlay.
- **Character/location as identity.** When a presenter or real environment
  appears, bind canonical character/location sheets and state "use only the
  appearance/geometry."
- **Stable `@Image N` bindings.** Assign indices once and repeat each binding
  inline where it controls the output. Never make the model guess which plate
  is which.
- **1:1 match.** The ordered reference array submitted to the tool must equal
  the `@Image N` bindings in the prompt snapshot — same files, same order, same
  roles. Report the count and order in chat. Save them in `shot.md` only
  when the user requests a saved handoff.

## Custom-mode procedure

For a motion-design request outside the worked examples:

1. Identify the dominant treatment (screen-led, speaker-led, product-led,
   space-led, illustration-led, or data-led).
2. Enumerate every on-screen word, number, chart, logo, screen, and visual plate;
   route exact graphics to deterministic rendering and synthesized imagery to
   Seedream.
3. Define the one message and the attention hierarchy (what enters first, what
   lands last).
4. Write the action beat — the moment the message lands and the viewer's
   conclusion.
5. Choose timing from the intended movement, including uniform speed when relevant.
6. State the camera (locked-off or named move with direction and speed).
7. Specify audio (voice, music, SFX, and whether lip-sync is requested).
8. Include a design seal when it helps preserve continuity.
9. Add only exclusions that prevent likely motion or text-lock drift.

## Exclusion rules

- Use positive phrasing throughout. Instead of "no jittery, busy motion," write
  "smooth, weighty motion with one dominant element moving at a time."
- Instead of "no distorted logo," keep the generated footage text-free and
  reserve the approved logo lockup for deterministic composition.
- Never exclude text by naming it ("no garbled text" still summons garbled
  text) — instead state the positive: "exact text is added as a deterministic
  post layer."
- Exclude only likely contradictions: camera shake in a boardroom explainer,
  idle decorative motion with no signal job, a second competing focal element
  during the headline reveal.

## Pre-submit checklist

Before returning the prompt (and before any generation task), verify:

1. **Exact graphics handoff.** List exact words, charts, logos and UI for
   downstream finishing. The text-free footage prompt can be delivered before
   those graphics exist. Check the actual assets for any explicit binding.

2. **Visible event.** The described motion makes the requested idea readable.
3. **Attention.** The viewer can follow the relevant relationship or change.
4. **Direct the movement.** Its direction, timing and end state fit the brief.
5. **Respect locks.** Confirm requested pace, synchronization and framing.
6. **Reality compressed, not faked.** The demo shows a plausible workflow;
   impossible fluidity is avoided.
7. **Reference discipline.** `@Image N` indices are stable, roles are stated,
   and the submitted array matches the bindings 1:1.
8. **Composition respected.** The skill composes in prose with
   `seedance-prompt`, `seedream-prompt`, and
   `seed-audio-prompt`; it does not call any tools.
9. **Any design seal** is compact and does not contradict the treatment or the
   text-lock discipline.
10. **The response contains the prompt**, not an unrelated production workflow.
