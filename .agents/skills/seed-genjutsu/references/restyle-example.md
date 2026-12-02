# Restyle Example

Optional illustration for [restyle grammar](restyle-grammar.md).
The [entrypoint](../SKILL.md) owns scope and caller boundaries.

## Worked example: terrace clip to claymation

Historical direct-recipe illustration, not the default enabled package or
generated-result evidence. Use it only with explicit scene-image off; it does
not waive the current two-stage guide. The user has selected an
environment image of the same place; the edit route and parameters remain
subject to destination capability verification.

Source: a 5 s, 16:9 locked-off clip. A woman with shoulder-length dark hair, a
navy jacket over a cream top and a small gold hoop earring sits at a small round
café table with a Paris street, a green plant and a wooden bench behind her.
She holds a red can in her right hand beside a white espresso cup, lifts it to
her lips at about 0:01, drinks until about 0:03, and sets it down by about
0:04.5. The brief explicitly
locks the original sound unchanged.

Environment image (Seedream text-to-image, 2048x1152, empty set, same place):

```text
Task:
Text-to-Image (T2I)

Subject:
Empty plasticine claymation miniature set of a Parisian café terrace seen from a fixed medium-distance camera: a small round café table with a thin brass rim in the lower-left foreground with one white espresso cup on it, a long curved wooden café bench behind the table, a potted green shrub pressed from clay leaves at the right edge, and a street of cream-coloured stone buildings with balconies, windows and shop fronts receding behind. Shop signs are coloured clay shapes. The set holds no people and no cans.

Style:
Handmade plasticine claymation: every surface, including the street, buildings, sky, shrub, bench and table, is modelled clay with visible thumbprints, fingerprint ridges and tool marks, a matte clay sheen and slightly uneven hand-shaped edges.

Lighting:
Soft warm daylight key from frame left with gentle shadows, like a small tabletop set.

Composition:
Wide 16:9 frame matching a locked-off medium shot: table in the lower left, shrub at the right edge, street receding behind, pale clay sky above.

Constraints:
Quality: crisp sculpted clay detail
Negative: no people, no photograph, no live-action look, no readable text, no logos, no watermarks
```

Edit prompt, with the image bound as `@Image 1`:

```text
[Edit Goal]
Edit @Video 1. Restyle the entire café terrace, the woman and her props as plasticine claymation, using @Image 1 for the environment's medium. Keep every subject, action, prop, set layout, camera and timing from @Video 1.

[Source Video Role]
@Video 1 is the sole editing master. It defines the woman with shoulder-length dark hair in a navy jacket over a cream top, the red aluminium can in her right hand, the white espresso cup, the small round café table, the static camera, her poses and actions, and event order.

[Environment Reference Role]
@Image 1 supplies plasticine surfaces for the café terrace: the street, buildings, sky, bench, shrub and table. @Video 1 retains the place, geometry, layout and object inventory. Use no people or extra objects from the image. The only objects on the table are the white espresso cup and the red can from @Video 1, one of each, never a second or duplicated copy.

[Edit Scope]
Restyle the street, buildings, sky, wooden bench, shrub and table with the clay surfaces of @Image 1, with visible thumbprints and tool marks, keeping the source geometry and positions. The woman, her navy jacket and cream top, her small gold hoop earring, the red can and the white espresso cup are also modelled in plasticine. One person appears in the foreground; any distant passers-by in the source retain their count and positions as tiny blurred clay figures. No lettering appears anywhere, including on the can.

[Timeline Inheritance]
Every pose, gesture and contact keeps the timing and screen position of @Video 1: the can held at the start, lifted to her lips at about 0:01, drunk from until about 0:03, and set on the table by about 0:04.5. A slightly stepped stop-motion cadence still hits each of those poses on the beat.

[Content to Preserve]
Keep her identity cues, the can, the cup, the table position, the static camera and the whole performance from @Video 1.

[Style]
Plasticine claymation throughout: visible thumbprints, fingerprint ridges and tool marks, a matte clay sheen, soft warm key light on a small tabletop set, and slightly stepped stop-motion cadence.

[Audio]
Keep the source sound and its timing unchanged.
```

Candidate parameter block, only when supported:
`omni_reference_task_type: edit`,
`resolution: "480p"`, `draft: true`, `watermark: false`; omit `ratio` and `duration` only when
the destination inherits both from the source. Verify audio-preservation support
independently. Native sound needs no finishing pass when it satisfies the brief;
an exact-source lock must not be replaced by generated similar sound.

Acceptance criteria: the whole frame reads as clay while the same terrace
geometry, people, props, motion and exact timing survive. Check for reference
leakage; the environment image must not replace the source layout. No output
frame count or quality is guaranteed. If exact-source delivery needs separate
assembly, disclose it for a scoped decision rather than automatically muting or
muxing. Check audio equality, listening and visible synchronization separately.
