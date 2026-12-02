# Restyle Grammar

Details for [restyle](restyle.md) within Seed Genjutsu.
The [entrypoint](../SKILL.md) owns scope and caller boundaries.

- [Scene image enabled (default)](#scene-image-enabled-default)
- [Scene image disabled (explicit off)](#scene-image-disabled-explicit-off)
- [Authority split](#authority-split)
- [Route A: full-frame edit](#route-a-full-frame-edit)
- [Route B: reference](#route-b-reference)
- [A different place, only when requested](#a-different-place-only-when-requested)
- [Style reference images](#style-reference-images)
- [Identity anchors](#identity-anchors)
- [Worked example: terrace clip to claymation](#worked-example-terrace-clip-to-claymation)

## Authority split

Apply [visual-reference.md](visual-reference.md) for default-on preparation,
both-stage capabilities, input order, selection and invalidation. The actual
frame is image-stage Image1 only; supplied refs retain their selected order
downstream, followed by the generated still. No supplied image is not opt-out.

| Input | Owns | Supplies none of |
| --- | --- | --- |
| `@Video 1` original source | Subjects and their count, their screen positions, actions, poses, props, the furniture they use, camera path, cuts, timing, and which place the scene is in | Rendering medium, surface texture, grade |
| Optional environment `@Image N` | How the same place looks in the target medium: street, buildings, sky, background furniture | People, source layout, the place itself (it must depict the source's place), props the shot lacks |
| Style `@Image N` | Medium, palette, line quality, texture, light quality | Subjects, layout, characters, text |
| Identity anchor `@Image N` | One character's design in the target medium | Pose, background, lighting of the sheet |
| Generated selected scene `@ImageN+1`, or `@Image1` with no supplied refs | Whole-scene appearance in the target medium, subordinate to source content/identity/layout | Motion, camera, cuts, timing, first_frame, mask or editing-master authority |
| Text | The style block, content inventory, guards | Motion already in `@Video 1` |

Describe content only as an inventory that pins who and what must survive.
Retelling every move conflicts with the video.

**The place stays the same.** The background is restyled, never replaced with a
different location. Use the source inventory and a whole-frame medium lock.
An environment image is optional, selected from the current inputs or as a
remedy for observed incomplete coverage. It does not take layout authority
from the source, and its absence alone is not a defect.

## Scene image enabled (default)

Return the exact Seedream 5.5 still block from
[visual-reference.md](visual-reference.md#still-prompt) with actual frame Image1
and optional supplied role refs Image2+, plus the video block below.
Both full combinations need evidence before dependent generation. Keep
separate ordered inputs and settings; no image submit is authorized here.

```text
[Restyle Goal]
Restyle all surfaces of @Video1 as <approved medium>.
Keep the same people, identity cues, props, place, layout and performance.

[Source Video Role]
@Video1 is the original source and sole editing master where the edit route
is selected. It controls motion, camera, cuts, timing and content locks.

[Supplied Reference Roles]
@Image1..N: <actual supplied refs in selected order, each use/ignore role>.
Style-only refs contribute no subjects or layout.

[Scene Appearance Role]
@ImageN+1: PENDING selected scene still; appearance only.
With no supplied refs, write this scene binding as @Image1 and omit the
Supplied Reference Roles block. The raw frame is not automatically bound here.
Use the scene's medium across people, props and environment, not its static
pose or incidental artifacts. It cannot override source identity, place,
layout, moving performance, camera or timing.
Never use the still as first_frame, editing master, mask or motion control.

[Preservation And Style]
<Content inventory, whole-frame medium lock, source text disposition,
exact source timing and approved sound intent.>
```

Replace placeholders and N with actual inputs; keep missing evidence pending,
not an executable payload. A matching selected still can be reused only under
the guide's mode/source/frame/brief/roles/refs/prompt/params/model/evidence/hash
checks. Changed dependencies need a new video Draft.

## Scene image disabled (explicit off)

Only explicit off, words-only or no-image-generation selects the direct
templates below without a still prompt or scene dependency. Missing supplied
refs alone does not select off. Optional supplied environment/style/identity
refs keep their selected order; no invented scene asset or mandatory anchors.
The route and preview controls still require exact destination evidence.

## Route A: full-frame edit

```text
[Edit Goal]
Edit @Video 1. Restyle the entire frame, including <the source's place>,
<the people and props>, as <style name>. Keep every
subject, action, prop, camera and timing from @Video 1.

[Source Video Role]
@Video 1 is the sole editing master. It defines <subject inventory>, <key
props>, <the furniture the subject uses>, the static camera, <their> poses and
actions, and event order.

[Edit Scope]
Restyle <each background element> in <medium>, in the same positions as the
source. <Subject>, <wardrobe
and accessories> and <props> are also rendered in <medium>. Exactly <N> people
appear in the foreground; <background extras>. <Source text surface> shows
<abstract shapes>; no lettering appears anywhere.

[Timeline Inheritance]
Every pose, gesture and contact keeps the timing and screen position of
@Video 1: <beats with times>. <Cadence note for stepped styles.>

[Content to Preserve]
Keep <identity cues>, <props>, <furniture position>, the static camera and the
whole performance from @Video 1.

[Style]
<catalog fragment or custom recipe>

[Audio]
<Sound intent from the brief: native sound, exact source, or explicit silence/edit.>
```

Optional blocks, added before `[Edit Scope]`:

```text
[Environment Reference Role]    (only with an approved environment image)
@Image <N> supplies <the source's place> in <medium>: <relevant surfaces>.
@Video 1 retains the place, geometry, layout and object inventory.
Use no people or <observed stray objects> from the image.

[Style Reference Role]          (only with style images)
@Image <N> defines only the visual style: <medium, palette, line, texture,
light quality>. Use none of its subjects, layout or characters.

[Identity Anchors]              (only with anchors)
@Image <N> defines <Name>'s design in <style>: <hair shape, wardrobe colours>.
<Name> is <observable descriptor in @Video 1>.
```

Number only the images actually bound, sequentially.

## Route B: reference

Consider a supported reference route when the current edit result fails coverage
or timing. Preserve exact source duration and ratio where supported. Do not
round to whole seconds or promise exact output; a verified constraint requires
an agreed, documented adaptation on a separate copy.

```text
Create a new video using @Video 1 as the strict visual and temporal reference.
Follow the output dimensions and duration selected in the generation settings.

[Timeline fidelity: highest priority]
Each output moment corresponds to the same moment in @Video 1 at the same
playback speed, from the first frame to the last. Keep the static camera, the
screen positions, and every pose, gesture and contact in the same order and at
the same time as in @Video 1.

[Reference content]
@Video 1 defines the subjects, identity cues, wardrobe shapes and colours,
props, place, layout, motion, timing, screen positions and camera. Redraw
their surfaces in the target medium rather than copying photographic texture.
- 0:00 to 0:NN: <what happens>
- 0:NN to 0:NN: <what happens>

[World]
Redraw <the source's place> in <medium>, keeping the source layout.
The only objects on <surface> are <the source's
objects>, one of each, never a second or duplicated copy.

[Characters and props]
<The subject> is a <medium> figure with <hair>, <accessories>, <wardrobe>, and a
hand-modelled face. <Props> are <medium>. Exactly <N> people appear in the
foreground; <background extras>. No lettering appears anywhere.

[Style]
<catalog fragment or custom recipe>

[Audio]
<Sound intent from the brief: native sound, exact source, or explicit silence/edit.>
```

If an approved environment image is bound, add the optional Environment
Reference Role from Route A; do not invent a binding when none is supplied.

## A different place, only when requested

When the user explicitly asks for a different location, mark that as an
additional location change rather than a same-place restyle. Use this block
only on request, never as a workaround for incomplete medium coverage:

```text
[Location Change]
The background and the overall location both change. <The source's street,
buildings, plant, bench and sky> of @Video 1 are all removed, and no part of the
original <location> remains. In their place is a different location: <the new
place in the target medium, left to right and near to far>. Every part of the
new location is modelled <medium>.
```

## Style reference images

- One to three images, user-owned or approved generated frames. One image per
  frame; no collage or mood board.
- Prefer frames whose content differs from the source, so the model reads them
  as style rather than layout.
- For a style image containing people, transfer the requested visual qualities. Bind a separate identity reference only when the brief calls for its subject.
- Never use frames from copyrighted productions or name a studio, artist or
  franchise.
- When the style images and the catalog fragment disagree, the images win;
  shorten the fragment to the medium only.

## Identity anchors

Restyle keeps identity as shapes and colours. For a recurring character that
must look the same across takes:

1. Use supplied selected views directly in supported roles. When a new
   medium-matched sheet is explicitly requested, describe that separate
   image-prompt capability for the caller; do not generate one here.
2. Prefer views that show the intended character design in the target medium.
3. Keep the supplied reference order and map it to the source subject by
   observable descriptor; do not replace that identity or change the cast.

A single-take restyle without recurring characters needs no anchors.

## Worked example: terrace clip to claymation

Optional: [Full worked example](restyle-example.md); load only when an illustration is needed.
