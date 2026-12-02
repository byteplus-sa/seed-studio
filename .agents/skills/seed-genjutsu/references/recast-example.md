# Recast Example

Optional illustration for [recast grammar](recast-grammar.md).
The [entrypoint](../SKILL.md) owns scope and caller boundaries.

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
