# Seedance Motion Recast

Mode within Seed Genjutsu. The [entrypoint](../SKILL.md) owns scope.
Return the package in chat; save only
on request. Manual review is user-invoked only. The caller owns any authorized
execution, preview, selection and promotion; this mode only describes handoff
constraints and never processes media or manages tasks.

Motion Transfer rebuilds everything a viewer sees and keeps only how it moves.
The source clip supplies body motion, pose sequence, screen positions, camera
path, framing changes, hard cuts and timing. Supplied selected role references
or the approved brief supply the new cast, wardrobe, products, location and style.

Use the default-on [visual-reference handoff](visual-reference.md):
actual full source frame Image1, optional supplied role refs Image2+, then
Seedream 5.5 full-scene still preparation. An absent `scene_image_enabled`
means true; no supplied image is not opt-out. Explicit off, words-only or
no-image-generation wins. Return two prompts with a pending selected scene
still, not generation or approval. Downstream refs keep Image1..N; the still
is ImageN+1, or Image1 without refs. Original video controls motion/camera/timing.

## Boundary

| Need | Mode | Source pixels |
| --- | --- | --- |
| Rebuild cast, world and look around the same performance | this mode | Discarded; only motion and timing survive |
| Replace one character, outfit, product, prop or location | [object-swap](object-swap.md) | Preserved outside the swapped element |
| Redraw the same cast and place in a new medium | [restyle](restyle.md) | Content kept; rendering replaced |
| Add effects, weather or relight | [vfx-edit](vfx-edit.md) | Preserved outside the edit scope |

If the user wants to keep the original people, faces or location and change
only one thing, route to Object Swap. If they want the same people in a new
medium, route to Restyle. If they want new people in a new place doing exactly
what the source people did, stay here.

## Input and output contract

Input:

- A source clip inspected per the
  [video-to-video inputs contract](../../../contracts/video-to-video-inputs.md)
  (duration, fps, aspect ratio, audio presence, cuts), with original picture and sound retained unchanged.
- The agent's own inspection of the source: an agent video pass when the client
  can watch it, or caller-supplied extracted frames read as images when it cannot (see
  [multi-subject mapping](multi-subject-mapping.md)). Open
  ambiguities stay unresolved in a provisional package; ask for material
  missing facts without inventing a complete mapping.
- Approved target elements (character, product, prop, location sheets or
  authorized images the user supplies), one image per view when supplied;
  absent refs use approved target/world descriptions. Unclear target/canonical
  inputs and unresolved donor mappings remain pending without guessing.
- Actual full source frame and measured lineage when available for the enabled
  still prompt. Missing frame or evidence leaves execution pending, not off.
- The requested style (a named preset or free text) and sound intent.

Output: two enabled prompt blocks in chat with separate ordered inputs,
candidate parameters, a pending selected still, explicit per-subject
dispositions, full-stage combination checks, sound intent and preview evidence.
Explicit off returns only the direct video prompt without a scene dependency.

## Hard rules

1. **Every visible source subject gets a disposition**: mapped to a selected
   role reference or approved target description, removed, or kept as a
   background extra. Never write "replace everyone" or
   any wording that leaves the model to guess who becomes whom.
2. **References come only from approved elements** (Seedream sheets or
   authorized images the user supplies). Use separate images per view; never
   collages or turnaround strips. The user attaches them in the order the
   package lists.
3. **Map selected references to their roles.** Use a portrait or clip directly in its supported role. In the prompt, identify each by binding position.
   Target anatomy and wardrobe win over donor proportions, silhouette and
   clothing, except explicit named garment locks. Identity and anatomy still
   win; adapt pose intent at source camera distance using uniform overall
   scale, contact anchors and occlusion order, not stretched limbs or invented
   foot coordinates. Exclude donor identities and world wherever replaced.
4. **Provider errors.** Report the rejected input and stop that submission.
5. **Check evidenced reference limits** for the exact model and operation.
   Earlier 1–8 subjects in R2V and 1–5 images in edit are planning
   recommendations, not family quotas. Count each modality and the total;
   unknown limits remain unresolved before execution.
6. **No baked text.** Keep generated footage free of captions, taglines, CTAs,
   end cards and legible signage copy; add text in post.
7. **Preserve audio.** Bind the compatible original source as `@Video 1`.
   Native audio may remain unchanged; no mute/extract/mux pass is required.
   Verify exact operation support for the brief's sound intent. Any required
   source adaptation needs independently verified constraints and explicit
   authorization for a separate copy. See
   [audio and lip-sync](audio-and-lipsync.md).
8. **Probes are opt-in**: do not require a key-beat probe for a new case.
   The first full-duration take preserves the source unless the user selects
   a shorter probe. Every new supported standard Seedance 2.5 test uses `resolution: "480p"`
   and boolean `draft: true`, including an agreed key-beat probe and the
   full-duration take. Preserve the source span unless a shorter probe is
   approved. Preserve fractional source timing, frame timestamps and the audio tail.
   Adapt a separate copy only for an evidenced destination requirement with
   explicit user agreement; retain original picture and sound.
   The caller inspects and selects the full-duration native draft
   before promotion by `draft_task_id`; changed inputs need another draft.
   Resolve a missing draft control rather than substituting ordinary 480p.

## Mode selection

The historical direct route was verified on one case, not the new two-stage
combination. An upstream 480p, 5 s probe on
2026-10-03 rebuilt cast and world from a Virtual Portrait `asset://` image
while keeping the source's motion, timing and static camera (one person, no
source clothing or accessories carried over). It bound `@Video 1` as an
`asset://` video for that specific binding and
ran with `generate_audio: false`. The probe used one character, a single
source person, a text-described location and no product reference; treat
multi-subject, location-image and moving-camera cases as unverified. Offer an
optional probe only when useful; selection and submission require authorization.

- **Candidate route (historical case above): multimodal R2V.** Bind the
  source as `@Video 1` with role `reference_video`, stated as a motion-only
  reference. Use a source representation the destination accepts. Bind targets
  as `reference_image`. Set `omni_reference_task_type` to `auto`, `ratio` to
  the source ratio, and preserve its exact fractional span. Serialize `duration`
  only if the selected operation supports that representation; otherwise
  report the capability gap, not an instruction to round or trim.
  Choose audio controls from the brief and verified operation support. A
  5 s request returned 121 frames at 24 fps (5.04 s); the user trims or pads to
  the picture only with agreement and measured timing notes, preserving the audio
  tail. This historical result is not an accepted drift tolerance.
  These are parameter-block values for the destination
  UI, never prompt text.
- **Alternative plan B: full-frame edit.** If a supplied result keeps the source's
  people, clothing or location, offer an explicitly selected, currently verified
  edit operation and write the edit variant in
  [recast grammar](recast-grammar.md#plan-b-full-frame-edit-variant).
  Its scope sentence is "replace all subjects and the environment", always
  followed by the per-subject mapping. Edit mode locks duration and aspect
  ratio to the source. Verify current image limits for that exact operation.
- An explicit `reference` task type, if the destination UI lists it, is an
  optional alternative after an observed failure. Change one variable per
  authorized retry; do not require a probe sequence.

Confirm the model ID and the accepted parameters in the destination UI or the
current documentation before finalizing the parameter block; do not assume a
`seed` parameter exists.
Verify both full-stage combinations before dependent generation under
[visual-reference.md](visual-reference.md), counting the generated still and
every supplied view. Missing, unknown, unsupported or unavailable support
stays pending; no downgrade, ref dropping or implicit off. Preserve video
pins and explicit image-pin conflicts. Historical success does not prove the
selected destination can combine original video, refs and scene still.

## Procedure and reference loading

1. **Route check.** Confirm the request is a recast, not a region edit.
2. **Source intake.** Preserve the original source unless a required adaptation is verified and authorized. Map each selected reference to its subject.
3. **Source analysis.** Inspect the source yourself. Build the disposition
   table and per-cut presence.
   Read [multi-subject mapping](multi-subject-mapping.md).
4. **Visual preparation and reference count.** Resolve the effective default-on
   choice; compose the actual-frame-first still prompt and verify both complete
   stage combinations or label gaps pending. Count the generated still and
   every supplied view. A split needs an evidenced capacity/readability problem
   and agreement, not missing capability evidence or a historical quota.
5. **Prompt.** Assemble the template in
   [recast grammar](recast-grammar.md). Add guards from
   [guards and failures](guards-and-failures.md), a look from
   [style presets](style-presets.md), and sound intent from
   [audio and lip-sync](audio-and-lipsync.md).
6. **Deliver.** Return both enabled prompts with separate ordered inputs and
   settings, dispositions, pending selected still and source locks in chat.
   Reuse only a matching selected still with current mode/source/frame/brief/
   mapping/roles/refs/prompt/params/model/evidence/hash evidence; changed
   dependencies need a new video Draft. Caller owns extraction, uploads,
   submits and QA, showing exact prompts and confirming each submit.
7. **Acceptance checks.** When the user pastes the prompt and shares or
   describes the result, apply the checks in
   [guards and failures](guards-and-failures.md). Inspect the delivered
   sound by listening and apply lip-sync checks when someone speaks on screen;
   checks do not authorize audio repair.

Load only the references the request needs. A stylized medium such as
claymation or toy miniature may also use the `seedance-animation-styles`
recipes by name; the six-part formula and reference syntax stay with
`seedance-prompt`. These are composition hints; this mode does not load
sibling skills.

## Prompt-only boundary and failure behavior

This mode writes prompts only. It returns a paste-ready prompt package for
Lumina or another Seed-model UI and never generates, uploads, registers assets,
submits, polls or deletes anything, and never separates, trims, transcodes or
muxes media. Unselected references, unresolved source ambiguities or an unconfirmed
route remain open items in the package; a draft does not establish approval. A
provider rejection the user reports is evidence to diagnose (rule 4).

When the user reports a result that fails the acceptance checks, note the
locked decisions, the one requested delta and the observed failure, then change
only one of prompt wording, reference bundle or route per retry.

## Checklist

- [ ] Request is a recast; single-element swaps, same-cast restyles and other
      edits routed to [object-swap](object-swap.md), [restyle](restyle.md) and
      [vfx-edit](vfx-edit.md)
- [ ] Source inspected: duration, fps, ratio, audio, cuts
- [ ] Compatible original source bound as `@Video 1`; sound intent and support checked
- [ ] Source and target references use supported roles.
- [ ] Source ambiguities resolved; the inspection covers every cut
- [ ] Every visible source subject and swappable object has a disposition
- [ ] Each mapped subject has an observable descriptor (position, clothing, action)
- [ ] References approved, one image per view, ordered and role-bound
- [ ] Both complete stage combinations checked or pending, counting all views
      and generated still; historical recommendations are not capability proof
- [ ] Enabled actual-frame-first still stage with Seedream 5.5 pin; no-ref look
      comes from approved brief, unclear targets/mappings remain pending
- [ ] Generated selected still follows supplied refs, appearance only; never
      first_frame, editing master, mask or motion authority
- [ ] Target anatomy/wardrobe override donor; contacts/camera distance stay coherent
- [ ] Motion Authority names what `@Video 1` supplies and excludes its appearance
- [ ] Guards: exact people count, wardrobe only from references, residual originals
- [ ] Style block present; no overlay text, captions or legible signage requested
- [ ] Audio retained unchanged unless an explicit scoped change is authorized
- [ ] Lip-sync checks when someone speaks on screen; unavailable evidence unresolved
- [ ] Untested cases remain unverified, not subject to mandatory probes
- [ ] Take stated: full-duration native Draft, explicitly selected probe, or final
