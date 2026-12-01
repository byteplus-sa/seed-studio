---
name: blocking-map
description: Describe cinematic blocking, character positions and movement across shots. Use for text staging, an illustrated blocking map, or a continuity handoff. Maps are planning aids. Excludes geographic maps and software diagrams.
---

# Blocking Map

For a text staging request, give the usable direction in this response.
Name each subject, screen-relative start, facing and relevant crop. Describe
the trigger, path and endpoint in action order. A supplied frame can clarify
geography. When “left” could mean screen-left or actor-left and the difference
changes the action, clarify that coordinate and keep the settled facts.

## Illustrated planning map

Create drawing instructions when the user wants an illustrated map. Match
the supplied frame's viewpoint, crop, scale, furniture and figure positions.
Provide the diagram prompt, a planning tag such as `@staging_ATLAS_dock_s07_v1`,
the source location tag if known, and a one-line color key for the author.
Version the map when its contents change. When the user also wants a video
prompt, supply the text geometry in the same response.

### Diagram prompt

```
@Image 1 — use the attached image ONLY as the compositional guide: copy its exact framing, camera angle, crop, and the positions, poses and scale of every person — but do NOT copy its photographic look: no photo textures, no realistic lighting, no realistic faces, no colors from the image. Do NOT add anything that is not in the attached image. Do NOT complete cropped bodies — if a body part is cut off by the frame edge in the image, cut it off in the drawing. The OUTPUT is a flat schematic:
Flat minimalist technical LINE DRAWING, a staging plan for a film scene — an obviously schematic, non-photographic drawing on a white background with a very faint, thin, light-grey graph-paper grid. Figures are drawn as clean THIN OUTLINES in muted colors — NO fills, NO solid color blocks, NO shading, NO texture, NO realism, NO text, NO letters, NO labels anywhere.
Front view matching the attached image's framing exactly: [N] outline figures.
[For each figure: POSITION IN FRAME — a MUTED-COLOR outline figure, what is visible (full body / head and shoulders only / torso and arms only), pose exactly as in the image (seated / standing / head tilted back / mouth open / back to camera), facing direction, any signature prop as a simple outlined shape and exactly where it sits relative to the body.]
[Anchoring furniture/architecture as simple thin-outline shapes and where — or "no furniture, open background."]
[Background extras, if any, as tiny faint grey silhouettes, exact area of frame — or omit.]
Nothing else — no ground line, no extra props, no extra figures. Simple, readable, diagrammatic — flat 2D line drawing, minimal detail, only who is where.
```

Template notes:
- Provider-neutral serialization: bind the source to the first image slot exposed
  by the selected live tool and use its documented reference token. For Seedream,
  `@Image 1` names that ordered image input; set aspect/size in supported request
  parameters. Do not pass flags from another generation tool to Seedream.
- Muted color palette for outlines: muted blue, muted orange, muted yellow, muted purple, muted red, muted green — one per figure, maximally distinct hues, identity only.
- The frame-mismatch traps to check EVERY time before delivering: (a) bodies cropped by the frame edge must be described as cropped AND forbidden from completion; (b) head angle / gaze direction spelled out ("tilted far back, face angled up"); (c) prop height pinned relative to anatomy ("across the throat, under the chin — not the chest"); (d) anything the assistant is tempted to add that is not in the frame — don't.
- Keep the planning tag, color key, drawing and its derivatives outside the
  video prompt and reference bundle. Translate the positions into text, even
  when the drawing has been approved or a provider accepts image inputs.

## Video handoff

Bind selected production references only to their verified roles. Use stable
subject names and the approved location, appearance, medium and look. Transfer
useful geometry from a planning drawing into plain video direction. A color
or letter that identified a figure on paper has no wardrobe or styling role.

For example, Mina stands at screen left, facing the door at screen right.
She opens it and steps back to her original mark. On her nod, Jo crosses
from the threshold toward camera and stops at foreground center. Their coats
and the painted station follow the selected character and location references.

For a trajectory, describe its start, path, endpoint and trigger. For a camera
move, name the viewpoint and travel independently of the subject. A planning
tag may identify the drawing in project notes. Keep it out of video bindings.

## Check the result

For a requested drawing, compare outlines, crops, facing, gaze, prop height
and placement against the source. Keep one readable outline color per figure
and the diagram free of labels. For video, check the specified positions and
movements in the approved medium. Diagnose unintended grid lines or colors
against the actual reference list and prompt. Remove any planning-image
binding and restate the affected geometry before a separately approved retake.
Preserve intended ink contours or other features of the chosen art.

## Continuing a clip with people

Check current operation support and authorized likeness handling under the
[video-to-video input contract](../../contracts/video-to-video-inputs.md).
If the caller selects a new clip, read the previous clip's last frame for the
start marks, facing, crop and continuity. A requested diagram can document
them. Give the next clip the text geometry and its eligible selected identity,
location and prop references. Use a source frame as a first-frame input only
when its role, authorization and combination are supported. A planning map
or a derivative remains ineligible in either route. Compare both sides of
the seam for position, facing, wardrobe and light.

An independently authored production still or animated blockout has its own
selection, provenance and role under [production policy](../../contracts/production-policy.md).
Renaming a planning drawing or changing its control flag leaves its origin intact.
