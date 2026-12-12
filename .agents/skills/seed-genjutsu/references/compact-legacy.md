# Compact Legacy

Details for [vfx-edit](vfx-edit.md) within Seed Genjutsu.
The [entrypoint](../SKILL.md) owns scope and caller boundaries.

- [Alternative: compact format](#alternative-compact-format)
- [Structure patterns (quick reference)](#structure-patterns-quick-reference)
- [Seedance 2.0 input limits (reference)](#seedance-20-input-limits-reference)

## Alternative: compact format

The heading-based structure above is the primary format. For simpler edits or
when the user wants plain-text output, use this compact format instead.

**Output rules:** Plain text — no bold, no headers, no bullets inside the
prompt, no code blocks. A short label above each prompt (e.g. `Hook_2 · Variant
1 — Through the clouds`) is fine; the prompt body stays plain text.

**Compact declarations:**

```text
@source: Original <clip name> — <who/what is in it: subject, wardrobe, setting, action>. Preserve <identity, face, wardrobe, performance, framing, camera and motion> exactly; <what to change>.
@creature: Reference photo of a real <animal> — <fur / face / anatomy notes>. Appearance and fur/skin texture reference only; ignore the photo's background and lighting, do not use it for the environment.
```

**Compact specs line:**

```text
Photoreal. <aspect, default 16:9>. <duration — match the source clip>s. <look / grade>. NON-IP — generic <creature/design>, not based on any brand or character. <unchanged source sound and any explicitly requested sound changes>.
```

- Match the source runtime by default. Extend only when a payoff needs room,
  and say why.
- NON-IP guardrail belongs in the specs line whenever a creature, armor,
  vehicle, or character design is added.
- Keep native or supplied sound unchanged. Add effects, music or narration only
  within explicit scope; do not discard locked layers or require audio finishing.

**Compact skeleton:**

```text
@source: ...
@creature: ...            (only if a texture reference is used)

Photoreal. 16:9. <N>s. <look/grade>. NON-IP — generic <X>. Keep source sound unchanged.

<Continuous shot, same framing as source. Preserved performance. The transformation, with physics and plate interaction. Any timed camera move with semantic + numeric anchor. Lock-down clause: face and identity unchanged; everything else identical to the source.>

Audio: <unchanged source sound and any explicitly requested sound changes>.
```

## Structure patterns (quick reference)

- **Add-element:** `@source (preserve all, add effect)` → `specs + NON-IP + sound locks` → `continuous shot, preserved performance, effect igniting/creeping with plate interaction, subject unfazed` → `lock-down clause` → `requested sound`.
- **Environment-swap:** `@source (preserve subject + vehicle + rig + motion, replace world)` → `specs + grade for the new world` → `continuous shot from the same rig, new world streaming past with parallax, relight to match or relight-all` → `lock-down` → `SFX`.
- **Creature-on-landmark with timed zoom:** `@source` + `@creature (texture ref)` → `specs + NON-IP + sound locks` → `continuous locked shot, giant photoreal creature integrated on the landmark, subject delivering to camera` → `at ~T / on the line "…", smooth push-in keeping the landmark in frame, creature turns to camera` → `lock-down` → `requested sound`.
- **Prepended reveal intro (transform + outward move + preserved performance):** `@source (preserve subject + performance + lip-sync + framing, add element on landmark, prepend a telephoto intro)` + `@creature (texture ref)` → `specs + NON-IP + sound locks` → `open tight/telephoto on the added element in isolation for the intro beat, hard or smooth zoom-out at ~T landing on a 100% match of the source composition, then the preserved take plays with exact lip-sync to the quoted line while the added element continues behind` → `budget check (intro + remaining = total)` → `lock-down` → `requested sound`.

## Seedance 2.0 input limits (reference)

Images ≤ 9; videos ≤ 3 items, total ≤ 15s; audio ≤ 3 MP3s, total ≤ 15s; total
mixed inputs ≤ 12; generation duration 4–15s. A source clip plus a
texture-reference photo fits easily. If a request needs more inputs than
allowed, flag it and say what to prioritize.

> **Seedance 2.5 alternative**: Historical standard 2.5 guidance described
> 30 images / 10 videos / 10 audios and 30s generation for
> `dreamina-seedance-2-5-260628`. Preserve the selected model; exceeding an
> evidenced limit leaves the request unresolved, not permission to switch.
> Any alternative remains unselected until authorized and verified for the
> exact model, operation and destination. `seedance-prompt` owns the general
> prompt package for either selected binding.
