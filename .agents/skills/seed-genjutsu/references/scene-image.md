# Character Scene Image

Prompt-only details for [object-swap](object-swap.md). The
[entrypoint](../SKILL.md) owns scope and caller boundaries. Compose a still
placing the target in an actual source frame and a dependent video prompt.
This is a visual hypothesis, not evidence of improved fidelity.

## Policy

Apply to **character-class object swaps only**. An absent choice means
**default-on** (`scene_image_enabled: true`). Record the effective boolean as a
**workflow choice**, not a preference-schema addition or **API field**.
Explicit user off wins over the default and conflicting brief preferences;
otherwise retain the active brief's confirmed choice. Invalid or ambiguous
values stay unresolved, not silently coerced.
Outfit, product, prop/object and location swaps and vfx-edit remain unchanged.
Motion-recast and restyle use [visual-reference.md](visual-reference.md),
not this character recipe or its binding order. Clarify an out-of-scope
scene-image request without applying this character recipe.

**Default-on is not authorization.** Return two prompts in chat, not an extra
generation. No image-generation permission leaves enabled execution unresolved;
it does not select off. Connected tools, creative approval or a generic video
request do not themselves satisfy the caller's per-submit opt-in. Necessary
preparation may be part of an authorized character transformation, but the
caller still shows each exact prompt and confirms each submit under the existing
transport contract. Explicit off returns the direct character
reference recipe without the still stage. Analysis-only stops at observations.

## Inputs And Lineage

Keep image-stage order fixed:

| Binding | Input | Authority |
| --- | --- | --- |
| Image1 | Selected individual character view | Identity, hair, body proportions, clothing and accessories |
| Image2 | Actual unmodified source frame from the original video | Camera, framing, placement, pose, contacts, occlusions, environment and lighting |

Use one clean individual view, not a multi-view sheet. A face-only view with
unknown build or wardrobe leaves those facts unresolved. Do not manufacture
missing views or pretend selection or approval. Use supplied human references
directly in supported roles without asking about account access.

Choose a representative full frame where the named source person and relevant
contacts are visible; it need not be the first frame. Preserve its measured
timestamp and source lineage exactly when available. Carry `source_sha256`,
`frame_sha256`, decoded `frame_index`, PTS, `time_base`, source-relative lineage,
dimensions and extraction/decoding/orientation evidence when supplied or
inspected. A seek request or rounded clip label is not a measured timestamp.
Missing facts stay **provisional**, explicitly pending and **not invented**.
Unverified or contradictory lineage cannot establish an eligible source frame.

Retain the original video and decoded full frame: no crop, repaint, retouch,
composite, reframe or substitute. A lossless decoded full frame is eligible;
document orientation without silently changing geometry. The caller owns any
separately authorized frame acquisition; prompt composition extracts nothing.
Storyboard grids, panels, animatics, blocking/control boards and **board-origin
crops are forbidden** for either image input or the downstream scene slot,
even if selected, approved or cropped to conceal labels.

## Capability Gate

Pin the intended still stage to **Seedream 5.5**, `dola-seedream-5-5-261028`.
Retain the selected exact downstream video model. Preserve an explicit image
model pin and surface any conflict with the 5.5 stage; ask before changing it.
Do not silently rewrite a pin or claim the conflicting stage is ready.

The caller verifies the **full simultaneous video-plus-images combination before
any dependent assets**, and verifies **image model inputs before any dependent
assets or still generation**. Bind current evidence to exact model, operation, transport, schema
revision and validity for both stages:

- Image: two ordered images (identity Image1 and source-frame Image2) yielding
  one full-scene still. Verify supported roles, formats, dimensions and settings.
  This is full-scene reference-led synthesis, not a coordinate/mask edit whose
  first input becomes the editing base. Do not reorder inputs for an incompatible
  operation.
- Video: one original video plus two images simultaneously, plus all additional
  selected target views in the total image count and modality limits. Verify
  original-source editing, identity and scene-appearance roles together with
  formats, dimensions, source duration, conditional controls and audio intent.
  Individually supported roles do not establish combined support. Native Draft
  and promotion evidence follow [object-swap](object-swap.md#preview-evidence).

Prefer one opaque full-scene still at source ratio and a 2K-scale size only when
supported. Use verified explicit dimensions when needed; a size tier is not proof
of returned dimensions. Keep these in separate settings using only exposed,
verified destination fields, not blind flags or copied API controls.

Unknown support stays unresolved. Missing Seedream 5.5 availability stays
unresolved; no silent downgrade, role substitution, implicit off or skip to
the direct recipe. Missing frame, unsupported combinations and withheld image
permission stay unresolved too. Offer alternatives for explicit resolution,
not automatic model or route changes.
No ACR, KYC or access prechecks and no paid capability probes are introduced.
Report actual provider rejections under the
[input contract](../../../contracts/video-to-video-inputs.md#provider-rejections).

## Still Prompt

Keep model and settings outside this paste-ready block. Fill supplied or
inspected facts only; label missing facts pending:

```text
Generate exactly one still placing <target character> in the original scene.
Image1 defines target identity, hair, body proportions, clothing and accessories.
Ignore Image1's background, pose and studio lighting.
Image2 is the actual unmodified source frame at <measured timestamp or PENDING>
from <original source lineage or PENDING>. It defines the original scene.
Replace only <source person: screen position, clothing and action>.
Preserve Image2's camera, framing, placement and pose intent.
Use uniform overall scale at the source subject's apparent camera distance;
keep perspective, contact anchors and depth ordering. Do not zoom or move the
target into the foreground to showcase them.
Target body proportions and clothing win over the source silhouette and outfit.
Adapt the source pose to the target anatomy: joint positions and the outer
outline may differ while contacts and occlusions remain coherent.
Do not stretch limbs, shorten legs or copy source anatomy to fit a silhouette.
Do not pin feet to invented coordinates; preserve actual physical contact anchors.
Keep the same gaze and expression; do not reveal hidden body parts or add people.
Exactly one <target character> occupies the source person's role.
Preserve each target garment layer, sleeve coverage and <target accessories>;
remove <unwanted source accessories>.
Preserve unrelated content: <other people, props, environment, source text>.
The target takes the existing light direction, reflections and contact shadows.
Return a single full-scene image, not a board, collage or isolated cutout.
```

If the brief explicitly says **keep source outfit** or **keep source clothing**,
replace the clothing/accessory precedence with the named source locks. Target
identity and body proportions still win. If contact or occlusion locks cannot
fit that anatomy, surface the conflict rather than deforming people or props.
Preservation is a requested result, not a pixel-perfect promise.

## Downstream Authority

After caller-owned inspection and selection, bind:

| Binding | Input | Authority |
| --- | --- | --- |
| @Video1 | Original unchanged source video | Sole editing master; motion, camera, placement, cuts and timing |
| @Image1 | Same selected individual character view | Identity, body proportions and brief-led clothing |
| @Image2 | Selected generated scene still | Scene appearance only, subordinate to source and identity locks |

Keep @Image2 reserved for the scene. Any additional selected target views use
@Image3 onward; relabel them and count every image, including the scene.
Image1 wins identity/anatomy/clothing conflicts; Video1 wins motion, camera,
placement and unrelated content. Ignore incidental still artifacts elsewhere.
The source frame used as image-stage Image2 is not downstream @Image2.
Never promote the generated still to `first_frame`, a mask or an editing master,
source clip or motion authority. Its frozen pose cannot freeze the moving
performance or override gaze changes, camera motion, cuts or timing.
Never attach an unselected candidate, source-frame slot or pending placeholder
as a selected scene asset. Keep original video and audio unchanged under the
existing sound intent; this adds no audio processing, extraction or mute,
bed, mux, padding or retiming.
Use the [enabled character template](swap-templates.md#character-swap).

## Handoff And Selection

Return a **two-stage prompt handoff with a pending scene slot** in chat:

1. Still prompt, exact image pin, ordered Image1/Image2 inputs, source-frame
   lineage or explicit missing slots, clothing precedence, preservation locks,
   and separately verified settings or unresolved capability items.
2. Downstream prompt, selected video model, original @Video1, identity @Image1,
   and `@Image2: PENDING selected scene still`, with no fabricated path or hash.
   State the selection dependency and full-combination gate. Provisional text
   is not an executable request.

No uploads, source-frame extraction, media processing, generation, asset
registration, production state or task lifecycle occurs here. The caller handles
separate **per-submit opt-in** for the still, video, retries and promotion, and
owns authorized execution, inspection, selection and optional persistence under
[generation transport](../../../contracts/generation-transport.md).
Default-on never adds variants or retries.

Provider success is not selection. Inspect the actual still against both inputs
for identity, anatomy, garment layers, source camera/distance/scale, pose intent,
contacts, occlusions, count, lighting and unrelated content before selection.
A failed or unselected still leaves video use pending; do not fabricate approval.
Manual review runs only when the user explicitly invokes it; these acceptance
checks do not load, invoke or wait for a review skill. Save only on explicit
request; no hashes, files or project records are prerequisites to writing.

Reuse an existing **matching selected scene** instead of requesting a new still
when source hash, frame hash and measured timestamp, character-view hashes and
selection, current brief, named subject, clothing policy, exact model, operation,
transport, schema revision, prompt, parameters, roles and ordered inputs match.
Verify current output hash and selection evidence; a filename or old provider
success is insufficient. Recheck current full-combination evidence before use.
Missing matching evidence leaves reuse provisional.

Changes invalidate dependent requests and selection, including source/frame/
timestamp, target views, brief/clothing, model/operation/transport/schema,
role/order, prompt, parameters, still output or selection changes. Rebuild the
current handoff; do not promote a video draft with changed creative bindings.
Retain history and original assets, prior hashes, requests, selections and outputs.
The caller reconciles dependent decisions and any supplied reviews without
rewriting historical evidence or introducing mandatory state schemas.
