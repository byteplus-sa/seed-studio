# Seedance 25 Edit

Details for [vfx-edit](vfx-edit.md) within Seed Genjutsu.
The [entrypoint](../SKILL.md) owns scope and caller boundaries.

- [Seedance 2.5 editing](#seedance-25-editing)

## Seedance 2.5 editing

The methodology above (sections 1–11) targets Seedance 2.0. For **Seedance 2.5**
video-to-video editing, combine this mode's VFX discipline with the
`seedance-prompt` structured-editing pattern. Field-tested notes:

### Model matrix

| Need | Model | `omni_reference_task_type` | Notes |
|---|---|---|---|
| Full-duration edit (match source length) | Seedance 2.5 (`dreamina-seedance-2-5-260628`) | `edit` | Preferred. Duration auto-locks to ~source length (up to 30s). |
| Explicit legacy edit / Fast / Mini | Seedance 2.0 (`dreamina-seedance-2-0-260128`) | `edit_video` | Earlier client tests returned about 5s; historical observation, not an operation-wide duration limit. Verify current support before selection. |
| Video extension | 2.5 | `extend` | Native forward/backward extension. |

> 2.5 accepts `auto | reference | edit | extend`. It **rejects `edit_video`**
> (that value is 2.0-only) with `InvalidParameter`. 2.0 uses `edit_video`.

This matrix records historical model/operation observations, not family
capabilities. A 4K requirement does not authorize a model switch. Bind current
provider, exact model, operation, transport and tool revision before settings.

### Canonical 2.5 edit structure

```text
[Edit Goal]
Edit @Video 1. <one-sentence change: replace / add / relight / weather>.

[Source Video Role]
@Video 1 is the sole editing master. It defines <subject, scene, actions,
camera movement, occlusion, event order>.

[Target Material Role]          (only when a reference defines the target)
@Image 1 defines only <target>'s <appearance/structure/material>. Do not use
<irrelevant background/people/composition>.

[Edit Scope]
Modify only <object / region / time range / audio category>. Exactly one
<subject> remains in frame — never a second or duplicated copy. Do not modify
<content to preserve>.

[Content to Preserve]
Keep <identity, motion, timing, camera, lighting> from @Video 1 unchanged.
```

Carry the VFX discipline over: name the change with a timestamp when localized,
embed lighting in the new world, keep audio unchanged unless explicitly edited,
add face protection, and
ground the preserved subject (no cut-out edge, no halo).

### Standard edit guardrails (field-tested)

Include these lines in every 2.5 edit that preserves a subject:

- **Quantity**: `Exactly one <subject> in frame — never a second or duplicated copy.`
- **Non-reaction** (when the subject must not react): `The <subject> does not react to the <change> — performance, gaze, and timing stay exactly as in @Video 1.`
- **Grounding**: `The <subject> stays naturally grounded in the scene — no cut-out edge, no halo; rim light matches the key direction.`
- **Face protection** (any visible face): `Real human skin with pores and catchlights — never waxy, smoothed, or warped.`

### Weather / subject-state change (wet ↔ dry)

To change only the weather while keeping lighting and camera fixed (and flip the
subject's wet/dry state):

```text
[Edit Goal] Change the weather from <A> to <B> while keeping <subject>, the camera
movement, and the lighting direction the same.
[Edit Scope] Change only the weather — <rain/sun…> — and <soak | dry> the subject's
hair and clothing. Do not modify <face, body, gestures, timing, camera, key light>.
Lighting: Keep the same key light direction from @Video 1; <overcast softens /
sun brightens> slightly. No other lighting change.
```

Name the state change on the body: dry→wet (`hair flattened, darker, clinging,
water running down the face; fabric darkens and clings; rain beads`) or wet→dry
(`hair lightens and fluffs, lifts in the breeze; fabric dries loose`). That
visible state change is the acceptance test for the edit.

### Language swap / audio edit (re-lip-sync)

Use only for explicitly requested audio edits, with exact-operation support
verified independently. A visual edit or finalization does not select this route.

Change only the spoken language and the lip movement, keeping the character,
environment, framing, lighting, and timing identical. Field-tested template:

```text
[Edit Goal]
Edit @Video 1. Change the presenter's spoken language from <source> to natural
<target>, keeping the dialogue content and speaking times, and re-sync the lip
movement to the new <target> words.

[Source Video Role]
@Video 1 is the sole editing master. It defines the presenter, his appearance,
the background, the framing, the lighting, and the event order.

[Edit Scope]
Change only the spoken language and the lip movement to match it. Do not modify
the presenter's appearance, the background, the lighting, the camera framing, or
the timing. Exactly one presenter remains in frame — never a second or
duplicated copy.

[Content to Preserve]
Keep the presenter's face, appearance, the background, the lighting, the camera
framing, and the speaking times from @Video 1. Real human skin with pores and
catchlights — never waxy, smoothed, or warped. The presenter's facial expression,
gaze, and gestures remain exactly as in @Video 1; only the mouth and lips
re-animate to the new words.
```

Contract and notes:

- **Same content.** The target `{}` line is the source line translated — no
  paraphrasing, no added or omitted words. State it with language reinforcement
  and delivery style: `now in natural <regional variety>, with the same
  <delivery> as @Video 1: {<line>}`.
- **Source-side reinforcement.** The BEFORE T2V clip needs a `Dialogue language:`
  line (`natural, conversational American English` / `Mandarin Chinese` /
  `Japanese`) plus its `{}` line. English, Chinese, and Japanese are all
  natively supported by Seedance 2.5.
- **CJK punctuation.** In Japanese dialogue use `……` (ideographic ellipsis) or a
  comma, not the em dash `——`.
- **Visuals must not change.** If the AFTER drifts in face, background, or
  framing, tighten the `[Edit Scope]` / `[Content to Preserve]` locks rather
  than piling on negative constraints.

### Combining dialogue rewrite + emotion + camera (director's retake)

A superset of the mouth-only swap: when the user also wants the performance and
the camera re-staged, the edit intentionally changes three things and preserves
only identity, environment, and runtime:

- `[Edit Goal]` rewrites the dialogue and changes the delivery/emotion and the
  camera movement; `[Content to Preserve]` locks the face/clothes/room/lighting
  (face protection + grounding) and `[Edit Scope]` carries the "exactly one
  <subject>" guard.
- New script in `{}` with delivery style; lips sync the NEW words; emotion is
  externalised as posture/gesture/jaw/eyes, not bare labels.
- Camera: preserve compatible requested paths and ordered phases, with subject
  and endpoints; add timing only where needed and expand orbit through visible
  direction and parallax.

Earlier instability is scoped to its inspected model, operation and take;
three moves alone are not a defect or a family cap. Clarify simultaneous
contradictions without silently dropping requested choreography.

### Evidence-scoped technical conform

Conform is not a grade or permission to restyle protected footage. Before
proposing a conversion, inspect the actual stream's dimensions, frame timestamps,
range, primaries, transfer, matrix and pixel format, plus intended delivery.
Record model, operation and measured source provenance separately from requested
settings. A resolution or model name alone does not establish color encoding.

For a measured limited-range BT.709 SDR stream with BT.709 primaries, transfer
and matrix and a compatible 8-bit YUV pixel format, a delivery recipe may
preserve that interpretation and tag matching output. That recipe applies only
when all measured fields and destination requirements match. HDR transfer,
full range or a different matrix requires a separately supported conversion,
not copied SDR tags. Unknown fields remain unresolved; conflicting container,
bitstream or decoder reports require clarification before conversion. Merely
relabeling tags does not convert pixel values. Preserve original media and sound;
derive a separate copy only with authorization and verify timing, decoded
picture and audio after conform.

### Routing vs overlay dubbing

Two different techniques both change language — pick by whether the lips are
visible:

| Technique | Where | Result |
|---|---|---|
| Re-voice + **re-render lips** | [vfx-edit](vfx-edit.md) (2.5 audio edit, this section) | Video re-rendered; mouth re-animated to the new language. Use when the mouth is visible and lip-sync matters. |
| Voice-clone + **overlay audio** | a separate Seed Audio 1.0 TA2A step the user runs; `seed-audio-prompt` writes its prompt | Video frames untouched; cloned audio laid on top. Use when lips are off-screen or not the focus. |

### Content-safety note (output copyright rejections)

An output rejection such as
`OutputVideoSensitiveContentDetected.PolicyViolation` is evidence to diagnose,
not proof of a false positive or of a particular cause. Record the reported
code, request or task identifier, flagged inputs when supplied, and what is
actually known. Do not label a generic scene unsafe solely because it was
rejected, and do not promise that softened wording will pass.

Check the requested content and selected references. A board
may carry unintended lettering, composition or a sketch style; inspect its
role rather than assuming that every board is forbidden or that removing it
fixes a rejection. Correct a legitimate issue with one recorded change while
preserving the approved edit scope. When the reason remains unclear, retain
it as unresolved and use the provider's support or appeal path. Do not disguise
content, switch routes to evade the check, or retry automatically.

This clarification is adapted from [upstream PR #40](https://github.com/byteplus-sa/ark-director/pull/40)
and [the pinned edit reference](https://github.com/byteplus-sa/ark-director/blob/0539a2e3/.agents/skills/seedance-vfx-prompt/references/seedance-25-edit.md).
It reports no new local provider test.
