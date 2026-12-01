# Element identification

Selection uses the independent approval mode in [review-mode.md](review-mode.md).
`approve_for_me` permits an agent to select a genuinely inspected, authorized
asset without another user confirmation; `ask_for_approval` waits. Default
review needs a concise fidelity sanity check, not the full checklist report.

Identify visible elements during draft breakdown; approve required references before dependent production generation. Static asset prompts create canon and therefore do not require that same asset to be approved already.

| Category | Treatment |
| --- | --- |
| Characters | Canonical sheet for recurring or identity-critical on-camera characters; approved descriptors for incidental people |
| Screen-only people | Lock the visible call UI; describe moving callers and dialogue in text rather than attaching their character sheets as static screen content |
| Locations | Canonical location for recurring or geography-critical spaces; scene-level direction/keyframes for incidental settings |
| Held or operated props | Identify every object, then apply the threshold below; holding an object alone does not require generating a sheet |
| Screens and text | Use deterministic HTML-entrypoint graphics for exact copy/layout; use Seedream only for synthesized screen imagery, then finish exact UI/text deterministically |
| Brand/title cards | Deterministic card for exact typography, logo, product, price, or CTA geometry; preserve source logo rights and visual design |
| Audio | Separate reusable music/SFX/ambience when the requested workflow needs them; native video audio does not require a redundant audio generation |
| Wearables | Always-worn outfit items belong in character design; scene-variant wearables are separate assets when consistency is needed |

## Prop threshold

A branded, recurring (two or more shots), or story-critical object needs a
**locked reference**. Generic one-off cups, pens, food, or background furniture
can be directed in text. A scene-level keyframe is sufficient for a one-off
composition that needs visual review. Do not invent a new generation requirement
merely because an object is visible.

A locked reference is an approved local asset with a content hash — not
automatically a Seedream generation. Prefer acquisition over generation for
real brands and products (see below).

Held/operated canonical props remain separate from the character sheet. Reference only assets actually used by the shot; preserve exact canonical identity descriptors where applicable. Record unresolved required assets and defer their dependent generation.

## Emotional function

A story-critical prop, set piece or location may also carry an emotional job:
what the audience must feel when they see it. Record it as an optional
`emotional_function` in the element manifest and let it drive the design: fit,
scale, height, weight, texture, age and pattern. For example, a box sized so a
hand fits it tightly and reads as trapped, a high-backed chair that makes its
sitter read as a chess piece, or a room whose walls feel close because of a
near-black palette and one central ring on the floor. The field is a design
brief, not an identity descriptor: it never replaces the canonical identity
descriptors and never by itself makes an incidental object pass the prop
threshold. Branded and acquired assets keep their real design; their emotional
job is carried by framing and light instead.

## Brand, logo, and product acquisition

When the brief authorizes a real brand, logo, packshot, or labeled product:

1. **Reuse** an existing project asset if its content hash still matches the
   needed identity.
2. **Acquire** an official or authorized web/pack shot/logo when no usable local
   file exists — download into `projects/<project>/elements/<element-id>/`, keep source copies under
   `refs/` when useful, and record provenance (source URL, download time,
   SHA-256) in the element manifest and/or `PROVENANCE.md`.
3. **Promote** the acquired file to the canonical asset name
   (`prop_…`, `screen_…`, `card_…`), set `source: web_download` or
   `user_supplied`, `generation: none`, and record a mode-authorized
   `selected_variant` / `approved` decision after inspection.
4. **Generate with Seedream only** when no usable real asset exists, the user
   requests a stylized or fictional substitute, or acquisition is blocked.

Do not invent a fake packshot or logo with Seedream when a downloadable official
or authorized reference is available. Trademark and rights remain with the brand
owner; keep acquired assets local to the production unless publishing is
explicitly authorized. Unknown or unauthorized brands stay de-identified in
analysis and may use placeholder descriptors until the user supplies or
authorizes real identity.

Acquired brand/product assets have no generation-bound prompt. They still
require mode-authorized selection before dependent prompts depend on them.
Neither mode invents rights or replaces an explicit user-selected asset.

## Exact-graphics boundary

Exact copy, typography, logo placement, UI, price/CTA treatment, safe areas,
product order, and repeatable poster geometry are **out of scope in this
workspace**: deterministic HTML-entrypoint graphics are not a capability here.
Treat such elements as out of scope instead of improvising a prompt, and do not
ask the model to render them.

Use Seedream for synthesized photography, characters, locations, illustration,
materials, or expressive textures. If a deliverable needs a generated base
beneath exact copy and graphic geometry, the selected text-free image is the
prompt deliverable and deterministic finishing happens outside this workspace;
the generated layer keeps its prompt and review evidence here. If both a
white-background model reference and transparent delivery cutout are needed,
author and label them as separate prompts. Never globally remove white from a
product image when that would erase labels, highlights, or internal white
details.

## Reference footage and brand-ad inspiration

Obtain decodable media and inspect timestamped frames, adjacent frames or
playback before borrowing visual or motion choices. Transcripts, scripts and
articles are not picture evidence; sound requires actual auditory perception
or documented human listening. Keep uninspected ranges unresolved and respect
privacy and explicit offline constraints.

Inspiration-only footage stays on the inspection path. Translate observations
into original direction without binding the source or its frames. Route an
authorized adaptation or remake to `template-factory`: direct source-video
reference by default, storyboard only on explicit request. Before dependent
assets, verify rights, selection and the complete simultaneous input combination.
Unknown rights do not authorize source conditioning or a silent mode switch.

Source footage defines only its selected timing, motion or staging role, not
automatic canon. Brand acquisition still governs locked logos and packshots.
Boards and their derivatives remain planning-only. Preserve source masters;
only separately approved derivatives may change source spans or formatting.

## Reference eligibility

Storyboard grids, panels, crops and board-derived frames are planning material.
Carry their approved staging, motion and continuity into video prompts as text.
Selection, clean-up or a new hash does not make them video conditioning inputs.
For a bound still or blockout, verify independent production origin, rights,
selection, current source hashes and support for the exact reference role.
Boards may still reference prior panels when authoring the board itself.
