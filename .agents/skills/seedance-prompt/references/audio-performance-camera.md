# Audio Performance Camera

Focused reference for `seedance-prompt`. Read [the entrypoint](../SKILL.md) for
mode selection and caller responsibilities.

- [Special audio and text syntax](#special-audio-and-text-syntax)
- [Choosing the audio route](#choosing-the-audio-route)
- [Emotional direction](#emotional-direction)
- [Scripted dialogue for all speaking characters](#scripted-dialogue-for-all-speaking-characters)
- [Describing screen and UI layout positively](#describing-screen-and-ui-layout-positively)
- [Camera language](#camera-language)
- [Video call scenes](#video-call-scenes)
- [Spatial continuity](#spatial-continuity)

## Special audio and text syntax

These 2.5-based conventions organize sound direction; confirm token spelling
and parsing for the selected exact model, operation and destination. Use plain
language when special syntax is unverified. They do not establish language,
audio-edit or lip-sync capability.

| Content | Syntax | Example |
|---|---|---|
| **Music** | `()` | `(Soft, rhythmic piano music plays in the background)` |
| **Sound Effects** | `<>` | `<A bell rings in the distance>` |
| **Dialogue** | `{}` | `{Hello, welcome back.}` |
| **Subtitles** | `【】` | Provider syntax only; captions belong in post, outside the generated-video prompt |

### Dialogue language reinforcement

Specify the requested language and speaker before the exact approved line:

```
The girl says softly in Japanese: {もう大丈夫です}
```

For regional accents or to prevent language mixing:

> **Dialogue Language + Regional Variety or Accent + Delivery Style + Speaker + {Dialogue}**

```
Dialogue language: American English. The girl says in natural, conversational American English: {I thought you weren't coming.}

Dialogue language: authentic Los Angeles English. The young man says in natural Los Angeles vernacular: {No way, you actually made it.}
```

### Unsupported languages and pronunciation guidance

Verify native voice and lip-sync support for the selected exact model,
operation and destination. Older language lists are not current evidence.
Preserve the selected model and requested language; unknown support does not
select another model or mandate separate audio. Pronunciation notes may help
communicate intent but cannot establish support.
An audio-first route is optional when the user requests separate lip-synced
audio and the destination supports the chosen audio-reference role.

For **Tagalog/Filipino or Taglish** dialogue, compose with the partner skill
`seedance-prompt-25-filipino`, which provides a phonetic annotation system
(stress markers, glottal-stop notation, syllable breakdown), intonation
direction (flat baseline, L-H/H-L phrase accents, question/statement contours),
Taglish code-switching guidance, and an optional audio-first pipeline. Compose
with it only for requested language guidance, after resolving model and operation.

### Direct audio controls

```
No background music. Keep only the characters' dialogue, ambience, and action sound effects.
No subtitles.
No audio at all.
```

A no-music or no-speech sentence is a request, not proof of silence. Choose
the route below before relying on it.

## Choosing the audio route

Resolve sound ownership from the brief before choosing `generate_audio`.
Wordless does not mean picture-only. Native audio can add unwanted speech,
chants or music; negative wording is not a guarantee.
Satisfactory native audio stays unchanged without a finishing pass. Finalization
alone does not authorize processing or a separate bed. An exact-source lock
requires independent evidence for preservation, not just native generation.

| Sound ownership | Route |
| --- | --- |
| Requested native dialogue, lip-sync, diegetic action or ambience, including wordless scenes | Native audio (`generate_audio: true` where supported); specify wanted voices/effects, synchronization and exclusions |
| Exact supplied master or explicitly selected post soundtrack | Preserve the master unchanged; if separate assembly is necessary, disclose and scope it. Picture-only generation is an option where supported, not a universal preparation requirement |
| Purposeful silence | Disable native audio where supported; otherwise propose authorized removal in post and verify silence; do not add a bed |
| Ownership unspecified or contradictory | Ask a focused question; keep the route unresolved rather than infer it from absent dialogue |

For mixed ownership, name which layers are native and which are post. Keep an
accepted native route; changing it needs the user's acceptance. Separate lip-sync
audio remains opt-in. Confirm supported destination controls and reference roles;
return capability conflicts without pretending an unavailable switch exists.
Honor the selected sources and any use limits the user specified. This is a prompt handoff,
not authorization to generate media or perform post-production here.

Describe critical native contact sounds in `<>`, for example
`<the latch clicks as the door closes>`. Exclude unwanted voices and score, then
require playback and listening in the destination workflow. If unwanted audio
remains, reject it or propose an authorized repair, not automatic muting of
requested native sound. A post bed is not automatically frame-synced; place
critical hits only within authorized assembly scope. Re-check a promoted final rather than assume its
soundtrack matches the draft. Exact masters must not be regenerated.

## Emotional direction

Consume the supplied performance intention, trigger, listening task and locks.
Encode what the character pursues and what they register through visible or
audible evidence appropriate to the framing. Do not redo the scene analysis
or replace intention with an emotion-to-gesture checklist.

Two to four cues is a heuristic, not a minimum. Quiet holds, deliberate
non-response and sustained attention need no invented emotional turn.
For an isolated prompt, inline intention is sufficient; a whole-scene plan
or saved record is not required. Use the following templates and vocabulary
only when they fit the supplied intent.

### Single emotional transition

```
<Subject> tries to <supplied attempt toward partner or situation>.
After <supplied trigger>, <subject> registers it through <readable evidence>,
then maintains or changes the attempt as supplied.
<Listener> remains engaged or intentionally does not respond as directed.
Keep <exact dialogue, continuity and timing locks>.
```

### Multi-stage emotion

```
When <subject> hears or sees <first triggering event>, <first observable reaction>.
When <second triggering event> occurs, <change in expression, gaze, or breathing>.
After confirming <critical information>, the emotion that <subject> tries to restrain or conceal
gradually becomes visible through <observable behavior>.
Finally, <subject's final action, expression, or manner of speaking>.
```

### Emotion externalization reference

| Abstract emotion | Externalize as |
|---|---|
| Sadness | lowering the head, shoulders trembling slightly, eyes reddening, fingers unconsciously clutching clothing, tears welling but not falling |
| Joy | corners of the mouth rising uncontrollably, brows relaxing, steps becoming light, unconsciously humming, spinning in place |
| Nervousness / anxiety | frequently checking watch, fingers tapping tabletop, rapid breathing, eyes darting, unconsciously biting fingernails |
| Anger | both fists clenched, jawline tense, chest heaving, eyes sharp, squeezing words through gritted teeth |
| Relief | long exhale, tense shoulders relaxing completely, a faint smile appearing, looking up toward the distance |

## Scripted dialogue for all speaking characters

Every character who speaks in the video — including background characters,
people on phone screens, voiceover narrators, and characters with a single line
— needs explicit scripted dialogue with the speaker and requested language
identified. Preserve exact approved words. The `Dialogue language` prefix below
is an optional authoring convention, not a required parser token.
Characters without scripted lines may ad-lib content that does not match the
brief. Preserve intentional nonverbal voices; do not invent words for them.

```text
Dialogue language: English. <Character> says in natural <accent> English: {exact line here}
```

This applies to:
- Main on-camera characters
- Characters visible only through phone/laptop screens during video calls
- Voiceover narrators (use "voiceover narration" after the accent qualifier)
- Characters with a single word or short phrase

Direct phone-screen character voices as "slightly distant through the phone
speaker" to differentiate them from on-camera dialogue.

## Describing screen and UI layout positively

When directing what appears on a phone, laptop, or tablet screen, prefer
describing what the screen should show. Necessary edit-scope exclusions are
valid; neither positive nor negative wording guarantees exact layout.

**Wrong (negative):**
```text
No selfie picture-in-picture. No small inset window. No secondary camera view.
```

**Right (positive):**
```text
The phone screen shows a single full-screen video feed — his face fills the
entire screen edge to edge against a plain background, with no generated UI
copy. Any exact call timer or overlay is added in post.
```

The positive description makes the intended layout clearer without proving
fidelity. Any eligible layout reference needs independent authority and exact
role support; it does not replace post-production for deterministic UI or copy.

## Camera language

Camera paths, focus and lighting are visible targets, not hard family quotas.
Historical 2.5 T2V observations about face focus or timed cues do not establish
support or failure for another model, operation or reference bundle. Preserve
compatible choreography and source locks; clarify actual simultaneous conflicts.

For a requested or supplied shot plan, keep each shot's size, angle and move on
its own line as shown in [Shot Staging](shot-staging.md). For a new shot with
open framing, choose a viewpoint that serves the action. Preserve the camera
in a source-locked edit.

### Basic terms

| Type | Common Terms |
|---|---|
| Shot size | extreme wide shot, wide shot, medium shot, close-up, extreme close-up |
| Camera movement | push in, pull out, pan, lateral move, follow shot, orbit, dive, dolly out, tilt up, handheld shake |
| Camera position and viewpoint | low angle, overhead view, first-person view |

### Popular techniques

These can be used directly. If the frame has several subjects, still state
**which subject** the camera follows, **where** the movement begins, and
**where** it ends.

| Technique | What to Specify |
|---|---|
| One-take shot | Subjects, spaces, and events the camera passes through in order |
| Dolly zoom | Subject size to preserve; whether background moves closer or farther |
| Aerial view | Viewing height, movement direction, environmental area to reveal |
| FPV | First-person flight/traversal path, speed, turns |
| Bullet time | Action to freeze/slow down; camera orbit direction |
| Handheld camera | Subject being followed; amount of shake |
| Bounce speed ramp | Where action accelerates, decelerates, or rebounds; final resting state |

### Uncommon cinematography terms

For niche or potentially unrecognized terms:

> **Cinematography Term + Target Subject + Visual Change + Foreground/Background Relationship + Direction or Speed**

```
Rack focus: shift focus smoothly from the leaves in the foreground to the person in the
background. The leaves gradually blur while the person's face changes from soft to sharp.
```

For a precise transition, also state the **trigger time**, **occluding object**,
**camera direction**, **transition method**, and the **composition or motion
trend** that should continue afterward.

Additional cinematography examples:

```
Shallow depth of field: keep <Pastry Chef>'s eyes and face sharp while the glass jars and lights
in the background become soft, circular bokeh.

Tracking shot: move horizontally at the same speed as <Skateboarder>, keeping the subject sharp
while the roadside wall forms horizontal motion blur from right to left.

Golden hour: warm, low-angle sunlight enters from behind and to the left of <Hiker>, casting
long shadows across the mountain ridge.

Natural vignette: darken the four corners gradually while keeping the brightness and skin tone of
<Pianist> in the center natural, without a black border.

Whip-pan transition: at 5 seconds, move the camera rapidly to the left. Cut when the foreground
bookshelf fully covers the frame, then continue moving left at a similar speed in the next scene.
```

> Aperture, focal length, and shutter values can be included, but the intended
> **visible result** is usually clearer than a numeric value alone.

## Video call scenes

Video calls shown on a phone or laptop screen can introduce unwanted
picture-in-picture layouts. Treat this as a failure hypothesis to inspect,
not a universal behavior of every model or reference bundle.

### Rules for video call scenes

1. **Separate exact screen work.** Exact UI and copy belong to a destination
   post layer, not generation prompts or new work by this leaf. If a supplied
   independently eligible layout reference is selected, verify its supported
   role and authority. Image conditioning does not guarantee pixel fidelity.

2. **Preserve the on-screen person's identity authority.** Keep approved
   character bindings and describe the required visible movement and speech.
   If a reviewed take is static, diagnose conflicting roles or references
   before proposing a repair. Do not discard canonical identity or invent a
   market-specific person to work around an assumed failure.

3. **Use a Camera and Blocking section.** When a scene alternates between
   showing the main character's face and showing the phone screen, define
   explicit shot types:

   ```text
   [Camera and Blocking]
   The camera alternates between two shots:
   1. <Character>'s face — the camera faces them directly, eye-level.
   2. The phone screen — over the shoulder, showing the screen clearly.
   ```

   Then label each stage with "Shot 1" or "Shot 2" so the model knows
   which view to render at each timestamp.

## Spatial continuity

For movement-heavy scenes, define a spatial continuity contract before writing
shots or stages:

```text
Spatial continuity:
Start: [subject positions and orientation]
Travel axis: [origin → boundary or waypoint → destination]
Subject order: [who leads, follows, blocks, or remains stationary]
Boundary behavior: [who crosses, stops, lands, exits, or disappears]
End: [final subject positions and travel direction]
Forbidden transitions: [reversal, position swap, offshore approach, pursuer crossing ahead, etc.]
```

Use physical locations and ordered states rather than relative verbs alone.
"Enter the beach" can be ambiguous; "forest interior → inland tree line → white
sand → along the shoreline" defines a testable trajectory. When screen direction
matters, state it explicitly and keep it consistent across cuts.

Every cut can reset relationships. Repeat critical invariants — lead/pursuer
order, travel direction, boundary state, and absences — in every shot or stage
where they matter. Describe the positive physical state first, then add the most
important exclusion.
