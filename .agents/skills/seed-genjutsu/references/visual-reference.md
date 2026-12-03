# Visual Reference Preparation

Prompt-only details for [restyle](restyle.md) and
[motion-recast](motion-recast.md). The [entrypoint](../SKILL.md) owns scope
and caller boundaries. Compose an actual-frame-based Seedream still prompt
and a dependent Seedance prompt. This is a visual hypothesis, not evidence
of improved fidelity or live model support.

## Policy

Restyle and motion-recast use an **absent choice as default-on**
(`scene_image_enabled: true`). This is a **workflow choice, not an API field**
or preference-schema change. **Explicit off, words-only and
no-image-generation win** over defaults and conflicting brief preferences.
Prompt-only or "do not submit" means author the enabled package without
execution; it is not itself an instruction to omit the image prompt.
No supplied image is **not an opt-out**. Otherwise preserve the active brief's
confirmed boolean; invalid, null or ambiguous choices stay pending and need
clarification rather than coercion.

**Default-on is not authorization.** Missing permission for an image submit
leaves enabled execution pending; no generic video request, creative approval
or connected tool confirms it. Analysis-only stops at observations.
Explicit off returns the direct mode's video prompt without the still stage
or generated-scene slot. Supplied references retain their selected roles.

Character swaps retain [scene-image.md](scene-image.md), including its
identity-first image order and reserved downstream scene Image2.
Outfit, product, prop and location swaps and VFX remain unchanged.
Do not apply this frame-first recipe to those classes.

## Ordered Inputs

Keep the stages separate; image numbers are stage-local:

| Image-Stage Binding | Input | Role |
| --- | --- | --- |
| Image1 | Actual unmodified full source frame | Source camera, framing, staging, pose intent, contacts and occlusions; restyle content or motion-recast donor staging only |
| Image2+ | Optional supplied references in their selected order | Explicit style, identity or scene roles, each with use/ignore attributes |

Choose a representative frame where the relevant subjects and contacts are
readable, not necessarily the first frame. The caller owns extraction.
Retain the original and decoded full frame: no crop, repaint, retouch,
composite or reframe. Lossless full-frame decoding is eligible; record
orientation without silently altering geometry. Board-origin panels, grids,
crops, animatics and control boards are forbidden conditioning inputs even
if approved or labels are hidden.

Carry `source_sha256`, `frame_sha256`, measured timestamp, decoded
`frame_index`, PTS, `time_base`, dimensions and decoding/extraction/orientation
provenance when available. A requested seek or rounded label is not a measured
timestamp. Missing lineage is pending and not invented; contradictory lineage
cannot establish frame eligibility. Writing can continue provisionally.

| Video-Stage Binding | Input | Role |
| --- | --- | --- |
| @Video1 | Original unchanged source video | Motion, camera, cuts, timing and mode-specific source locks |
| @Image1..N | Supplied selected references, same order | Their explicit style, identity and scene roles |
| @ImageN+1 | Generated selected full-scene still | Scene appearance only |

With **no supplied references**, the generated selected still is **@Image1**,
alongside original @Video1. The raw frame is **not automatically included
downstream**; it is not the selected scene asset. Do not reserve downstream
Image2 or put the generated still before supplied refs in these two modes.
Do not fabricate a path, hash, reference image or selection for pending slots.

## Authority And Mapping

The original @Video1 controls motion, camera, cuts and timing throughout.
Preserve fractional spans, playback speed and independent audio tails.

- **Restyle:** keep the same people, place, layout, identity cues, props and
  performance. Only the medium changes across all surfaces. Style references
  supply medium, palette, line, texture and light quality, **not their subjects
  or layout**. Identity refs support the same mapped source identity, not
  recasting. Scene refs describe how the same place is rendered, not a new
  world or object inventory.
- **Motion-recast:** every visible source subject needs an explicit
  disposition with a unique observable descriptor, named target or removal/
  background-extra decision, and per-cut presence. Map each target reference
  or approved target description to its donor; group views of the same target
  without reordering refs. Resolve ambiguous crossings, counts, contact
  partners and world replacement before calling the package executable.
  Exclude donor identities, wardrobe and world where replaced; retain only
  expressly approved source-content exceptions. A style-only image is never
  a target character or location by implication.
- **Target anatomy and wardrobe win over donor** proportions, silhouette and
  outfit unless the brief explicitly locks a named source garment. Identity
  and target anatomy still win. Adapt pose intent to the target build using
  actual contact anchors and occlusions. Use uniform overall scale at the
  source's apparent camera distance; no showcase zoom, limb stretching,
  silhouette fitting or invented foot coordinates. Joints and outline may
  differ while physical contacts, depth and motion paths stay coherent.
  Surface incompatible anatomy/contact locks rather than deforming subjects.
- Use the **approved brief** to define the look with **no references**;
  no new sheets or invented images are prerequisites. An unclear target or
  canonical input stays pending: **no guessing** identities, designs, wardrobe,
  locations or source facts. Ask for the missing decision or evidence.

The generated still is **not** a `first_frame`, editing master, mask or motion
authority. It cannot replace the original video, freeze the performance,
impose a static camera or override target/source locks. Incidental still
artifacts have no authority.

## Both-Stage Capability Gate

Pin the intended still stage to **Seedream 5.5**
`dola-seedream-5-5-261028`. Preserve an explicit image pin and surface any
conflict for resolution; do not rewrite it silently. Video pins are preserved,
including historical task provenance. Neither a model family nor discovery
alone proves compatible support or account availability.

The caller checks **both full simultaneous combinations before any dependent
generation**, not just individual roles. Bind evidence to exact model,
operation, provider, transport, tool schema revision and validity for each:

- Image stage: **1 + N images**, actual full frame first and every supplied
  role reference next, yielding one full-scene still. With no refs, verify
  the frame-only combination. Verify reference-led synthesis, accepted roles,
  formats, dimensions and parameters, not a mask edit or first-input editing
  base that changes the intended authority/order.
- Video stage: **original video plus N + 1 images**, supplied refs followed
  by the selected generated still, including all extra selected views. With
  no refs, verify video plus one scene image. Check roles, per-modality and
  aggregate counts, source duration/ratio, supported input representations,
  source-audio intent and conditional controls together.

Individually supported inputs are **not proof of combined support**. Prefer
one opaque full-scene still at source ratio and supported 2K-scale dimensions;
verify actual dimensions. Keep candidate settings separate from prompts,
using only evidenced exposed destination fields, not assumed flags.
Verify native Draft and promotion independently under the selected mode's
preview evidence; do not infer native support or force unsupported 480p.

Unknown, unsupported or unavailable stages stay **pending**; no downgrade,
implicit off, omitted ref, silent route substitution or skip to direct video.
Missing frame, model availability, full-combination evidence or submit
permission stays pending too. Offer alternatives only for explicit resolution.
No paid probes, ACR/KYC or account-access prechecks are introduced.

## Still Prompt

Model and settings remain outside the exact paste-ready block. Fill only
approved or inspected facts; retain PENDING markers for unresolved facts.
Replace the mode-specific paragraph with the selected mode's facts:

```text
Generate exactly one full-scene still for <restyle or motion-recast>.
Image1 is the actual unmodified source frame at <measured timestamp or PENDING>
from <source lineage or PENDING>. Use its camera, framing, staging, pose intent,
physical contacts, occlusions and depth ordering.
Image2+ are optional supplied references with these roles:
<each actual image binding: use attributes; ignore subjects/layout/background
or other attributes outside that role>. Do not invent missing images.

Restyle: redraw the same people, place, layout, props and identity cues in
<approved medium>. Apply the medium to every relevant surface.
Style references supply style only, never their subjects or layout.
Same-identity anchors and same-place scene refs cannot recast or relocate.

Motion-recast: apply <explicit per-subject mapping and world dispositions>.
Replace donor identity, clothing and world only as mapped.
Target anatomy and wardrobe win over donor silhouette and outfit except
<explicit named garment locks, if any>. Adapt pose to the target build at
the source camera distance with uniform overall scale and coherent contacts.
Do not stretch limbs, invent contact coordinates or add unmapped people.

With no references, use <approved brief's look, target design and world>.
Preserve <mode-specific source locks, contacts, count and occlusions>.
Return one full-scene image, not a board, collage, cutout or motion control.
```

Restyle retains only the restyle paragraph; motion-recast retains only its
mapped replacement paragraph. No speculative target descriptions or extra
optional images are added to make unresolved inputs appear complete.

## Video Prompt And Handoff

Return **two prompt blocks in chat** with **separate ordered inputs** and
candidate settings for each. The scene remains `PENDING selected scene still`
until caller-owned inspection and selection, or evidenced matching reuse.
Both-stage capability gaps and dependencies are explicit; provisional text
is not an executable payload. The video block extends the mode's grammar:

```text
<Restyle goal and source-content locks OR motion-recast goal and explicit
per-subject/prop/world mapping, using the actual downstream image numbers.>
@Video1 is the original source and controls motion, camera, cuts and timing.
@Image1..N are supplied selected references in their original order:
<each binding's explicit role and use/ignore attributes>.
@ImageN+1 is scene appearance only: PENDING selected scene still.
With no supplied references, that scene slot is @Image1.
The still cannot freeze motion or override the original video or named locks.
Never use it as first_frame, editing master, mask or motion control.
<Approved style, count/contact/occlusion guards and original sound intent.>
```

Replace N with the actual count, omit nonexistent ref lines and write one
concrete scene binding. This is not the character-swap reserved Image2 recipe.
The actual image-stage frame Image1 remains distinct from downstream @Image1.

The caller owns actual extraction, uploads, submits and QA, including video
inspection and still selection. The caller shows the **exact prompt** and
**confirms each submit**, including still, video, retries and promotion,
byte-identical to the displayed prompt and ordered inputs.
No runtime, catalog, task state or manual-review invocation belongs here.
No submissions, processing, task management, registration or saved records
are performed. Keep chat-first delivery; **save only on request**.
Manual review remains explicitly user-invoked, not a pipeline dependency.
Keep original audio unchanged under the brief; no automatic extraction,
mute, mux, padding, retiming, bed or sound repair is added.

## Selection And Invalidation

**Provider success is not selection.** A failed or unselected still leaves
video use pending. Caller QA checks the actual image against the frame,
brief and role refs for whole-frame medium coverage, same content/place/layout
for restyle, mapped target identity/anatomy/garment layers and replacement world
for motion-recast, count, scale, camera distance, contacts, occlusions, lighting
and reference leakage. Video QA checks continuous motion/camera/cuts/timing,
crossing identity and wardrobe stability, source locks and actual sound.
Sparse frames or decode checks do not prove continuous quality or listening.

**Reuse a matching selected still**, not a filename or old provider success,
when these dependencies and supplied evidence match:

- Mode, source hash, full-frame hash, measured timestamp and available lineage.
- Approved brief, mapping/dispositions, clothing locks, roles and ordered
  references with their content hashes and selections.
- Exact still prompt, parameters, model pin, operation, provider, transport,
  schema revision and current capability evidence.
- Current output hash and selection evidence, including actual inspection.

Recheck both current full-stage combinations and downstream exact model/
operation bindings before reuse. Missing or stale evidence stays pending;
do not fabricate hashes or require files/state merely to write prompts.
Show the frozen still block as provenance when reusing; do not request
redundant generation or invent a new candidate.

Dependency changes require a **new video Draft**, not promotion of an old
creative binding: mode, source/frame/timestamp, brief, mapping, roles/ref order
or hashes, prompt, parameters, models/operation/transport/schema/evidence,
selected still hash or selection changes. Rebuild the current handoff and
reselect or regenerate the still only when its own dependencies changed,
with separate opt-in. For evidenced non-native operations, use their separately
confirmed fresh preview/final policy instead of fabricating Draft controls.
Retain all historical requests, task identities, hashes, selections, outputs
and original assets unchanged. The caller reconciles supplied evidence;
no mandatory production state, task lifecycle or review schema is introduced.
