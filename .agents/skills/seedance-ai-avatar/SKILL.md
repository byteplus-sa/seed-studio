---
name: seedance-ai-avatar
description: >-
  Prepare a reusable presenter avatar and write lip-synced Seedance talking-head prompts. Use a selected portrait or character sheet and optional voice reference to deliver a new script.
---

# Seedance AI Avatar

Builds a reusable presenter from a **portrait or character sheet**
and an optional **voice clip** to write **talking-head prompts** for the supplied script.
The user pastes each prompt block into Lumina or another Seedance UI with the
named references. This skill does not write topics, source B-roll, or edit.
Its output is a take prompt that a downstream edit cuts into a finished video.

When the user asks to submit through a connected transport, follow
[generation transport](../../contracts/generation-transport.md); use the selected reference roles.

## Hard rules

- Use the selected portrait, video frame or character sheet in a supported image role.
  A direct photo can be used for a single take. Build a sheet when multiple views or wardrobe continuity matter.
  See [likeness and inputs](references/likeness-and-inputs.md).
- If the provider rejects an input, report its error and stop that submission.
- For a particular voice, use the selected reference in the supported audio role.
  Bind it for timbre, accent and pacing only. The script supplies the words.
- **Freeze the prompt before handoff.** One paid submission per take; a
   submission must match the prompt the user saw byte for byte.
- For a requested publication, use the destination’s AI-content disclosure.

## Element layout

Saved only when the user asks:

```
projects/<project>/elements/<id>/
  refs/ref_NN_<source>-<desc>.<ext>      presenter reference photos
  refs/ref_voice-timbre.wav              8–15s clean voice (+ ref_voice-timbre-long.wav)
  prompt_char_<id>_turnaround_v01.md
  char_<id>_turnaround_vNN.png           generated sheets; one selected
  character.md                           descriptor, outfit, scene-only props, voice, selected_variant
  PROVENANCE.md                          reference sources, hashes and production decisions
```

PROVENANCE holds no signed URLs, credentials or account data.

## Stages

### 1. Photos
Use the supplied portrait. For a multi-view sheet, select complementary
photos or frames of the presenter. Creator sites often mix in guest photos, so confirm each photo shows
the presenter, using the reference video frames as ground truth. Crop the
presenter out of split-screen frames for a clean wardrobe and setting ref.

### 2. Character sheet (when needed)
Write the prompt with `seedream-character-sheet` (I2I): headshot for face,
reference crop for wardrobe, mid shot for build. Put the on-camera outfit on
the sheet, for example a knit crew-neck, chain and watch. Keep scene-only props
such as a lav mic off it. Suggest 3 seeds, compared next to the real headshot,
and let the user pick. Record `selected_variant` in `character.md`.

### 3. Voice clip (when requested)
Select a compatible clean clip of the presenter's own voice unchanged. An
8-15s excerpt is a suggestion, not a mandatory processing pass. Prepare a
separate derivative only for a verified requirement with explicit authorization. See
[voice reference](references/voice-reference.md).

### 4. Talking-head prompt
Write the prompt from
[the talking-head templates](references/seedance-talking-head.md):
- **1:1 locked** take when the presenter will sit in a split-screen or card.
- **9:16 camera-beat** take when the edit goes full-screen on the presenter.

Settings to give the user: audio on, `resolution: "480p"`, `draft: true`,
no watermark; retain 1080p or the requested resolution as the delivery target
after selection and promotion by `draft_task_id`. Estimate duration
from measured delivery or a native-language-informed read with pauses, plus
about 1s for onset and at least 0.4s of final tail initially (≤30). About
2.2 words/s is an English estimate, not a universal gate. Without delivery
evidence, timing is provisional. Preserve the requested language. Check the
intended performance; if it does not fit, propose retiming or split the
exact script or ask to shorten it when editing is authorized. Keep approved
words unchanged. Use native draft mode for the first take and creative retries;
resolve a missing draft control rather than substituting ordinary 480p.
Re-check the actual final. Deliver the frozen
prompt with
the references named in binding order: the selected portrait or sheet as `@Image 1` and, when requested, the
voice clip as `@Audio 1`.

Keep duration, resolution and aspect ratio in the separate parameter note,
not the model-facing prompt. The prompt describes performance, framing and
relative action; preserve the exact script in its dialogue block.

### 5. Take QA
- Compare a contact sheet against the selected portrait or sheet: face, hairline,
  wardrobe, accessories, props.
- Transcribe the take audio and diff it against the script. No words from the
  voice clip may appear. Treat automatic transcription as fallible evidence;
  listen to suspected errors before declaring a spoken mismatch. Keep the word
  timings for captions added in post. Repeat transcript and lip-sync checks on
  the actual final, including one promoted from a checked draft; do not assume
  its soundtrack or timing is identical.
- Check lip-sync on close frames and on plosives. Distinguish sampled-frame
  inspection from full playback review; frame samples alone do not establish
  lip-sync. Check that the last word completes before
  the clip ends, and listen for unintended music or a second voice.
- Voice resemblance: a rough pitch comparison is only a hint; ask the user for
  a human listen. A native listener judges accent and pronunciation.

At most one retake, and only for a clear defect. Tell the user why before
revising.

## Known failure modes

| Symptom | Fix |
|---|---|
| `PrivacyInformation` on submit | Report the provider error. Do not alter or swap inputs to get past it. |
| Sheet panels leak in (grey bg, full-body pose) | "Use only face, hairstyle, skin tone, build and outfit; do not use the grey background, panel layout or standing pose" |
| Mic or accessory missing | Name it in both scene and subject text and QA it. It cannot come from the sheet. |
| Words from the voice clip spoken | Strengthen the timbre-only binding and check the selected operation’s reference limits |
| Voice resemblance weak | If a retake is authorized, consider an approved alternate excerpt |
| Last words clipped or rushed | Reassess speech onset, word budget and final tail; split the exact script or shorten only with authorization. |
| Gesture on the wrong hand | Name anatomy plus frame side, such as "left hand, frame-right" for a front-facing, unmirrored presenter. |
