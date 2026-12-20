# Seedance Object Swap

Mode within Seed Genjutsu. The [entrypoint](../SKILL.md) owns scope.
Return the package in chat; save only
on request. Manual review is user-invoked only. The caller owns any authorized
execution, preview, selection and promotion; this mode only describes handoff
constraints and never processes media or manages tasks.

Object Swap changes **one named element** in existing footage and keeps the
rest of the shot as filmed. `@Video 1` is the sole editing master; one or more
reference images define only the target's appearance.

For character-class swaps only, default to `scene_image_enabled: true` as a
workflow choice, never an API field. Follow the same-bundle
[scene-image guide](scene-image.md): compose a Seedream 5.5 still prompt and
dependent video prompt in chat, with a pending scene slot. Explicit off wins
and uses direct character views. Missing frame, image permission, exact-model
availability or full-combination support stays unresolved, not an implicit off
or model downgrade. All other classes and modes remain unchanged.

## Boundary

| Need | Mode | What survives from the source |
| --- | --- | --- |
| Replace one character, outfit, product, prop, object or the location | this mode | Every pixel outside the swapped element |
| New cast and world doing the same performance | [motion-recast](motion-recast.md) | Motion, camera and timing only |
| Same shot redrawn in a new visual medium | [restyle](restyle.md) | Content, layout, motion and camera; the look changes |
| Added creature, effect, weather, relight, or a background rebuild that relights the subjects | [vfx-edit](vfx-edit.md) | Everything except the edit |

Swap one element class per request. Two unrelated changes run as two sequential
swaps, with the user judging the first result before the second prompt. When
most of the frame changes, the job is a Motion Transfer.

## Swap classes

| Class | Target reference | Typical scope |
| --- | --- | --- |
| Character | Verified identity views | One person replaced; others kept |
| Outfit | Garment photo on a person or mannequin, packshot or flat-lay | One garment on one person |
| Product | Official or authorized packshot | One product, including grip and labels |
| Prop or object | Prop sheet view | One object, including its path and contacts |
| Location | Location sheet or plate | Environment behind kept subjects |

## Input and output contract

Input:

- A source clip inspected per the
  [video-to-video inputs contract](../../../contracts/video-to-video-inputs.md):
  duration, frame rate, ratio, audio streams, and cuts.
- Original picture and sound retained unchanged under the same contract.
- One approved target element. A character target uses the reference role in rule 2; a real brand or labeled product uses the official or
  authorized asset per
  [element identification](../../../contracts/element-identification.md).
- Sound intent: unchanged native sound, exact source/master, silence or a scoped edit.

Output: a swap prompt package delivered in chat, with ordered
`@Video 1`/`@Image N` bindings and roles, the five-part contract facts,
contact windows, the prompt, the parameter block, the sound intent, and
the test-ladder rung. Enabled character swaps return two prompt stages with
image-stage Image1 identity and Image2 actual source frame; downstream @Image1
identity and @Image2 pending selected scene appearance. Preserve available
timestamp and lineage; missing facts are provisional, not fabricated.

## Hard rules

1. **State the five-part contract**: identification, object count, Timeline
   Inheritance, residual-original guard and preservation. Read
   [swap contract](swap-contract.md).
2. **Map selected references to their roles.** Use a portrait or clip directly in its supported role. In the prompt, identify each by binding position.
3. **Preserve audio.** Bind the compatible original source as `@Video 1`.
   Native audio may remain unchanged; no mute/extract/mux pass is required.
   Verify exact operation support for source-audio preservation or generation.
   Any required preparation needs independently verified constraints and
   explicit authorization for a separate copy, not a preset assumption.
4. **Reference budget**: 1–5 target images, one view per image, no collage.
   Several views of one target state that the output contains only one.
   For enabled character swaps reserve downstream `@Image2` for the scene
   and place additional target views at `@Image3` onward. Count the scene plus
   all selected views in the full simultaneous video/image combination before
   dependent assets; use that route's verified limits, not a blind five-image
   assumption. Other classes and explicit-off reference recipes stay unchanged.
5. **No baked text.** A label printed on a product is part of the product;
   captions, taglines, CTAs and end cards are added in post.
6. **Test ladder**: apply [Preview evidence](#preview-evidence) to the selected
   exact operation for an agreed contact-window probe and the full clip. A probe
   is optional and cannot approve the full clip or supply its final lineage.

## Preview evidence

Preserve the selected exact model and operation. Previously covered exact standard
Seedance 2.5 and access-confirmed Premium bindings require explicit
`resolution: "480p"` and boolean `draft: true` for every new generation,
including tests, edits, extensions, opt-in probes and creative retries, in
default and strict review. Missing legacy Draft controls are a capability
mismatch, not permission to drop `draft` or substitute ordinary 480p.

Other exact bindings use a verified operation profile independently bound to
provider, transport, tool schema revision and validity. Native preview uses
evidenced native controls; promotion support is a separate check. Do not inherit
480p or boolean Draft. When verified policy allows delivery without a preview
and the caller has confirmed a direct final, prepare only that take. Omit
Draft controls on ordinary requests. For a required or requested preview,
use its evidenced settings, for example ordinary 720p even when 480p is also
supported. Such a preview is paid and non-promotable. Never infer support
from a family substring.

Native promotion requires the exact selected successful native task, unchanged
creative inputs and reference hashes, matching valid model/operation/profile/transport,
supported promotion controls such as `draft_task_id`, and final inspection.
Failed, unselected or mismatched tasks cannot be promoted. Ordinary task IDs
cannot be promoted. If policy requires a preview, an inspected, selected
successful ordinary preview precedes a
separately confirmed fresh final with unchanged creative inputs, supported output
settings and its own final inspection.
Missing, malformed, expired, wrong-destination or unknown evidence leaves
execution unresolved, not prompt-only creative writing.

Keep per-submit confirmation and selection separate; no automatic review.
Prompt-only authoring does not authorize generation. Preserve historical task
identity and selection records; relabeling cannot make an ordinary task native.
The caller owns execution under [Generation transport](../../../contracts/generation-transport.md).

## Route and parameters

Seedance 2.5 edit. These are parameter-block values for the destination UI,
never prompt text:

- `videos`: the compatible original source as `@Video 1`, first in order, using the verified source
  representation for this destination and each person in the footage.
- `images`: target views as `reference_image`, in binding order.
  Enabled character swaps use identity `@Image1`, selected scene `@Image2`
  for scene appearance only, then additional views at `@Image3` onward.
  The generated still is never `first_frame`, a mask or editing master.
  Verify the total image count and original video together; a pending scene
  slot cannot be submitted. `scene_image_enabled` is not sent to the provider.
- `omni_reference_task_type`: `edit` when supported, not an assumed
  `edit_video` alias. Verify the current model and destination's accepted
  operation; test the current target class, contacts and camera motion without
  extrapolating success from another clip.
- Omit `ratio` and `duration` only when the destination locks them to the
  source. Preserve the exact source span, frame timestamps, cuts and playback
  speed. Do not trim, pad or retime to an assumed 8n+1 frame count or
  whole-second duration. Adapt a separate copy only to a verified destination
  requirement, with the user's agreement and the timing change recorded.
  Preserve the original video and audio.
- Audio controls follow sound intent and verified support. `watermark: false`
  when supported; preview resolution
  and native controls follow the selected operation's evidence above. Record
  delivery resolution separately.

Confirm the model ID and the accepted parameters in the destination UI or the
current documentation before finalizing the parameter block.
An authorized probe uses only the selected operation's evidenced preview controls,
not defaults from linked worked examples. It does not guarantee
final-resolution quality or timing. Treat linked
preparation recipes as conditional on these checks, not default trim instructions.

## Procedure

1. **Route check.** One element class changes; everything else is kept.
2. **Source intake.** Inspect the source and preserve original
   picture and sound ([video-to-video inputs](../../../contracts/video-to-video-inputs.md)).
   Propose trimming only for a requested span or verified destination constraint,
   with the user's agreement.
3. **Facts.** Inspect the source and note descriptors, counts and contact
   windows. Uncertain facts stay open questions.
4. **Target.** Confirm the selected element. For a character, resolve the
   effective scene-image choice. If enabled, follow [scene-image](scene-image.md)
   for ordered still inputs, anatomy/clothing precedence and the pending scene
   dependency. Otherwise bind direct views in supported roles.
5. **Prompt.** Fill the class template in
   [swap templates](swap-templates.md).
6. **Deliver.** Deliver bindings, facts, prompt, parameter block, audio route
   and rung in chat. Enabled character swaps include both prompts, the exact
   image pin and selected video model, unresolved settings and reuse or
   invalidation guidance. The caller verifies both stages and handles separate
   per-submit opt-in; neither default-on nor creative selection authorizes media.
7. **Acceptance checks.** When the user shares or describes the output,
   apply [swap checks](swap-qa.md), including actual listening.
   Missing evidence remains unresolved; checks do not authorize audio repair.

The canonical 2.5 edit blocks and face-protection lines come from
`seedance-prompt` and [vfx-edit](vfx-edit.md). These are composition hints;
this mode does not load sibling skills.

## Prompt-only boundary and failure behavior

This mode writes prompts only. It returns a paste-ready prompt package for
Lumina or another Seed-model UI and never generates, uploads, registers assets,
submits, polls or deletes anything, and never trims, separates or muxes media.
Missing target references or open contact-window questions
remain open items in the package.

A provider rejection the user reports follows the rejection rule in the
[video-to-video inputs contract](../../../contracts/video-to-video-inputs.md#provider-rejections).
When a take fails the checks, note the locked decisions, the one requested
delta and the observed failure, then change only one of wording, reference or
route per retry.

## Checklist

- [ ] One element class changes; recast and restyle requests routed elsewhere
- [ ] Source inspected
- [ ] Compatible original source bound as `@Video 1`; audio retained unchanged
- [ ] Exact source timing preserved; any adaptation tied to a verified
      destination requirement, agreed and recorded on a separate copy
- [ ] Original identified by observable descriptors and first appearance
- [ ] Object count stated for the whole video and per cut when it changes
- [ ] Timeline Inheritance clause present
- [ ] Residual-original guard phrased positively
- [ ] Contact and occlusion windows listed with approximate times
- [ ] Preservation list names faces, accessories, hands, camera and lighting
- [ ] Source and target references use supported roles
- [ ] Target reference states what to ignore in the image
- [ ] Character scene-image choice resolved; explicit off wins
- [ ] Enabled character handoff has both prompts and a pending scene slot
- [ ] Scene plus all additional views counted with the original video;
      `@Image2` reserved for selected scene appearance, not an identity view
- [ ] Preferred target views are individual images; exact limits verified
- [ ] Sound intent and capability checked; any audio change explicitly authorized
- [ ] Ladder rung stated
