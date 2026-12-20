# Seedance Restyle

Mode within Seed Genjutsu. The [entrypoint](../SKILL.md) owns scope.
Return the package in chat; save only
on request. Manual review is user-invoked only. The caller owns any authorized
execution, preview, selection and promotion; this mode only describes handoff
constraints and never processes media or manages tasks.

Restyle redraws every frame in a new medium. The same people do the same things
in the same place with the same camera; only the way the world is rendered
changes.

Restyle uses the default-on [visual-reference handoff](visual-reference.md):
actual full source frame as image-stage Image1, optional supplied role refs
as Image2+, and a selected Seedream 5.5 still for the dependent video.
An absent `scene_image_enabled` means true; no supplied image is not opt-out.
Explicit off, words-only or no-image-generation wins. Return both prompts
with a pending scene slot, not a generated or approved asset.

## Boundary

| Need | Mode | What survives from the source |
| --- | --- | --- |
| Same shot in a new visual medium | this mode | Content, layout, identity cues, motion, camera, cuts, timing |
| New cast or world doing the same performance | [motion-recast](motion-recast.md) | Motion, camera and timing only |
| One element replaced | [object-swap](object-swap.md) | Every pixel outside the element |
| Grade, relight, weather or effects on the original look | [vfx-edit](vfx-edit.md) | The photographed medium |

When the style should also change who appears (for example, the restyled
figures should not depict the source people), map them to new characters: that
is a Motion Transfer.

## Input and output contract

Input:

- A source clip inspected per the
  [video-to-video inputs contract](../../../contracts/video-to-video-inputs.md).
- Original picture and sound retained unchanged.
- One approved style description, a selected catalog ID from the
  [style catalog](style-catalog.md), or optional supplied style references.
- Actual full source frame and available measured lineage for the enabled
  still stage; missing frame/evidence stays pending without blocking writing.
- Optional identity anchors: verified identity views of recurring
  characters, designed in the target style.
- Sound intent: unchanged native sound, exact source/master, silence or a scoped edit.

Output: two prompt blocks in chat when enabled, with separate ordered inputs,
pending selected scene still, content inventory, style block, separate candidate
settings, sound intent and selected preview evidence. Supplied refs remain
downstream Image1..N; generated still is ImageN+1, or Image1 with no refs.
Explicit off returns only the direct video package without a scene dependency.

## Hard rules

1. **The performance stays; the medium changes.** Keep the subject count, their
   screen positions, actions, props, the furniture they use and identity cues
   (hair shape, wardrobe colours, silhouettes). The background keeps its place;
   supplied scene refs are optional role aids (rule 9). Read
   [restyle grammar](restyle-grammar.md).
2. **One style per take, applied to everything.** People, props, set, sky and
   effects share one medium lock. Blends happen only on request.
3. **A style reference supplies style only**: medium, palette, line, texture
   and light quality. Never its subjects, layout or characters.
4. **No studio, artist or franchise names**, and no frames from copyrighted
   productions as style references. Copyright IP enters only as an asset the
   user is authorized to use.
5. **Map selected references to their roles.** Use a portrait or clip directly in its supported role. In the prompt, identify each by binding position.
6. **Preserve audio.** Bind the compatible original source as `@Video 1`.
   Native audio may remain unchanged; no mute/extract/mux pass is required.
   Verify exact operation support for source-audio preservation or generation.
   Any required preparation needs independently verified constraints and
   explicit authorization for a separate copy.
7. **No baked text.** Source signage becomes abstract shapes in the style;
   captions and copy are added in post.
8. **Test ladder**: apply [Preview evidence](#preview-evidence) to the selected
   exact operation for an agreed hardest-beat probe and the full clip. A probe
   is optional and cannot approve the full clip or supply its final lineage.
9. **Keep the same place.** A restyle changes how the background looks, never
   where the scene is: a city street stays a city street, with the same kind of
   buildings, furniture and plants. Never name a different location unless the
   user asks for one. If the current output leaves unwanted photographic
   surfaces, or the user requests an environment reference, offer an approved
   scene reference of that same place in the target medium (see Environment image).
   The default generated full-scene still already depicts people and place;
   it is not an empty-set location replacement.
10. **Source timing.** Preserve the exact source span, frame timestamps, cuts
    and playback speed. Do not trim, pad or retime to an assumed 8n+1 frame
    count or whole-second duration. Adapt a separate copy only to a verified
    destination requirement, with the user's agreement and the timing change
    recorded. Keep the original video and audio untouched.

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

## Routes

Route support and restyle quality are separate checks. Verify the selected
model, operation, image roles, resolution and timing constraints in the current
destination UI or documentation. Do not generalize success or failure from one
source, medium or resolution to another. An authorized probe uses only the
selected operation's evidenced preview controls, not defaults from linked
worked examples. It can test the current source but is not proof that other
styles or final-resolution output will behave identically.

**Explicit no-image-generation, words-only or off** selects the direct
whole-frame restyle without promising coverage. No supplied image does not
select that path: use the approved brief and actual frame for the default
still stage. Missing capability or submit permission stays pending, not off.
If a supplied result is only partly restyled, offer a focused medium-lock
revision or another verified route for explicit resolution. Never change the
location or scope to work around a coverage failure.

These are parameter-block values for the destination UI, never prompt text:

- **Route A (default when supported): full-frame edit.**
  `omni_reference_task_type: edit`, `@Video 1` as editing master.
  Omit ratio and duration only when the destination locks them to the source.
  Use exact source timing and the enabled scene binding when supported.
- **Route B (alternative): reference.** `auto`, or `reference` when the
  destination UI lists it, with `@Video 1` as the authority for motion, timing
  and camera, with the source content inventory and enabled scene binding.
  Set ratio and duration from the source only as the destination
  supports them. If exact timing is unsupported, disclose the mismatch rather
  than rounding or promising this route fixes it. Consider this route when a
  current Route A result fails the requested coverage or timing.

For either route, bind `@Video 1` only in a representation accepted by the
selected operation. Keep supplied refs in their selected order, then append the
generated selected scene still under [visual-reference.md](visual-reference.md).
With no supplied refs, the still is @Image1. Do not automatically bind the raw
source frame downstream. In explicit-off packages, number only supplied
selected refs; no generated slot. Count every image and verify both complete
combinations before dependent generation; `watermark: false` only when supported.
Confirm the model ID and the accepted parameters in the destination UI or the
current documentation before finalizing the parameter block.
Treat linked preparation recipes as conditional on these timing checks, not
as permission to trim the source by default.

### Environment image

This is an optional supplied scene-role aid, not the default full-scene still.
Offer one when the current input or an observed coverage failure warrants it,
or the user selects it. Describe the source's own place in the target medium
(building style, furniture, plants and light). Use a text-to-image empty-set
prompt or a source-derived image edit as appropriate to the available approved
inputs and supported image mode. Neither method guarantees full coverage.
Check the resulting image for the target medium on every relevant surface,
source-matching geometry and absence of stray objects. Bind only an approved
image, with an Environment Reference Role naming what to use and ignore.
The source retains layout authority; disclose any geometry mismatch before use.

## Procedure

1. **Route check.** The request changes the look, not the cast or one element.
2. **Source intake.** Inspect the source and preserve original
   picture and sound. Propose a trim only for a requested span or
   a verified destination constraint, with the user's agreement.
3. **Content inventory.** List subjects with observable descriptors, key
   props, set layout, cuts, fast-motion windows and on-screen text.
4. **Style and visual preparation.** Use the approved brief or supplied
   role refs; confirm cadence intent for stop-motion. Resolve the effective
   scene-image choice and compose the enabled actual-frame-based still prompt
   per [visual-reference.md](visual-reference.md). Check both full input
   combinations before dependent generation; missing facts remain pending.
5. **Anchors.** Bind supplied selected views in a supported role when needed.
   Missing imagery does not require new sheets. If new medium-matched sheets
   are requested, describe that separate capability for the caller.
6. **Prompt.** Assemble the route template in
   [restyle grammar](restyle-grammar.md).
7. **Deliver** both enabled prompts, separate ordered inputs and candidate
   settings, pending selected still, inventory, sound intent and preview
   evidence in chat. Caller owns extraction, uploads, submits and QA; show
   exact prompts and confirm each submit. Explicit off omits the still stage.
8. **Acceptance checks.** When the user shares or describes the output, run
   [restyle checks](restyle-qa.md), including actual listening.
   Missing evidence remains unresolved; checks do not authorize audio repair.

Medium recipes in `seedance-animation-styles` and look presets in
[motion-recast](motion-recast.md) share vocabulary with this catalog; Seedream sheet and
environment prompts follow `seedream-character-sheet` and
`seedream-location-asset`. These are composition hints; this mode does not load
sibling skills.

## Prompt-only boundary and failure behavior

This mode writes prompts only. It returns a paste-ready prompt package for
Lumina or another Seed-model UI and never generates, uploads, registers assets,
submits, polls or deletes anything, and never trims, separates or muxes media.
An unverified input role or an unapproved style reference stays an
open item. A provider rejection the user reports follows the rejection rule in
the
[video-to-video inputs contract](../../../contracts/video-to-video-inputs.md#provider-rejections).

## Checklist

- [ ] Request changes the medium, not the cast or one element; other requests
      routed elsewhere
- [ ] Source inspected
- [ ] Compatible original source bound as `@Video 1`; audio retained unchanged
- [ ] Content inventory covers every subject, key prop, cut and text surface
- [ ] Same people/place/layout preserved; supplied scene refs do not relocate
- [ ] Effective default-on/off choice stated; enabled actual frame and role
      inputs, Seedream 5.5 pin and both full-stage combinations checked or pending
- [ ] Scene appearance-only slot follows supplied refs; selected still reuse
      matches mode/source/frame/brief/roles/refs/prompt/params/model/evidence/hash;
      changed dependencies need a new video Draft, never changed-input promotion
- [ ] Exact source timing preserved; any adaptation tied to a verified
      destination requirement, agreed and recorded on a separate copy
- [ ] One style with a medium lock that names people, props, set and effects
- [ ] Style image role limited to medium, palette, line, texture and light
- [ ] No studio, artist or franchise names
- [ ] Source and target bindings are supported; anchors match the target medium
- [ ] Stop-motion cadence note present when the style steps motion
- [ ] Source text disposition stated; no new copy requested
- [ ] Route and supported ladder rung stated; current case verified without
      treating a probe as a guarantee for other inputs or resolutions
- [ ] Sound intent and capability checked; any audio change explicitly authorized
