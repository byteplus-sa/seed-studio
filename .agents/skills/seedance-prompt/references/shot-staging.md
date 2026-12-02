# Shot Staging

Focused reference for `seedance-prompt`. Read [the entrypoint](../SKILL.md) for
mode selection and caller responsibilities.

- [Shots or stages](#shots-or-stages)
- [Per-shot template](#per-shot-template)
- [Carrying a shot plan](#carrying-a-shot-plan)
- [Dialogue inside shots](#dialogue-inside-shots)
- [Examples](#examples)
- [Checks](#checks)

## Shots or stages

When a multi-shot prompt or shot plan is requested or supplied, a clip that cuts
is staged by **shot**: each shot is one camera setup with its
own size, angle, move and light. A clip that never cuts is staged by **stage**
(see [Scene staging](scene-action.md#scene-staging)). A shot or stage may carry
readable ordered actions, reveals or a sustained state; it is not a single-event
container. Preserve any requested camera path or hold for the continuous take.

| Clip | Stage by | The camera fact lives |
|---|---|---|
| Several cuts, one scene | Shot | On every shot line |
| One continuous take | Stage | In the take's camera path, ordered by space and event |
| A held reaction or a static-by-design format | Single shot | In the requested hold; no separate justification record |

The six-part formula requires only Subject and Action. Camera, light and other
axes remain optional unless requested or supplied in an accepted shot plan.
Preserve those planned facts rather than flattening them into one global setup.

## Per-shot template

State the subjects and shared scene once, then one line per shot. Include grade,
camera and light facts only when requested or supplied; the full template below
illustrates a shot plan containing all three axes. Scope brief-derived look
transitions to their intended shots or intervals; preserve locked palettes
and unchanged looks.

```text
<Subjects with reference bindings and the shared scene, stated once.>
The visuals feature <brief-derived treatment, with any scoped look transitions>.

Shot 1 (0-3 s): <size>, <angle>; <camera move with subject, start and end>.
<Subject> <critical action, ordered events or sustained state>. Light: <source, key side
relative to the lens, quality, colour temperature when it matters>.
Shot 2 (3-6 s): <size>, <angle>; <camera move>. <Subject> <action>. Light:
<source, key side, quality>.
Shot 3 (6-10 s): <size>, <angle>; <static hold, or camera move>. <Subject>
<action>. Light: <source, key side, quality>.

Audio includes <dialogue, ambience, sound effects or music>.
```

Rules:

1. Describe the action and carry any supplied camera or light facts into the relevant shot.
   Camera moves use the vocabulary in
   [Camera language](audio-performance-camera.md#camera-language).
2. One or two camera moves is a simplicity heuristic, not a cap on requested
   or delegated choreography. Preserve compatible paths and readable handoffs,
   including a requested static camera; return genuine simultaneous conflicts.
   Do not impose a clip-wide move count across cuts. Shot count and duration
   follow readable action and source locks, not numeric quotas.
3. When lighting is part of the plan, name the scene's light sources once, then
   give each shot a source and a key side. A cut changes which side of a source the camera sees, or a stated event
   adds a source; it never introduces a source the scene did not declare.
4. Describe an action once, in the shot where it happens. Do not repeat it in the
   shared opening.
5. A cut can reset relationships. Restate the invariants that matter in each shot:
   head count, screen direction, prop ownership and wardrobe. Map references
   in the opening and reassert relevant bindings when a cut creates ambiguity.
6. Time ranges are consecutive and non-overlapping and are a time budget, not
   frame-accurate cut points. Use bare ranges inside the shot line parentheses.
7. Keep generation parameters (duration, resolution, aspect ratio) out of the
   prompt.

## Carrying a shot plan

When a shot plan exists for the scene, copy each shot's size, angle, framing, featured subjects, move and
light facts into its shot line without softening them. If the prompt cannot hold
a planned fact, report the conflict to the plan owner instead of dropping it. A
confirmed project axis appears in the shot lines or carries a scene override.
Storyboard grids and blockout images are planning aids; the plan's facts go in
the prompt text.

When no plan exists, compose only the requested axes. Ask a focused question
when a missing decision materially changes the intended result; do not require
a plan for every prompt. Do not pad the Camera slot with unrequested competing
presets; fill it from a supplied plan or the user's request.

## Dialogue inside shots

Place a spoken line inside the shot that frames the speaker. About 2.2 words/s
is an English planning estimate, not a universal gate. Use measured delivery
or a native-language-informed read; without evidence, timing is provisional.
Earlier guidance reported delayed speech onset under limited conditions;
without the actual artifact this is not verified performance evidence.
Budget onset, spoken delivery with pauses,
and the needed tail after the final word separately. Supplied audio or the
actual delivery determines alignment. If exact words do not fit, propose a
longer shot or a user-approved script revision rather than silently shortening
the line. Prefer a simple closing beat instead of packing speech, a turn and
an exit into the final seconds. Re-check the final take even when a selected
draft is promoted: its picture and soundtrack may differ.

Choose framing and speed for readable speech, action and relevant responses.
Energetic dialogue can use vigorous actor or camera movement; separate actor
energy, camera energy and edit rhythm. Repeated framing or a held exchange is
equally valid. Repair an obscured cue, not the mere presence of movement during
speech. Preserve exact lines and time for registration and recovery.
An explicitly selected Filipino dialogue partner can supplement
delivery direction without choosing a language mix or changing locked text.

## Examples

### Four-shot kitchen beat

```text
@Image 1 defines the mother, @Image 2 the visiting aunt and @Image 3 her
seven-year-old son; each appears once. @Image 4 defines the kitchen: window and
stove at screen-left when facing the front door, table at center-right, front
door at screen-right. The room has two light sources: low late-afternoon sun
through the window, and daylight from outside once the door opens.
The visuals feature a natural warm grade with soft contrast.

Shot 1 (0-3 s): wide shot, high angle; slow crane down from ceiling height to
table height, left to right. The mother crosses the kitchen to the front door.
Light: the window sun from camera-left, long soft shadows across the table.
Shot 2 (3-5.5 s): medium close-up, eye level; slow push-in on the door handle,
ending on the mother's hand as she opens the door inward. Light: the same window
sun from camera-left, her face half in shade.
Shot 3 (5.5-9 s): close-up, low angle; static hold on the son leaning out from
behind the aunt's near leg to tap the door frame once with his fingertips.
Light: contre-jour from the open door behind him, a warm halo on his hair, his
face kept readable by window fill.
Shot 4 (9-12 s): medium shot, eye level; slow drift right as the mother glances
once at the four-place table, turns back and smiles, the aunt answering with an
easy smile. Light: the window sun from camera-left with a warm rim from the open
door.

Audio includes a door latch, one light tap on wood and quiet kitchen ambience.
```

### One continuous take

```text
One-take shot with no cuts. The camera starts at a medium wide on the courier
at the street door while the doorman waves her in, tracks beside her through the
lobby at walking pace, and ends on a close-up of her hand pressing the lift
button. Light: street daylight at the door, cooler lobby fill at the end.
```

## Checks

Before submitting a cutting clip, confirm:

1. Each shot carries the requested size, angle, move or static hold and light
   facts from the supplied shot plan; unrequested axes stay optional.
2. The shot count and lengths fit the duration based on action and delivery
   evidence; preserve requested one-take or hold choices.
3. Every spoken line fits inside its shot with the margin above.
4. No shot stacks competing moves.
