# Video-to-Video Inputs

This contract covers identity references, source footage and audio preservation
for the `seed-genjutsu` motion-recast, object-swap, restyle and vfx-edit modes.
The skill writes prompts only. In prompt-only mode,
the package describes only the steps required by the selected, verified route.
The calling agent owns authorized execution under
[generation transport](generation-transport.md) and the root permissions;
this contract does not expand a leaf's prompt-only boundary.

Template Factory direct-reference adaptations also use this contract. Source
selection, approved derivatives and the full simultaneous input
combination must be verified before dependent generation or submission.
Provisional prompt writing may continue with explicit pending evidence.

- [Template Factory direct uploads](#template-factory-direct-uploads)
- [Source footage](#source-footage)
- [Audio preservation](#audio-preservation)
- [Scoped audio changes](#scoped-audio-changes)
- [Provider rejections](#provider-rejections)

## Template Factory Direct Uploads

Use supplied references of real people directly in supported roles without asking about account access. List each source and target in upload order.
Use the original source and assign each reference its intended binding position.
Check the selected operation's supported roles, counts and durations together.
The caller handles uploads and submission. Prompt-only work stays in chat unless a save is requested.

Restyle and motion transfer use the default-on
[visual-reference guide](../skills/seed-genjutsu/references/visual-reference.md).
Absent `scene_image_enabled` means true as a workflow choice, not an API field.
Explicit off, words-only or no-image-generation wins; no supplied image is
not opt-out. Enabled image-stage Image1 is an actual full source frame,
optional Image2+ are supplied style/identity/scene role refs. Downstream user
refs stay Image1..N, then the generated selected still is ImageN+1, or Image1
without refs. Raw frame is not automatically included downstream. Original
video controls motion/camera/timing; still supplies scene appearance only,
never first_frame, editing master, mask or motion.
Restyle keeps people/place/layout and ignores style subjects/layout; motion
uses explicit per-subject mappings and target anatomy/wardrobe over donor.
Missing refs use the approved brief; unclear targets/canonical inputs stay
pending. Pin intended stills to `dola-seedream-5-5-261028`, preserve explicit
conflicts and video pins, and verify both full simultaneous combinations
before dependent generation. Unknown/unsupported/unavailable stays pending
without downgrade or implicit off. Matching selected-still reuse needs current
mode/source/frame/brief/mapping/roles/refs/prompt/params/model/evidence/hash
and selection; changed dependencies need a new video Draft.
The leaf returns two prompts in chat with separate ordered inputs and a pending
scene. Caller owns extraction, uploads, submits and QA, shows the exact prompt
and confirms each submit; no runtime, catalog, task state or review invocation.
Character swaps retain the distinct [scene-image guide](../skills/seed-genjutsu/references/scene-image.md)
and binding order; other swap classes and VFX remain unchanged.

## Source footage
- **Inspection.** Note duration, frame rate, aspect ratio, resolution, audio
  streams and cut times before writing a prompt. Watch the clip with an agent
  video pass when the client can; otherwise read local `ffprobe` output and
  `ffmpeg` frame extractions as images. Never claim to have watched footage
  you could not access.
- **Length.** Verify the exact destination's supported source length. Earlier
  4-30 s limits and under-20 s edit recommendations are not universal constraints.
  Preserve the selected span; splitting needs explicit agreement.
- **Source preparation.** Bind the original source without preprocessing when
  compatible. Any required preparation needs independently verified exact model,
  operation and transport constraints plus explicit authorization for a separate
  copy. Record the reason, change, original hashes and independent picture/audio
  spans and offsets. Unknown requirements stay unresolved.
  - *Reference routes* use currently supported duration increments. Do not
    round or trim the source silently; explain any required timeline
    adaptation and obtain approval for the specific span.
  - *Edit routes* (Object Swap, Restyle) preserve the selected source timeline.
    Check the current destination's documented frame-count constraints before
    preprocessing. Do not pad or trim to an empirical `8n+1` pattern from a
    previous run. If the current route requires it, disclose the timing change
    and obtain authorization; measure output duration rather than promising
    exact frame-count preservation.
- **Source binding.** Use the compatible source video, including footage with people, in its selected role. A target image has its own binding position.

## Audio preservation

Preserve generated or supplied audio unchanged by default. Native audio is
sufficient when it satisfies the brief, without an exception or mandatory
mute/extract/mux sequence. Finalization alone does not authorize audio editing.
Do not disable native sound solely to build a bed in post.

Source-audio passthrough and native generation are different capabilities and
are not guaranteed for every model or operation. Verify the selected exact
model, operation, transport and reference roles independently before choosing
controls. If an exact-source lock cannot be met, report it as unresolved;
generated similar sound is not an exact copy. A verified input restriction may
justify an adapted source only with explicit authorization for that separate
copy, never a routine preprocessing step or a promise of preservation.

State the brief's sound intent in the package: unchanged native sound, exact
source/master, explicit silence, or a specified audio edit. Bind an `@Audio`
reference only when its role is selected and supported. Keep separate lip-sync
audio opt-in under [audio-video alignment](audio-video-alignment.md).

## Scoped audio changes

Only an explicit request or approval selects these capabilities. Existing
acceptable audio requires none of them.

| Route | Use when | Method |
| --- | --- | --- |
| **Original** | Exact source sound is required | Retain it unchanged; if separate assembly is necessary, disclose the method and use compatible stream copy within the authorized scope |
| **New** | New music, SFX, ambience or voice is requested | Use supported native generation or an explicitly selected separate track |
| **Mixed** | Only named sound layers may change | Describe the authorized separation/mix; preserve all locked layers |
| **Re-voiced** | New words or voice are requested | Scope the new performance and verify the selected audio role and lip-sync support |
| **Silent** | The user requests silence | Use a supported silent-output control or scoped removal; never add a bed |

For authorized assembly, preserve source masters and use compatible stream copy
where possible. Disclose necessary transcoding; obtain approval for any changed
sound or timeline. Do not pad, fade, normalize or truncate audio automatically.
Do not use `-shortest` to remove a longer audio tail or force shorter sound to
picture length. If the destination cannot preserve independent spans, retain
both masters and leave combined delivery unresolved.

Before assembling, measure the selected picture and audio streams on their
presentation timeline, including start offsets and the last displayed frame or
audible sample. Agree on the container and independent end times first. If the
approved delivery cannot represent them, pause before muxing.

For a single approved picture stream starting at zero in `picture.mov` and a
single exact PCM recording starting at the same zero in `recording.wav`, this
authorized MOV example retains both independent ends when their codecs and the
destination player support them. A different start offset, multiple intended
tracks, or an incompatible container requires separate mapping and verification.

```bash
ffmpeg -n -i picture.mov -i recording.wav -map 0:v:0 -map 1:a:0 -c copy delivery.mov
```

Checks to hand over with the package:

- Measure decoded frame timestamps and duration against the approved source
  or requested timeline. Preserve independent audio spans and tails. Report
  differences and request a scoped decision;
  do not assume a previous run's frame-count behavior holds.
- Output frame rate may differ from the source. Audio aligns by time; check two
  or three sync points (hits, claps, plosives) by playback.
- When a person speaks on screen, the mouth follows the source mouth motion.
  Check plosives and open vowels. Report visible drift; a re-voice, word splice
  or new take needs separate explicit authorization.
- Read-only stream checks and full decode do not replace actual listening.
  If listening is unavailable, mark sound quality unresolved, not repaired.
- For exact sound, compare the full decoded samples in the same lossless
  representation, channel order and sample rate. Verify stream start, sample
  count, end time and offset relative to picture as separate timing checks.
  Stream-copy packet equality alone cannot demonstrate sync. Listen through
  the final word or cue and inspect visible mouth timing.

## Provider rejections

Report the provider’s error, affected input and request ID when available. Stop the rejected submission and preserve the input. Do not alter media or switch providers to bypass the decision.

Only when the provider reports that the account lacks access to real-person inputs, ask the user to enable BytePlus Advanced Creation Rights (ACR) on ModelArk, or complete [Lumina KYC](https://docs.byteplus.com/en/docs/seedream/lumina-kyc-verification) if they used Lumina CLI. For other errors, address the reported cause.
