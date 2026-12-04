# Woodblock-print poster and series recipe

**Opt-in reference.** Read this only when the brief calls for an engraved
woodblock-style illustrated poster or a cohesive art series. It is a style
recipe for `seedream-prompt`; it does not install a separate skill, submit
generation, select candidates, animate, assemble a collage, or load other
skills. Deliver paste-ready prompts in chat. The caller owns current tool and
model capabilities, reference permissions, generation, and approval.

## When to apply

- Original subjects with a consistent printed visual language: folklore,
  mythology, creatures, or other flat-ink illustrated posters.
- Not for animation, collage assembly, photorealism, character turnarounds,
  or exact typography and graphic layouts.

## Read the reference as visual evidence

Extract what is actually visible: dominant pigment colors, flat versus modeled
shading, contour density, hatching, texture, scale contrast, border treatment,
and negative space. Translate those into observable directions. A reference
can guide style without importing its creature, architecture, lettering,
national setting, or signature.

For a new subject, bind the reference explicitly:

> @Image 1 supplies palette, engraved ink treatment, paper texture, and
> composition rhythm only. The subject and setting below define new content.

For an existing subject, assign its image a separate identity role and
preserve the supplied anatomy, clothing, distinguishing features, and requested
setting. Number images in their actual input order and restate each binding
where it applies. Do not assume the first input is always a style reference.

## One coherent print treatment

Use the following as an adaptable recipe when it matches the brief:

> Saturated vermilion ground, jade and turquoise cloud or wave ribbons, deep
> indigo and charcoal silhouettes, ivory highlights, delicate gold contour
> lines, and dense engraved hatching. Flat carved ink shapes, subtle print
> misregistration, fibrous aged paper, and a narrow weathered gold-paper
> border.

Describe gold as printed color unless the user requests metallic material.
Keep light as stylized pigment and edged contours; avoid accidental glossy 3D,
photographic depth of field, or plastic surfaces in a flat-print brief. Limit
texture so eyes, hands, limbs, and silhouettes remain readable.

Adapt the colors and framing to the supplied reference or user instructions.
The vermilion/jade/gold recipe is an option, not a mandatory palette. Do not
automatically add a border to borderless art.

## Subject and world

State distinguishing anatomy before ornament. Describe the head, torso, limbs,
posture, expression, and any story-defining object. Put one dominant subject
against a clear silhouette, then add the smaller landscape that establishes
its setting and scale.

Use a strong diagonal, asymmetrical pose, curling sky or wave movement, and
foreground/background scale contrast when the reference supports them.
Miniature architecture can occupy the lower third; it should support the
subject instead of competing with it. A tiny spirit can remain tiny: do not
make every folklore creature a colossal monster just to match a reference.

Ground cultural details in supplied descriptions or verified information.
Do not invent sacred meanings or label an artistic interpretation as a
definitive traditional depiction. The woodblock treatment applies to any
culture; use the folklore directions below only for the listed Philippine
subjects, and gather facts for any other culture separately.

## Keep a series cohesive and distinct

Repeat the same shared style block verbatim across the series. Keep aspect,
paper treatment, border, contour vocabulary, and intended detail density
consistent, unless the user requests variation.

Change the defining subject, pose, setting, environmental motif, and
silhouette for each poster. Motif examples: smoke and roots for a tree giant,
wings and open sky for a flying creature, coils and waves for a sea serpent.
Do not produce the same monster with recolored clothing or six nearly
identical poses. Separate posters each receive a self-contained prompt, not a
collage instruction. If the user wants an ensemble, specify the actual
arrangement and relative scale without implying multiple output files.

The number of subjects and the number of stochastic samples are different.
Return the requested number of distinct designs. Leave sampling to the caller;
its default applies only when the user has not specified a sample count.

## Prompt structure

Use relevant sections in this order; omit empty sections:

```text
Task: Create an original [subject] illustrated art poster.
References: [Actual ordered bindings, or omit for text-only generation.]
Subject: [Distinct anatomy, pose, expression, and defining object.]
Setting: [Culturally grounded landscape and scale cues.]
Style: [Shared print treatment, palette, hatching, paper, and border intent.]
Lighting: [Stylized pigment sources and edge colors.]
Composition: [Orientation, silhouette, focal hierarchy, and landscape placement.]
Constraints: [Essential anatomy, framing, opaque/transparent background intent,
and text-free artwork when appropriate.]
```

Use positive visible direction first. Add short exclusions only to prevent a
specific failure, such as a horse-headed human becoming a four-legged horse.
Exact lettering, seals, logos, and pixel geometry are added in post by the
destination workflow; do not spend generation on reproducing reference text.

## Visible-design review

Inspect each candidate for:

- Correct identity, limb count, hands/feet, connected or separated anatomy,
  and the requested object.
- Readable silhouette and focal subject at thumbnail size.
- Consistent flat ink, contour hatching, pigment palette, and paper treatment.
- Appropriate landscape details and relative subject scale.
- Complete framing, intentional border, and no accidental lettering or seals.
- Distinct subjects and compositions across the collection.

Report visible deviations. A prompt instruction is not evidence that a
generated candidate obeyed it. For a correction, preserve the source and
describe the narrow visible change required; do not silently redesign a whole
collection.

## Philippine folklore directions (optional)

Use these optional creative directions only for a requested Philippine
subject. Use the user's variant or verified cultural sources when a precise
folklore claim matters. Do not present these visual descriptors as universal
canon.

| Subject | Distinguishing visual direction | Composition motif |
| --- | --- | --- |
| Kapre | Hairy tree-dwelling giant, broad face, glowing cigar, seated in a balete tree | Roots and curling smoke above a small town |
| Aswang | Gaunt nocturnal shapeshifter with connected humanoid body and lupine features | Crouched roof silhouette, wind and moon |
| Manananggal | Female upper body with bat wings and separated lower half | Airborne silhouette above a coastal settlement |
| Dwende | Small elderly bearded spirit, salakot and staff in this interpretation | Earth mound and enormous roots establishing small scale |
| Tikbalang | Horse head and mane on a human torso, two human arms with fingers, two support legs with hooflike feet | Upright figure among bamboo and balete roots |
| Bakunawa | Long serpentine body, horned head, fangs, mane, and overlapping scales | Rising coils and waves around a luminous moon |

For these optional interpretations, keep Aswang's whole body connected and
Manananggal's upper and lower halves distinct. Render the separation as
stylized ink shapes when the brief calls for non-graphic folklore artwork.
Keep Tikbalang's human chest and arms explicit; a generic dragon or horse
description loses its identity. Do not reuse a style reference's own monster
or city.

Possible Philippine setting cues include miniature bahay na bato houses,
capiz windows, nipa roofs, coconut palms, bamboo, rice fields, coastal boats,
and river curves where appropriate. Choose only details that fit the particular
scene rather than inserting every cue into every image.

## Provenance

Adapted from the former local woodblock-poster prompt bundle, originally
ported from ark-director at revision `2f33e5531340f9f34d9334502a05d16de94a1400`.
This reference contains prompt recipes only, not rendered examples or
generation evidence.
