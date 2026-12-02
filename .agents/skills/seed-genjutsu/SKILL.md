---
name: seed-genjutsu
description: Compose source-video swap, recast, restyle and VFX prompts, with default-on Seedream 5.5 still preparation for character swaps, restyle and motion transfer. Not for new shots, character creation or production execution.
---

# Seed Genjutsu

Write a source-bound prompt package, chat-first and save-on-request. This is
one prompt-composition leaf with four modes, not a production orchestrator.
Read the selected mode and only its relevant same-bundle details.

Character-class object swaps use a **default-on** two-stage
[scene-image prompt handoff](references/scene-image.md).
`scene_image_enabled: true` is a workflow choice, not an API field; explicit
off wins. Still generation is not authorized by this default. Return both
prompts with the scene slot pending; preserve conflicting model pins for
resolution. Restyle and motion transfer use the separate frame-first
[visual-reference handoff](references/visual-reference.md): actual source
frame, optional role refs, then a selected Seedream 5.5 still for the video.
No supplied image is not opt-out; explicit off, words-only or
no-image-generation wins. Downstream supplied refs keep Image1..N and the
generated still follows as ImageN+1, or Image1 without refs. Original video
controls motion/camera/timing. Verify both full combinations before dependent
generation; missing evidence remains pending. Other swap classes and VFX
remain unchanged; character binding order stays in scene-image.md.

## Select the Mode

| Requested change | Mode | Source authority |
| --- | --- | --- |
| Replace one character, outfit, product, prop or location | [Object swap](references/object-swap.md) | Everything outside that element stays as filmed; retain contacts and occlusions |
| Rebuild cast and world around an existing performance | [Motion recast](references/motion-recast.md) | Motion, camera, cuts and timing only; assign every subject a disposition |
| Redraw the same cast and place in a new medium | [Restyle](references/restyle.md) | Content, layout, identity cues and performance stay; only rendering changes |
| Add effects, weather, relighting or a scoped dialogue/camera edit | [VFX edit](references/vfx-edit.md) | Declare may-change and must-preserve; all unmentioned content stays |

For combined changes, name each authorized scope and its locks. Explain a
sequential swap or recast alternative when several element classes change;
do not silently broaden a single-element swap or a same-place restyle.
Resolve genuine conflicts with the brief, not by enforcing recipe purity.
Templates are writing aids, not mandatory parser syntax. Keep their semantic
contracts with headings or concise inline prose as the brief requires.

## Compose

1. Use the current brief and supplied intent. Keep deliberate holds, energetic
   action, custom styles and compatible camera paths without quotas or a new
   treatment for a settled edit. Preserve exact dialogue and all explicit locks.
2. Use supplied images and clips, including real people, as direct references
   in supported roles without asking about account access. A supplied portrait
   needs no replacement sheet or identity registration to write the prompt.
   Map source and target to distinct ordered binding positions. Describe
   observed subjects without inferring personal identity.
3. Use actual inspection evidence or clearly attributed user descriptions.
   Never invent source counts, contact times, references or listening results.
   Ask for missing material facts; a provisional package can label unresolved
   slots without pretending it is ready for execution.
4. State the change, source authority, selected reference roles, preservation
   locks and sound intent. Preserve fractional source spans, frame timestamps,
   cuts, playback speed, independent audio spans and the complete audio tail.
   Probes are opt-in; no automatic trim, pad, retime or source preparation.
5. Return bindings, mode-specific facts, the paste-ready prompt, a separate
   candidate parameter block and concise acceptance checks in chat. Settings
   require evidence for the selected exact model, operation and destination;
   missing evidence leaves execution unresolved, not creative writing.
6. Revise only the requested delta. If an output is supplied, distinguish
   observed failures from hypotheses. A rejected request is evidence to diagnose,
   not permission to retry automatically or bypass a provider decision.

## Boundaries

**No uploads, no media generation, no production state and no task lifecycle.**
Do not submit, poll, promote, register assets, process media or create project
records. The caller owns authorized execution under
[generation transport](../../contracts/generation-transport.md).
Preview and promotion details in mode references describe caller-owned
handoff constraints, never actions for this skill to perform.

Keep acceptable supplied or native audio unchanged. Separate listening from
technical equality and visible sync; unavailable evidence remains unresolved.
Follow [video-to-video inputs](../../contracts/video-to-video-inputs.md) for
source roles, timing, scoped sound choices and reported provider rejections.
Planning boards, panels, crops and animatics remain planning-only; translate
their intent to text rather than binding them as video conditioning.

Manual review runs only when explicitly invoked by the user. Do not load,
run or wait for a review skill, including in strict mode. Acceptance checks
are not approval gates. Save only when the user explicitly requests a draft.

## Scope Precedence

Repository contracts and these boundaries take precedence over mode recipes,
examples and historical eval expectations. Apply the current brief and explicit
locks; inherited wording is not execution instructions. It cannot impose an
identity-registration prerequisite, mandatory probe, automatic post-audio pass,
saved record, sibling invocation or review gate. Retain historical eval payloads
as migration evidence, not current policy or proof of model behavior.
Live documentation resolves exact destination capabilities, not permission to
expand this leaf's scope.

## Separate Capabilities

`seedance-prompt` remains the general prompt authority for new shots, editing
and extensions. `template-factory` owns reference-led adaptation orchestration.
Character sheets, portrait creation and presenter/avatar work remain with
`seedream-character-sheet`, `seedream-handcrafted-3d` and `seedance-ai-avatar`.
These are caller routing hints, not sibling skills this leaf loads or invokes.
