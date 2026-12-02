# Recast Grammar

Details for [motion-recast](motion-recast.md) within Seed Genjutsu.
The [entrypoint](../SKILL.md) owns scope and caller boundaries.

- [Scene image enabled (default)](#scene-image-enabled-default)
- [Scene image disabled (explicit off)](#scene-image-disabled-explicit-off)
- [Authority split](#authority-split)
- [Core template](#core-template)
- [Mapping syntax](#mapping-syntax)
- [Plan B: full-frame edit variant](#plan-b-full-frame-edit-variant)
- [Worked example: two dancers, new cast, new location](#worked-example-two-dancers-new-cast-new-location)

## Authority split

State authority by attribute. Each input owns only what is listed for it.
Apply [visual-reference.md](visual-reference.md) for default-on preparation,
both full-stage capability checks, selected-still reuse and invalidation.
Source frame Image1 and supplied refs Image2+ belong to the image stage only.

| Input | Owns | Supplies none of |
| --- | --- | --- |
| `@Video 1` source clip | Body motion, pose sequence, screen positions, camera path, framing changes, hard cuts, timing | People, faces, hair, clothing, props, products, location, colors, grade, text |
| Character `@Image N` | Identity, hair, build, wardrobe shown on that view | Pose, background, panel layout, lighting of the sheet |
| Product or prop `@Image N` | Shape, materials, color, markings | Hands, table, background |
| Location `@Image N` | Layout, materials, light direction, time of day | People or vehicles in the image |
| Generated selected scene `@ImageN+1`, or `@Image1` with no supplied refs | Mapped target/world appearance, subordinate to target refs/brief and video motion | Donor identity, static pose control, camera, timing, first_frame, editing master or mask |
| Text | Style, guards, dispositions, end states | Motion already defined by `@Video 1` |

Inherit, do not restate. The source already defines the motion, so describe
motion in text only to name who does what (the descriptor) or to fix a known
failure. Retelling every move can conflict with the reference video.
Adapt pose to target anatomy at source camera distance with uniform overall
scale and actual contact anchors. Target proportions and wardrobe win over
donor silhouette/outfit; explicit named source garment locks are the exception,
not permission to copy donor anatomy. Incompatible contacts remain pending.

## Scene image enabled (default)

Return the Seedream 5.5 block from
[visual-reference.md](visual-reference.md#still-prompt), using actual frame
Image1 and optional supplied role refs Image2+, plus this video block with
separate ordered inputs and candidate settings. No supplied refs is not off:
an approved brief defines targets/world; unclear canonical inputs remain pending.

```text
[Motion Transfer Goal]
Rebuild @Video1 as <approved mapped cast and world>.
@Video1 controls only motion, pose intent, camera, cuts and timing.
Exclude donor identities, wardrobe and world wherever replaced.

[Subject And World Mapping]
<One explicit disposition per source subject, with unique descriptor,
named target, supplied role bindings or approved target description,
and per-cut presence. Include object/world dispositions and source exceptions.>
@Image1..N: <supplied refs in their selected order and explicit roles>.
Multiple views retain their positions and map to the same named target.

[Scene Appearance Role]
@ImageN+1: PENDING selected scene still; appearance only.
With no supplied refs, write the scene slot as @Image1 and omit nonexistent
reference lines. The raw source frame is not automatically included downstream.
The still cannot freeze motion or override target anatomy/wardrobe,
the original video camera, cuts, timing or named source locks.
Never use it as first_frame, editing master, mask or motion control.

[Anatomy And Continuity]
Target anatomy and wardrobe win over donor proportions, silhouette and outfit
except <explicit named garment locks>. Identity and anatomy still win.
Adapt pose intent at source camera distance using uniform overall scale,
actual contact anchors and coherent occlusions; do not stretch limbs or invent
foot coordinates. <Named targets> retain their own identities and garment
layers through every crossing, turn and cut. Exactly <per-cut count> appear.

[Style And Audio]
<Approved medium/world/style and unchanged source sound or scoped sound intent.>
```

Resolve N, roles and mappings with supplied facts, not guesses. Missing frame,
target, mapping or capability evidence leaves both prompts provisional.
Recheck both complete combinations before dependent generation. Reuse a
matching selected still only with the guide's dependency evidence; changed
inputs need a new video Draft, not promotion with substituted bindings.

## Scene image disabled (explicit off)

Explicit off, words-only or no-image-generation selects the direct templates
below without still preparation or generated-scene slot. No supplied image
alone does not select off. Use approved target/world descriptions when refs
are absent; remove nonexistent image bindings, but preserve explicit
per-subject mappings, anatomy precedence and source appearance exclusions.


## Core template

```text
[Recast Goal]
Rebuild @Video 1 with a new cast and world. Keep its motion; replace its
appearance.

[Motion Authority]
@Video 1 defines only body motion, pose sequence, screen positions, camera path,
framing changes, hard cuts, and timing. Use none of its people, faces, clothing,
props, location, colors, or on-screen text.

[Subject Mapping]
<descriptor of source subject 1> becomes <Name 1>: @Image 1 (front) and
@Image 2 (profile) define <Name 1>'s face, hair, build, and outfit.
<descriptor of source subject 2> becomes <Name 2>: @Image 3 defines ...
<descriptor of source subject 3> is removed; the space they occupied shows
<location detail>.
<descriptor of source group> remain as background extras dressed for <new world>.
<source object descriptor> becomes <Product>: @Image 5 defines its shape,
materials, and markings.
@Image 6 defines the location: <layout, materials, light direction, time>.

[Guards]
Each new character wears only the outfit in their reference.
Exactly <N> people appear in every shot; <per-cut presence if it varies>.
<Name 1> and <Name 2> keep their own faces and outfits through every turn,
crossing, and cut.
<residual-original guard for replaced objects>.

[Style]
<preset fragment or free text, in lighting -> lens -> grade -> sensor order>

[Audio]
<Sound intent from the brief: native sound, exact source, or explicit silence/edit.>
```

Rules for the blocks:

- **Recast Goal** is one or two sentences. It names the whole-frame rebuild.
- **Motion Authority** always lists both what the video supplies and that its
  appearance is excluded. This is the one necessary exclusion in every recast.
- **Subject Mapping** has one line per disposition, in the order subjects first
  appear. Group multiple views of one subject on one line.
- **Guards** hold observable counts and ownership, not a list of fears. Pick
  from the guard catalog only for risks present in this source.
- **Style** never contradicts the location or character references. If the
  preset changes the medium, it applies to every mapped element.
- **Audio** follows the brief. Keep acceptable native sound unchanged; do not
  impose a separate bed. The package records exact-source locks, any requested
  silence/edit and verified controls without promising unsupported preservation.

## Mapping syntax

A mapping line has three parts: **descriptor → name → reference role**.

```text
The dancer on the left in the red windbreaker who starts the arm wave becomes
Mara: @Image 1 (front) and @Image 2 (left profile) define Mara's face, hair,
build, and outfit.
```

- The descriptor is observable in the source: screen position, clothing,
  action. Never a real name, and never inferred identity.
- The name is a neutral production label for the new character, used in every
  later block and cut.
- Each image states which view it is and which attributes it defines.
- With no refs, replace the image-role clause with the approved named target
  design, anatomy and wardrobe. Unclear target or canonical input stays pending.
- Products and props belong to a named character when they are held:
  `The phone in Mara's right hand becomes the Lumen X phone from @Image 5.`

Do not write "@Images 1 through 4 define the four dancers." It never says which
image maps to which dancer.

## Plan B: full-frame edit variant

Use this only if an inspected take shows R2V keeps source appearance and the
user selects this alternative. No verification probe is mandatory. Edit
mode treats `@Video 1` as the editing master, locks duration and aspect ratio
to the source; image limits require evidence for that model and operation.
Preserve fractional source timing and the audio tail; any adaptation uses a
separate copy and needs explicit agreement.

```text
[Edit Goal]
Edit @Video 1. Replace all subjects and the environment across the entire
video, following the subject mapping below. Keep the motion and camera.

[Source Video Role]
@Video 1 is the sole editing master for body motion, pose sequence, screen
positions, camera path, framing changes, hard cuts, occlusion order, and timing.
Use none of its people, faces, clothing, props, location, colors, or on-screen
text.

[Subject Mapping]
<same mapping lines as the core template>

[Guards]
<same guard lines as the core template>

[Edit Scope]
Replace every person's face, hair, build, and clothing as mapped, every mapped
object, and the whole location. The entire video contains exactly <N> people.

[Timeline Inheritance]
Each new character inherits every appearance, movement, occlusion, and exit of
the source subject mapped to them, including timing, path, and speed changes.

[Style]
<preset fragment>

[Audio]
<Sound intent from the brief: native sound, exact source, or explicit silence/edit.>
```

The scope sentence "replace all subjects and the environment" is never used
alone; the mapping lines still give every subject its disposition.

## Worked example: two dancers, new cast, new location

Historical direct-recipe illustration for explicit scene-image off; no result
evidence is attached. It does not establish default-on combination support
or waive [visual-reference.md](visual-reference.md).

Source: 8.0 s, 9:16, 30 fps, one continuous shot with a slow push-in and a
half orbit to the right at about 0:05. Two dancers on a concrete parking-garage
rooftop at dusk. Screen-left: red windbreaker, white sneakers, starts an arm
wave. Screen-right: black hoodie, grey cap, mirrors the wave, then both spin at
about 0:04. No other people. Source audio: a pop track, no dialogue.
The brief explicitly locks the original track unchanged; `@Video 1` is the
compatible original source. Exact preservation needs independent capability evidence.

Targets (all approved):

| Binding | Element | View |
| --- | --- | --- |
| `@Video 1` | selected source video | motion and timing; exact sound lock stated separately |
| `@Image 1` | selected portrait of Mara | front |
| `@Image 2` | selected portrait of Mara | left profile |
| `@Image 3` | selected portrait of Theo | front |
| `@Image 4` | selected portrait of Theo | right profile |
| `@Image 5` | `loc-night-market` | wide establishing view |

Dispositions: screen-left dancer → Mara; screen-right dancer → Theo; rooftop
cars and railings → replaced by the market location. Count: two subjects, five
images; within the recommended range.

```text
[Recast Goal]
Rebuild @Video 1 with a new cast and world. Keep its motion; replace its
appearance.

[Motion Authority]
@Video 1 defines only body motion, pose sequence, screen positions, the slow
push-in, the half orbit to the right, and timing. Use none of its people,
faces, clothing, rooftop, cars, colors, or sky.

[Subject Mapping]
The dancer on the left in the red windbreaker who starts the arm wave becomes
Mara: @Image 1 (front) and @Image 2 (left profile) define Mara's face, braided
hair, build, and cropped olive jacket with wide cargo trousers.
The dancer on the right in the black hoodie and grey cap who mirrors the wave
becomes Theo: @Image 3 (front) and @Image 4 (right profile) define Theo's face,
short curls, build, and cream knit vest over a white shirt.
@Image 5 defines the location: a narrow night market street, wet stone paving,
food stalls on both sides with warm string lights, steam drifting from a
noodle stall, key light from warm lamps screen-left. Use none of the people in
@Image 5.

[Guards]
Mara and Theo each wear only the outfit in their own references; no cap, hood,
or windbreaker appears. Exactly two people appear in every frame; the stalls
are unattended. The output contains only one Mara and only one Theo
throughout. Mara stays screen-left and Theo screen-right until the spin,
and each keeps their own face and outfit through the spin and the orbit. Stall
signs show abstract shapes and color only.

[Style]
The visuals feature warm practical light from the string lights with cool
blue fill from the sky, reflections on the wet paving, a gentle teal-and-amber
grade, and fine digital grain.

[Audio]
Keep the source pop track and its timing unchanged.
```

Parameters for the first full-duration native Draft: selected supported R2V route,
`omni_reference_task_type: auto`, `resolution: "480p"`, `draft: true`, `ratio: 9:16`,
`duration` preserving the full 8.0 s span if supported,
`watermark: false` only when supported. Preserve fractional timestamps for
other source lengths and retain the audio tail. Two dancers and a location
image go beyond the historical single-person case; this result is unverified,
not a reason to require a shortened probe. A 0:03–0:08 probe is optional only
after explicit selection, with its matching source and audio window recorded.
Audio controls follow verified support for the exact-source lock. If preservation
requires separate assembly, disclose that need and obtain a scoped decision;
do not automatically extract, mute or mux. No market ambience is added unless
explicitly requested. Verify exact audio equality and listening separately.
