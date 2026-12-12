# Lyric timing and performance checks

## Timestamped lyric timeline (for performance videos with lip-sync)

When the performer must lip-sync the full verse and complete lyric coverage
is critical, **do NOT** group all lyrics into one or two large `{...}` blocks.
Instead, bind each lyric line to its own timestamped slot:

```
[2-4 seconds] { We trace the dawn in paper blue, }
[5-7 seconds] { each folded road is something new. }
[7-8 seconds] { The light comes through. }
```

Original illustrative lyrics and hypothetical timings, not a measured track.
Replace them only with the current request's approved lyrics and timing evidence.

Add an explicit mandate:

```
The performer performs every line below in full, in order, at its timestamp.
No line may be skipped, shortened, mumbled, or reordered.
```

**When to use this technique:**
- Rap or fast-paced vocal delivery (high dropout risk)
- Any performance video where complete lyric coverage is a hard requirement
- When the audio reference has dense, continuous vocals with no long pauses

**When NOT needed:**
- Ballads with long pauses between lines
- Videos where the visual story matters more than lyric accuracy
- Native audio where the model has space to breathe

**How to get the timestamps (ASR-to-timeline procedure):**

1. Obtain ASR timings from the supplied master using available authorized analysis, or use a supplied timed transcript. Record the source and method; do not claim listening or transcription that did not occur.
2. Extract word-level `start_time_ms` and `end_time_ms` from the result
3. Group words into lyric lines at natural phrase boundaries (commas, periods,
   bar changes)
4. For each line, take the first word's start time and the last word's end
   time
5. Preserve the raw word/line timings as evidence without rounding. Check ASR
   against listening; uncertain words or boundaries remain marked uncertain.
6. If simpler prompt windows help, derive a separate display interval that contains
   the verified phrase (for example floor the start and ceil the end). Do not
   snap offbeat vocals to a grid or replace evidence with rounded timings.
7. Use verified exact intervals or the separately labeled simplified windows as
   `[X-Ys] { line }` slots. Untimed drafts may use ordered lyric cues; do not invent
   measured timings without the audio.

Hypothetical ASR-to-timeline conversion with an original example phrase:

```
Illustrative word timestamps:
"we" start=17170ms  "fold" start=17530ms  "the" start=17810ms
"dawn" start=18170ms  "in" start=18530ms  "paper" start=18890ms
"blue" start=19450ms end=19730ms

Illustrative phrase interval: 17.170–19.730s; verify against actual audio.
Separate simplified prompt window:
[17-20 seconds] { we fold the dawn in paper blue, }
```

## Audio and lip-sync verification

Keep two checks separate:

1. **Candidate soundtrack coverage:** when native audio is present and matters
   to the deliverable, compare its ASR transcript with the expected lyrics.
   Mark omissions, substitutions, and uncertain sung words; ASR is fallible.
   Revise the timed cues when needed. Restoring the master fixes the soundtrack,
   but cannot repair incorrect mouth motion.
2. **Final picture against the supplied master:** review designated performance
   shots with the original song attached. Check mouth shapes at verified phrase
   boundaries, excerpt offsets, cuts, and head turns. Inspect full playback when
   available; label still-frame sampling as limited inspection.

For assembly, preserve the song's continuous timeline. Probe streams, dimensions,
duration and timestamps; check full decode integrity and audio continuity.
For exact-copy audio, compare encoded packet payloads where applicable and
compare decoded samples with the original master. Record any trim or encoding
change rather than claiming unchanged audio. Do not pad, crossfade, normalize,
or time-stretch the song unless explicitly requested.

Record source and edited take IDs separately, with prompt/reference provenance,
technical validation, inspection scope, and approval status. Preserve existing
takes; an edited candidate remains pending until selected under the applicable approval mode.

## Rap and fast vocal delivery

Rap is the highest-risk vocal mode for lyric dropout:
- Dense, continuous delivery with few pauses
- The model can skip bars without creating obvious silence
- Check candidate lyric coverage when native audio matters; check visible mouth timing against the master for lip sync

Specific guidance for rap:
- Use per-line timing when complete timed coverage is requested and audio evidence
  exists; otherwise supply ordered lyric cues and mark timing unresolved
- Set the "no line may be skipped, shortened, mumbled, or reordered" mandate
- Use ASR on a candidate soundtrack when its lyric coverage matters; do not infer mouth accuracy from ASR
- Consider splitting very long verses (>15 lines) into multiple clips
- Include a delivery cue: "jaw opening fully on vowels, lips stay in frame
  throughout"
