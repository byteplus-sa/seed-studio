# Restyle QA

Details for [restyle](restyle.md) within Seed Genjutsu.
The [entrypoint](../SKILL.md) owns scope and caller boundaries.

Enabled still selection and reuse follow
[visual-reference.md](visual-reference.md#selection-and-invalidation).
The caller inspects the actual full-scene still against frame, approved brief
and role refs before selection: same people/place/layout, complete medium
coverage, count, identity cues, contacts, occlusions, scale and lighting.
Style refs contribute no subjects/layout. Provider success is not selection;
failed or unselected images stay pending, never a first_frame/editing master/
mask/motion substitute. Missing source or canonical evidence stays pending.
Recheck both full-stage combinations and current hashes/dependencies before
reuse; changed dependencies need a new video Draft. Explicit off adds no still
QA dependency. These are caller-owned checks, not manual-review invocation.

- [Picture checks](#picture-checks)
- [Audio checks](#audio-checks)
- [Failures and repairs](#failures-and-repairs)

## Picture checks

Play the output at full speed, then step through it beside the source.
Note each item as pass, fail or not applicable.

- **Medium coverage.** Every person, prop, surface, sky and effect is in the
  style. No photographic patches, especially faces, hands and backgrounds.
- **Style stability.** Line weight, texture scale and palette hold across the
  clip and across cuts; no frame-to-frame crawl beyond the style's intended
  boil.
- **Content kept.** Subject count, screen positions, actions, key props and set
  layout match the content inventory.
- **Identity cues.** Each person keeps hair shape, wardrobe colours and
  silhouette on every appearance; anchored characters match their selected
  identity references.
- **Motion and timing.** Poses at each beat, contacts, camera path and cut times
  match the source. Stepped styles still hit beat poses.
- **No lettering.** No generated text, logos or signage copy; source text
  surfaces show abstract shapes.
- **Technical.** Clean decode and streams matching sound intent. Compare duration, frame
  timestamps, cut boundaries and playback speed with the exact source span.
  A different output frame rate does not authorize retiming. Report any
  mismatch; no blanket 0.3 s tolerance, whole-second rounding or 8n+1 guarantee.
  Any input adaptation needs a verified destination requirement, user agreement
  and a separate copy with its timing change recorded.

## Audio checks

Inspect native or explicitly assembled sound, following the
[video-to-video inputs contract](../../../contracts/video-to-video-inputs.md#audio-preservation).
No mux or repair is a prerequisite to these read-only checks.

- Preserve independent picture and sound spans, offsets and the complete audio
  tail. Do not force equal duration, pad or trim; incompatible delivery remains
  unresolved until an exact adaptation is authorized.
- Two or three sync points land on the picture.
- On-screen speech stays on the redrawn mouths. Simplified mouths in drawn
  styles still need inspection. Report visible offset; a re-voice or a new take
  needs explicit authorization.
- Listen in full; unavailable listening leaves sound quality unresolved.
  Exact-source sound requires audio payload or decoded-sample equality
  separately from audible continuity and visible mouth timing.

## Failures and repairs

Offer a scoped delta per authorized retry: wording, style reference, anchor
or route. Show the exact changed prompt and confirm each submit; rebuild
dependent still/video selection when dependencies change. Missing capability
does not authorize dropping refs, implicit off or model downgrade.

| Symptom | Likely cause | Repair |
| --- | --- | --- |
| Output stays photographic | Route A preserves pixels for this source | Probe Route B with the same style block |
| Subject redrawn but requested background surfaces stay photographic | Incomplete medium coverage in this output; wording, references or route may contribute | Name the missed surfaces in the medium lock; optionally offer an approved same-place environment image after checking its medium and geometry, or test another supported route. Preserve a no-image request |
| The scene moved to a different place (city became sea) | The prompt named a new location, or the environment image shows another place | Describe the source's own place in the environment image and the prompt; name no different location unless the user asked for one |
| Extra chair, ashtray or cup appears | The environment image holds objects the shot lacks | Name each in the Environment Reference Role as not to be used; remove them from the image |
| Hair or face colour changes toward a style frame | A style frame carries a different look | Say the source owns identity and keep hair colour in the scope; prefer an environment image to person-bearing frames |
| Faces stay photographic inside a drawn world | Face protection or photoreal anchor | Remove photoreal wording; use a medium-matched anchor |
| Layout or subjects change | Style image read as content | Tighten style-only roles and source people/place/layout locks; offer a different or omitted supplied style ref only for explicit resolution, then rebuild affected handoffs |
| Style drifts between cuts | Fragment too long or conflicting | Shorten to the medium lock; one style only |
| Extra people or props appear | Count not stated | State per-cut counts in the scope |
| Lettering appears on signs | Text surfaces not given a disposition | State abstract shapes for each text surface |
| Stepped cadence misses key poses | Stop-motion timing over fast action | Add the cadence note and name the beat poses |
