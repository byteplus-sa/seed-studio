# Video Editing

Focused reference for `seedance-prompt`. Read [the entrypoint](../SKILL.md) for
mode selection and caller responsibilities.

- [Video editing](#video-editing)

## Video editing

When editing, first define the source video as the **sole editing master**, then
specify edit target, scope, target material, and content to preserve. These
2.5-based templates express editing intent, not guaranteed pixel preservation.
Verify editing support, reference roles and parameter controls for the selected
exact model, operation and destination.

Preserve fractional picture spans, timestamps, cuts, playback speed and the
independent audio tail. Do not trim, round, pad or retime the source. A measured
destination requirement can justify an agreed separate derivative, never an
automatic adaptation. Probes are opt-in. Inspect actual output timing and
sound; a historical drift observation is not blanket acceptance of drift.

### General editing pattern

```
[Edit Goal]
Edit @Video 1. Within <the entire video or a specific time range>,
<add, remove, replace, or adjust> <visual object, region, or audio category>.

[Source Video Role]
@Video 1 is the sole editing master. It defines <characters, scene, actions, composition,
camera movement, occlusion relationships, audio, and event order>.

[Target Material Role]
@Image 1 or @Audio 1 defines <specified attributes of the target object or sound>.

[Edit Scope]
Modify only <object, region, time range, or audio category>.

[Content to Preserve]
Keep <visual content, motion, audio, and timing relationships that must not change> from @Video 1.
```

### Subject replacement with Timeline Inheritance

The target object **inherits every appearance, motion, occlusion, and exit** of
the original object, including timing, duration, path, and speed changes.

For character-class object swaps, the caller composes with the local
[scene-image handoff](../../seed-genjutsu/references/scene-image.md).
`scene_image_enabled: true` is a default-on workflow choice, not an API field;
explicit off wins and other swap classes and VFX are unchanged. Original `@Video1`
owns motion, camera and timing, `@Image1` target identity/anatomy/clothing,
and `@Image2` selected generated scene appearance only, pending until actual
inspection and selection. Additional target views start at `@Image3`; count
the scene and all views with the video and verify image-stage inputs before
dependent assets. Never turn the scene into `first_frame`, mask or motion
authority. Preserve exact pins and surface conflicts; missing support or
permission is unresolved, not an implicit off. This is a caller composition
hint, not a directive to load or invoke another skill or authorize generation.

Restyle and motion transfer use the separate
[visual-reference handoff](../../seed-genjutsu/references/visual-reference.md)
in that local source-edit bundle. Absent `scene_image_enabled` defaults true;
explicit off, words-only or no-image-generation wins; no supplied image is
not opt-out. Image-stage Image1 is the actual full source frame, with optional
supplied style/identity/scene role refs as Image2+. Downstream supplied refs
stay Image1..N, generated selected still follows as ImageN+1 or Image1 with
no refs; the raw frame is not automatically included. Original video controls
motion/camera/timing; restyle preserves people/place/layout, while motion
requires explicit mappings and target anatomy/wardrobe precedence over donor.
Missing refs use approved brief descriptions; unclear targets/canonical
inputs stay pending without guessing. Return two prompts with separate
inputs and a pending selected scene; still is appearance only, never
first_frame, editing master, mask or motion. Intended image pin is
`dola-seedream-5-5-261028`; preserve explicit pin conflicts and video pins.
Both full combinations need evidence before dependent generation; unknown,
unsupported or unavailable stays pending without downgrade or implicit off.
Reuse needs matching selected-still dependencies and current evidence/hash;
changed bindings require a new video Draft. Caller owns extraction, uploads,
submits and QA, showing the exact prompt and confirming each submit.
This is routing guidance, not sibling invocation, runtime or task state.

```
[Edit Goal]
Edit @Video 1. Change only <original object> to <target object>.

[Source Video Role]
@Video 1 is the sole editing master. It defines the original scene, camera position, camera
movement, motion path, occlusion relationships, and event order.

[Target Reference Role]
@Image 1 defines <target object>'s <appearance, structure, or material>. Do not use <irrelevant
background, people, or composition>.

[Edit Scope]
Modify only <specific object and area>. The entire video contains <number> target object(s).
Do not modify <content to preserve>.

[Timeline Inheritance]
<Target object> inherits every appearance, motion, occlusion, and exit of <original object>,
including timing, duration, path, and speed changes.
Except for the object or area explicitly modified above, keep all other people, props, scene
content, camera movements, cuts, and event order from @Video 1 unchanged.
```

### Background replacement

Swap the background while preserving the subject's silhouette, identity, motion,
and occlusion relationships.

```
[Edit Goal]
Edit @Video 1. Replace only <original background area> with <target environment> from @Image 1.

[Source Video Role]
@Video 1 is the sole editing master. It defines the people, foreground objects, actions,
composition, camera movement, and event order.

[Target Reference Role]
@Image 1 defines only <target environment>'s spatial layout, materials, depth of field, ambient
color, and lighting direction. Do not use the people or foreground objects in the image.

[Edit Scope]
Modify only <background outside the subject's silhouette>. Do not modify <subject identity, facial
features, hairstyle, clothing, expression, position, size, or motion>.

[Timeline Inheritance]
Keep the character actions and occlusion relationships from @Video 1. Except for the modified
area, keep all other content from @Video 1 unchanged.
```

### Audio editing

When the exact operation supports it, request dialogue, language, voice,
background music or sound-effects changes separately from visuals. Preserve
unselected sound layers and exact approved masters; do not infer audio-edit
or language support from the model family.

```
Edit @Video 1. Remove only the original background music. Keep the character dialogue, lip sync,
ambience, and action sound effects; preserve the visuals, camera treatment, and editing rhythm
from @Video 1.

Edit @Video 1. Change <Presenter>'s spoken language to natural American English while preserving
the dialogue content and speaking times. Keep all other character voices, background music,
ambience, and visuals from @Video 1.
```

For the full language-swap pattern (English ⇄ Chinese/Japanese, re-lip-sync with
visuals locked), see the "Language swap / audio edit (re-lip-sync)" subsection
of `seed-genjutsu` (`vfx-edit` mode).
