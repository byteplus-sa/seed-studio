---
name: seedance-music-video
description: Write or revise Seedance music-video prompts from songs or artist briefs. Map beat density, lyrics, performance and visual timing for rap, dance, narrative or hybrid formats. No media generation.
---

# Seedance Music Video

Write ready-to-use Seedance prompts for music videos. Generic creative
composition uses `seedance-prompt`; preserve the selected model and verify
special syntax for its exact operation and destination. The music is the
fixed brief: every visual decision is planned backward from the track's
sections, beats, and energy. Make the format, the song map, the beat contract,
and the brief-derived treatment visible in the prompt, not just the scene content.


## Input and output contract

Input: song structure, desired format, performer locks, beat contract, audio intent, and the timing-reference mode.

Output: a music-video direction block or complete video prompt.

## Procedure and reference loading

Use output-templates for the requested deliverable, specialized-formats for rap/vertical/custom format details, and the core workflow below for song/beat/audio decisions.

Read only the mode-specific resources needed for the request. Reference paths
mentioned in prose are relative to this skill directory unless a link says otherwise.

- [Output Templates](references/output-templates.md) — Output formats.
- [Specialized Formats](references/specialized-formats.md) — Format-specific rules; Custom-format procedure.
- [Hypothetical repairs](references/music-repairs.md) — Read when pacing, lyric timing or a revision fails the intended musical relationship.

## Workflow boundary

Return directing prompts and reference-role guidance. Include preparation,
assembly, and verification notes when requested; keep transport, tool setup,
and submission instructions outside this skill. Missing timing evidence stays
unresolved. Technical success and sampled-frame inspection do not establish
playback quality or user approval.

## Source basis

- Official Seedance 2.5 prompt guide, launch blog, and ModelArk docs — audio
  bracket syntax, `@Audio N` timing-authority contract, the one-take singer
  example, timestamp grammar, and limitations. See `seedance-prompt`.
- Music-video craft and beat-sync practice — format taxonomy, song-section
  energy mapping, and section-relative cut density (sources below).
- Genre conventions — per-genre visual recipes, vertical-vs-landscape norms.
- Timing-reference support depends on the selected model, operation and
  destination. Verify current capabilities before choosing an input role;
  timestamp cues, reference carriers and ASR checks are techniques, not
  guarantees of lyric coverage or lip sync.

Third-party craft references, not model capability evidence:
[AI music-video production workflows](https://www.creativeainews.com/articles/how-to-make-ai-music-video-2026/),
[Beat-synced 30s edits](https://aitoolsguidebook.com/en/articles/ai-music-video-tutorial/),
and [music-video section-arc planning](https://blog.celtx.com/how-to-write-a-music-video-script/).
The recipes generalize these principles rather than copying published prompts.

## Format & genre bank

Read `references/music-video-recipes.md` when recipe examples would help the
requested format or treatment. Recipes are optional ingredients, not genre
requirements; custom direction is an equally valid starting point. Do not paste
the whole bank into a prompt.

Choose a bespoke treatment, a coherent hybrid, or deliberate section transitions
within the brief. Scope palette, lighting, camera and rhythm changes to their
intended sections; resolve incompatible simultaneous directions, not differences
between genres. A bright rap video or kinetic acoustic performance needs no
exception. Preserve source locks, exact audio, approved lyrics, identities and
requested unchanged styling. For preservation-only edits, change only the
authorized axis; do not invent staging, cuts or story facts.

Formats: `performance`, `narrative`, `conceptual`, `lyric`, `visualizer`, `hybrid`.
(Here and throughout, `visualizer` means a music / audio-reactive visualizer,
not a data or code visualizer.)
Genres: `hip-hop-trap`, `edm`, `pop`, `indie-dream-pop`, `rock`, `rnb-soul`,
`country`, `classical-acoustic`, `abstract-visualizer`, plus a custom template.

## Core principle

The song is the brief. The music drives the video, not the other way around.
Do not write a story first and then smear a song over it — map each song
section to a visual assignment, and let the track's energy, tempo, and vocal
set the pacing, framing, and cut density.

For every prompt, define:

```text
format                 which video type this is (and its direct/indirect address)
song map               each section → visual assignment, energy, and end state
performance ratio      how much screen time is performer vs atmosphere per section
beat contract          which audio events the cuts and camera land on
audio treatment        native audio, a supported master timing reference, or silent picture for post
treatment              brief-derived palette, lighting, camera, rhythm and intended transitions
exclusions             only contradictions with the brief, source locks or technical contract
```

## Prompting workflow

### 1. Resolve the format

Map the user's request to one format. The format decides the address mode,
which shots matter, and where the performer sits in the frame:

- **Performance** — the artist lip-syncs to camera (direct address); energy and
  mouth-to-vocal sync carry it. Close-ups, medium shots, full-body dance.
- **Narrative** — a short film; the song is the score (indirect address);
  characters never address the camera. Lyric relation can be literal
  (illustration), emotional (amplification), or deliberately detached
  (disjuncture).
- **Conceptual** — no plot; one governing visual rule, image, or metaphor that
  encodes the track, executed with mechanical rigor.
- **Lyric** — the lyrics are the primary visual; word-level sync to the vocal.
  Generate a text-free background and supply the word timing to the editor.
- **Visualizer** — abstract, audio-reactive imagery with no performer and no
  lyrics; the visuals "image the sound" (waveforms, particles, geometry).
- **Hybrid** — combines performance with narrative or concept. One possible
  arrangement places performance in choruses and narrative in verses; choose
  their allocation from the actual song and intended audience effect.

When the format is unspecified, recommend one from the intended audience effect
and supplied track evidence, with a brief reason. Mark the recommendation
provisional when these inputs are missing. Narrative intimacy, a held conceptual
image, performance energy and a hybrid are alternatives, not genre assignments;
choose only what serves this brief.

### 2. Map the song to a visual plan

Start with the available evidence: listen to the supplied track when accessible,
using a supported media tool; otherwise use the user's section map and label it
as supplied. If neither exists, provide a **provisional treatment**, not invented
BPM, timestamps, lyrics or claims of having heard the song. Ask for audio only
when exact synchronization depends on it; continue untimed creative work.

Record audible changes (density, vocal delivery, texture, silence, accents and
phrase boundaries) separately from proposed visual choices. A genre or section
name does not establish its energy. A chorus may become quieter; a through-composed
track may have no chorus at all.

| Relationship | When it serves the brief | Visual choice |
| --- | --- | --- |
| Escalation | Audible build or requested release | Increase scale, movement or cut density on the supported change |
| Restraint | Intimacy, quiet refrain or sustained tension | Hold framing; let a small performance change carry the section |
| Repetition | Ritual, obsession or a deliberately stable hook | Repeat the composition or action with intentional continuity |
| Counterpoint | Requested emotional tension between image and sound | Hold calm imagery against dense sound, with a clear intended effect |
| Departure | Actual texture change or requested structural contrast | Change one visual rule without inventing a bridge |

Give each section one primary assignment and an end state. Choose its relationship
from the audible evidence and the audience effect; keep repeated hooks unchanged
when repetition is the point. Recipe energy arcs are **creative heuristics**, not
API rules or requirements for every song. Preserve a requested continuous take.

### 3. Set the audio contract

State the requested output audio and, separately, whether a timing reference is
needed. Confirm song permissions for this request before using a master;
an uploaded file, carrier choice or prior project's approval does not establish
permission.

**Native audio (default when no master is involved).** Seedance co-generates
audio and video in one pass. Use the bracket syntax in the Audio slot and
inside `{...}` for sung or spoken lines. Choose exactly one of these patterns —
they are mutually exclusive, do not combine them:

```
(Soft, rhythmic piano music plays in the background)
{the exact sung line}
<the kick hits on each downbeat>
```

```
No background music. Keep only the singer's voice and the room ambience.
```

```
No audio at all.
```

When the clip must sit under an existing master in post, add a direct control
line so the model does not invent music (the generated file may carry no usable
track — re-mux the master in assembly).

**Supplied-master timing reference (when needed).** Select the reference
transport for the current request from the destination's verified capabilities:

- Use `@Audio N` when the chosen model and operation support song audio as
  timing input.
- A black-sync video carrier is optional when the destination supports using
  a video's audio for timing and the user selects that approach. Container
  acceptance alone does not prove the model uses its audio. Do not force this
  carrier or replace a supported direct audio input by default.
- If neither is verified or available, keep the prompt provisional with
  supplied event or lyric cues and plan original-master assembly. Do not claim
  audio conditioning or exact lip sync.

These are reference-role choices, not instructions to submit a job. Keep
generation transport and approval with the caller's current-request contract.
No input route guarantees a copied soundtrack or exact mouth timing.

Preparation should preserve the source master and record each segment's exact
start, end, duration, and audio provenance. Prepare the carrier within the
authorized production workflow; if only a prompt is requested, describe the
selected asset without claiming it exists.

If a black-sync carrier is selected and supported, use this preparation contract:

| Property | Contract |
| --- | --- |
| Picture | Pure-black H.264 frames; no performer or scene content |
| Resolution / fps | Match the target where practical; 24fps is a common choice |
| Audio | Original song segment; stream-copy compatible audio rather than applying a blanket AAC re-encode |
| Timing | Local time zero maps to the recorded segment start in the full master |
| Duration | Natural scene window within supported limits; avoid cutting through a word |
| Container | MP4 with compatible streams; inspect actual timestamps and encoder delay |

Compressed-audio packet boundaries may prevent sample-exact stream-copy trims.
Record the actual excerpt offset and duration. If precise trimming requires
re-encoding, treat that file as a derived timing reference and preserve the
untouched master for final assembly. Do not label a re-encoded carrier as
bit-identical to the master.

For supported direct audio, use this reference-role block:

```text
[Song Timing Authority]
@Audio 1 supplies the approved song segment. Its vocals, pauses and musical
accents guide visual pacing and requested lip sync during designated
performance shots. Render the directed scene imagery.
```

For a selected, supported black-sync carrier, use this block instead:

```
[Song Timing Authority]
@Video 1 contains the supplied song segment over pure-black frames. Its vocals,
pauses, and musical accents guide the visual pacing, gestures, cuts, and
requested lip sync. Match <performer>'s visible mouth to the referenced vocals
only during the designated performance shots. The black picture is a timing
carrier; render the directed scene imagery.
```

Native output audio is optional. Request it when a candidate soundtrack or
soundscape is wanted; otherwise specify silent picture for assembly with the
supplied song. Do not promise that either choice ensures lip sync. Preserve
verified sung lines in `{...}` for designated lip-sync shots, with per-line
timing for dense vocals. Narrative and B-roll shots need no sung performance.

For exact supplied-song delivery, assemble the picture against the uninterrupted
original master and copy its audio without re-encoding where compatible. Verify
that the final audio matches the master, independently of any candidate
soundtrack. This also avoids excerpt-boundary gaps and repeated audio packets.

These options apply to song-led scene creation. Dialogue-only audio references
retain their own contract. For edits to existing music-video footage,
`@Video 1` is the source scene and preserves its actions, camera path, cuts,
duration, and existing mouth motion; additional images specify the requested
visual change. Do not replace that source with a blackout carrier. Retain intact
native sound and re-check mouth timing. If the edit changed or dropped the
song, report the discrepancy and restore the approved master only within
authorized audio scope.

### 3a. Candidate audio is not exact master reproduction

When native audio is requested with a supplied timing reference, vocals and music
may be re-performed or altered. Treat that soundtrack as a candidate, not a copy.
Keep the supplied master as the final soundtrack authority whenever exact
fidelity is required. Audio equality verifies sound preservation; it does not
verify visible lip sync.

### Vocal timing

For lip-sync, dense vocals, rap or exact lyric coverage, use [lyric timing and verification](references/lyric-timing.md).
Keep approved words, original timestamps and audio tails. Check transcription
against actual listening. Mark unmeasured cues provisional. Instrumental
direction needs no invented lyric timeline.

### 4. Set the beat and cut-density contract

The beat grid gives the timing; emotion and story decide what lands on it.
Timestamps are a **time budget, not frame-accurate** — direct the beats in the
prompt, then snap the final cut to the audio master in post.

In-prompt, name each audio event, the visual event it triggers, and their
relationship (simultaneous, leads, or trails):

```
Each direction change lands on a downbeat.
At 5 seconds the camera crash-zooms on the kick.
The chorus cuts land on the beat; the final pose holds on the last hit.
```

For assembly, place markers at the **actual chosen audible events**: a breath,
snare, silence, phrase ending or downbeat. Whole-bar cuts are an optional regular-grid
technique, not suitable for every track. There is no universal early-frame offset:
review synchronization against the master and adjust for the intended perception.
Counterpoint may deliberately hold across an accent; label that relationship.
Irregular meter, rubato and continuous takes do not require grid-aligned cuts.
Use verified timestamps only where precision is requested; event-relative cues
remain valid. Re-check mouth timing for any lip-synced performance.

### 5. Right-size the scenes

Plan each section at its natural duration within the selected model/operation's
evidenced limits, not a family-wide 4–30s assumption.
One song section, one primary event, one visible end state per generation.
Chain approved sections via `return_last_frame` / `first_frame` with a shared
reference bundle and assemble in post. Reserve a 30s single-pass or native
extension for a genuine continuous take (one unbroken performance) where
seamless motion across section boundaries matters more than per-scene iteration.

For lyric videos, generate text-free imagery with clear space for type. Give
the editor a separate cue sheet with the exact words, beat or time anchors
and the requested word-level animation. Keep sung words in the performance
prompt when needed for lip sync.

### 6. Direct the performer

For lip-sync, give the exact line and a delivery cue, and specify the camera
angle to the mouth:

```
The singer looks into the lens and performs in energetic American English,
jaw opening fully on vowels: {I am still the one you know}
```

For acting, use observable cues, not mood words alone — see
`seedance-acting-console`. For a one-take performance, state
`one continuous unbroken shot, no cuts` and list the spaces and events the
camera passes through in order.

### 7. Compose with the six-part formula

Assemble the treatment into the `seedance-prompt` creative formula. Braces,
reference roles and timing settings require exact operation and destination evidence:

> **Subject + Action or Event + Scene and Environment + Visual Style + Camera Movement/Cut + Audio**

Chain the Visual Style slot as lighting → lens → grade → look. Keep the treatment
in the Visual Style slot, the beat contract in the Camera/Cut and Audio
slots, and the sung lines in `{...}`. Do not describe the same action twice.

### 8. Optional treatment summary

When useful, close with a compact summary of the intended treatment, continuity
and section transitions. Omit it when it repeats the prompt or the user wants
only a scoped change. A summary is optional and never an additional style lock.

## Partner-skill routing

This skill owns the music-video layer: format, song map, beat contract, audio
contract, and brief-derived treatment. Other axes belong to their owning preset skills — see
the canonical axis→skill table in `.agents/contracts/seedance-reference.md` (including
`seed-audio-prompt` for an original music or vocal master, and `seedream-storyboard`
for explicitly requested storyboard prompts). Keep the returned prompt package focused on the requested
direction and workflow. Never let two skills fight:

**Guardrail:** the brief supplies palette, lighting and camera intent. Compose
requested axes with their owning preset skills. Scope grades and lighting to
their intended intervals and preserve approved choices. One or two camera moves
is a planning heuristic, not a cap on explicitly requested coherent choreography.
Check readability and incompatible simultaneous paths. Compatible combinations
and planned transitions are valid; reject only concrete conflicts with the
brief, source locks or verified capability.

## Rights and safety

- Use **original music by default**. Reproducing a real artist's copyrighted
  song in a prompt or as a timing reference requires documented permission from
  the rights holder for the current song and intended use. Never infer this
  from a prior project, an uploaded track, a filename or a generation request.
  With permission unresolved, ask; offer an original, non-imitative alternative
  without reproducing the protected song.
- Keep `watermark: false` where the tool supports it; enable the AIGC watermark only when the
  user explicitly requests it.
- When a new master is requested, propose original music from an approved
  source. Generation alone does not establish distribution rights; confirm
  applicable permissions and terms for the intended use.

## Exclusion rules

- For silent picture or assembly with a supplied master, use the verified
  silent-output control where available. Describe the intended soundtrack
  only when generated audio is requested.
- Do not use exclusions as a substitute for positive audio and beat direction.
- Exclude only likely contradictions: an unselected face or voice, readable
  logos, an unwanted second vocal, or a palette change that violates a user lock.
- Avoid direct imitation of living artists or directors; describe observable
  craft traits (one governing visual rule, structural bookends, contained
  staging).
- Keep genre recipes stereotype-safe: default to positive, progressive
  performer framing; do not reproduce objectifying legacy tropes.

## Self-check

Before returning the prompt, verify:

1. The format is named and its address mode is respected.
2. The song map assigns one primary event and a visible end state per section.
3. The beat contract names the audio events and their visual relationship.
4. Restraint, repetition, counterpoint or escalation is justified by the supplied
   track/brief; no chorus, bridge or energy change is invented.
5. Audio intent and current-request song permissions are explicit. Select
   direct audio or an optional black-sync carrier only with verified support;
   otherwise leave timing conditioning unresolved. Existing-footage edits
   keep the source scene as `@Video 1`.
6. Assigned lip-sync lines appear verbatim in `{...}` and match the supplied
   segment. Existing-footage edits preserve source mouth motion and require
   playback checks against the master afterward.
7. Dense vocal coverage uses per-line cues; required timing is verified from audio
   or explicitly unresolved. Raw evidence and simplified prompt windows stay separate.
8. Native audio is optional; when requested, account for re-performance risk.
   Exact-song delivery preserves the original master and checks audio equality
   separately from lip-sync playback.
9. Each proposed generation uses a live-supported natural duration, or is an
   explicit continuous one-take.
10. The custom treatment, hybrid or section transitions are coherent and respect
    the brief and source locks; recipe membership is not an acceptance condition.
11. Any optional treatment summary preserves intended continuity and departures.
12. The response contains the prompt, not an unrelated production workflow.
