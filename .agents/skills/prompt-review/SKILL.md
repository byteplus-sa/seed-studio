---
name: prompt-review
description: >-
  Manual review (/prompt-review) of BytePlus Seedance, Seedream, and Seed Audio
  prompts inline, with explicit model, operation, change
  contract, and request hash. Return rule findings and complete or incomplete
  status, findings-only by default. Repair only on a separate explicit request.
  Use for video, VFX, Filipino dialogue,
  image/character/location/prop/UI/card/storyboard prompts, music, SFX, or ambience.
  Runs only when the user invokes /prompt-review. Exclude
  manifest-only edits, generated-media review, and frozen snapshots unless
  re-review is explicitly requested.
disable-model-invocation: true
---

# Prompt Review

Detailed review only when the user invokes `/prompt-review`. Neither
`review_mode: default` nor `review_mode: strict` invokes this pipeline.
The caller checks validity and returns the prompt without waiting on review.
Approval authority is separate: `approve_for_me` does not request this review.
Run detailed review inline. Delegate only when the user explicitly requests a
review sub-agent, not because strict mode or general parallelism is enabled.
Review is findings-only by default, including unfrozen drafts. Repair requires
separate explicit authorization; the main agent fixes only eligible drafts
within that scope under the frozen snapshot boundary below.

## Core concept

```
User invokes /prompt-review on one or more prompts
  → resolve model and operation first, then language and requested axes
  → load the matching review checklist from references/review-checklists.md
  → review inline (delegate only if explicitly requested)
  → record findings (issues by severity with suggested fixes)
  → main agent reports findings; repairs only under separate explicit scope
  → re-review only the changed prompts if any fixes were applied
```

## When to trigger

Only when the user invokes `/prompt-review`. Never run it merely after writing
a prompt, on a strict-mode setting, or as a step of another workflow.

Do not trigger for:
- Generated-media viewing (this workspace delivers prompts only; outputs are
  reviewed in the destination workflow).
- Manifest or scene definition edits (those are production metadata, not prompts).
- Prompts that have already been frozen as prompt snapshots unless the user explicitly
  asks to re-review a frozen snapshot.

## Frozen snapshot boundary

Classify every input as an unfrozen draft, frozen/handed-off snapshot, or
unknown before any repair. Use the caller's state and handoff evidence, never
filename inference alone. If state is unknown, review findings-only and ask
before editing; do not assume a saved file is still an editable draft.

Re-review of a frozen input is findings-only. Preserve its original bytes,
path, request hash, prior reviews and selection history, regardless of finding
severity. A request to re-review is not authorization to repair or overwrite it.

Repair requires separate explicit authorization for a new version. Keep the
original unchanged, use a distinct unused destination only when saving is
authorized, and bind the new review to the new request hash. If that destination
already exists, stop and ask instead of replacing it. Return a revised chat
package without writing files when persistence was not requested.

## Creative-quality comparisons

For requested skill evaluation or alternative-draft assessment, read
[Creative Quality](references/creative-quality.md). Use brief-specific semantic
rubrics and evidence-backed blind comparisons. This offline assessment is
separate from production approval and does not require provider submission.

## Explicit review input

Collect `prompt_type`, `model`, `operation`, `language`, `requested_axes`,
`may_change`, `must_preserve`, and `request_sha256` alongside the complete prompt,
ordered reference roles/hashes, and capability evidence. The request hash covers
the semantic submitted request, not just its prompt. Missing dispatch or request
evidence leaves a production review `incomplete`; request it from the caller.
Filename/content inference is a draft-only fallback with an explicit warning.

Within this user-requested review only, apply `acting.plan_bound` to authored
performances and `fight.readable_exchange` to authored staged fights. Follow
[Performance direction](../../contracts/performance-direction.md) and the
bundled checklist. A plan may be inline; missing material intent is incomplete,
not permission to invent source evidence or require a production scene file.

For an unfinished new moving-image idea, identify missing audience response,
attention and ending purpose before judging its direction complete. Offer
alternatives only to resolve an open premise. Settled prompt edits do not need
this exercise. Assess supplied sound/edit intent and observable acceptance
suggestions without requiring final audio assets or a production registry.
Body energy, camera energy and edit rhythm follow the brief: quiet holds and
energetic dialogue are both valid when their required evidence is readable.
Missing evidence remains unresolved; no cadence, coverage, turn or burst quota
substitutes for that judgment.

Resolve model and operation first. An unknown model permits a provisional
creative assessment, but capability and production review remain incomplete.
Seedance creative wording comes from `seedance-prompt`; special syntax and
controls require exact operation and destination evidence. Do not infer 2.5 from language,
genre, filename or 4K delivery. For the same request, use generation rules for generate, 2.5 edit rules for a
2.5 edit, recast rules for a 2.5 recast (motion transfer), restyle rules for a
2.5 restyle, legacy VFX rules for a supported 2.0 edit, and extension rules for
extend. Language and named-axis checklists are additive only when applicable.
A localized change contract overrides generic preservation heuristics for items
under `may_change`; keep all `must_preserve` items unchanged.

## Prompt type detection

Use explicit input first; filenames below are fallback hints, not authority:

| Prompt type | File prefix | Checklist source |
|---|---|---|
| Seedance video, any selected exact model | `prompt_sNN_shNNN_tNN_vNN.md` | `seedance-prompt`; apply only the evidenced model/operation checklist |
| Seedance 2.5 edit | explicit model + edit operation | Seedance 2.5 edit section |
| Seedance 2.5 object swap | explicit model + edit operation replacing one element | Seedance 2.5 edit section (object swap items) + `seed-genjutsu/references/object-swap.md` |
| Seedance 2.5 recast (motion transfer) | explicit model + recast operation | Seedance 2.5 recast section + `seed-genjutsu/references/motion-recast.md` |
| Seedance 2.5 restyle | explicit model + restyle operation | Seedance 2.5 restyle section + `seed-genjutsu/references/restyle.md` |
| Seedance VFX (video-to-video edit, legacy path) | `prompt_sNN_shNNN_tNN_vNN.md` | `seed-genjutsu/references/vfx-edit.md` |
| Seedance Filipino dialogue | explicit selected model and operation, then language | Selected model/operation section + applicable Filipino language guidance |
| Seed Audio (dialogue/music/SFX/ambience) | `prompt_dlg_*`, `prompt_mus_*`, `prompt_sfx_*`, `prompt_amb_*`, `prompt_mix_*` | `seed-audio-prompt` |
| Seedream image generation | `prompt_concept_*`, `prompt_sNN_kf*` | `seedream-prompt` |
| Seedream character sheet | `prompt_char_*` | `seedream-character-sheet` |
| Seedream location asset | `prompt_loc_*` | `seedream-location-asset` |
| Seedream prop asset | `prompt_prop_*` | `seedream-prop-asset` |
| Seedream screen UI reference | `prompt_screen_*` | `seedream-prompt` (general image rules apply) |
| Seedream brand/title card | `prompt_card_*` | `seedream-prompt` (general image rules apply) |
| Seedream storyboard | `prompt_sNN_kf*`, `prompt_storyboard_*` (multi-panel) | `seedream-storyboard`; `template-factory` (storyboard prompts) |
| Seedance music video | `prompt_sNN_shNNN_tNN_vNN.md` (song-driven) | `seedance-music-video` |

Deterministic HTML-entrypoint screens, cards, posters, product layouts, and
overlays are out of scope in this workspace and have no generation prompt; they
stay outside this table. Review only a generative image layer; deterministic
results are produced outside this workspace.

The "Checklist source" column is a provenance label only — this skill never loads
a sibling; the applicable checklist is always read from this skill's own bundled
`references/review-checklists.md`.

Language and genre are additive after the model/operation dispatch. A 2.0
Filipino prompt gets the 2.0 base and applicable language guidance, not 2.5
parameters. Review inline; explicit delegation alone permits a sub-agent.

UGC intermediate outputs (hooks, scripts) are reviewed at **Stage 1** (before
composition into a final Seedance prompt). The final composed Seedance prompt is
reviewed at **Stage 2** against the selected model/operation + Universal checklists. UGC
compliance audit runs **before Stage 1** — if it returns CRITICAL, stop the pipeline.

## Workflow

### Step 1 — Collect prompts to review

Review the prompts the user points to: pasted text, named `prompt_*.md` files, or
the prompt blocks most recently delivered in chat. If it is unclear which prompts
are meant, ask. Read each file to get its full text.

If the prompts have not been saved to files (drafted inline in chat), extract the
prompt text from the conversation. Save a snapshot only when the user asks for one.

Record each input's state and original request hash in the review context.
Pass the frozen snapshot boundary to reviewers; reviewers return findings only
and never modify inputs. Missing input text remains incomplete, not permission
to create or overwrite a snapshot.

For Seedance prompts, run the [quick pre-check](references/author-self-check.md)
before dispatching the sub-agent. It covers ten recurring findings, such as
descriptor drift, raw/baked state, camera end times, shot density, trim points,
and audio brackets, and usually saves a re-review round.

### Step 2 — Detect prompt type and load checklist

For each prompt:
1. Resolve its explicit model, operation, prompt type, and requested axes; use
   the table only for a warned draft fallback.
2. Read the corresponding section from `references/review-checklists.md`.
3. Also load the complete [Universal checklist](references/review-checklists.md#universal--all-prompts),
   including its model-independent performance and staged-fight criteria. Include their
   applicability guards so static assets and preservation-only edits are not
   treated as new performances.

### Step 3 — Review inline or delegate on explicit request

Review inline unless the user explicitly requested a review sub-agent. The
reviewer uses:
- The full text and explicit review input for each prompt being reviewed.
- The request hash, change contract, reference evidence, and applicable rule IDs.
- The applicable checklist section(s) from `references/review-checklists.md`.
- The complete [Universal checklist](references/review-checklists.md#universal--all-prompts),
  including applicability guards; the policy summary below is not a substitute.
- Clear instructions on what to check and how to report.

**Batching strategy for explicitly requested delegation:**
- All prompts of the same type → one sub-agent reviews them all in one pass.
- Prompts of different types → spawn one sub-agent per type, run in parallel.
- Maximum 5 sub-agents concurrent.

**Delegation mechanisms (host-agnostic):**

Only for explicitly requested delegation, use a mechanism the host provides:

- **OpenCode CLI (non-interactive):**
  `opencode run -m <review-model> "<worker prompt>"`
  Pass the prompt text and checklist inline. Capture stdout for findings.
  (`<review-model>` is the host's configured sub-agent model, not a hard-coded ID.)

- **Host Task / sub-agent tool:**
  Delegate each review batch as a separate task with the prompt text and checklist
  embedded in the task prompt.

- **Fallback (no sub-agent mechanism):**
  The main agent runs the review itself using the same checklist and findings format.
  Do not skip the review — just run it inline.

### Step 4 — Prepare a delegated review

Only when delegation was explicitly requested and a worker is available, fill
the [worker template](references/delegated-review.md) with the applicable
checklists and frozen input. Include the complete [universal checklist](references/review-checklists.md#universal--all-prompts)
and its applicability guards. Check every item in the checklist. Do not skip items.
Inline review continues directly to findings.

### Step 5 — Receive and triage findings

If a sub-agent returns an empty, truncated, or content-free result (or findings
without a complete hash-bound record per prompt), record `reviewer_status:
incomplete` and retry the same batch once (max 1 retry).
If the retry is still unusable, run the review inline against the same
checklists. If evidence is still missing, retain incomplete status and report it
to the user; never treat an empty sub-agent result as passed.

When the sub-agent returns findings:

1. **Read all findings** for each prompt.
2. **Triage by severity:**
   - CRITICAL issues — report unresolved; repair needs explicit authorization.
   - MAJOR issues — report unresolved. A user-requested creative change requires a new
     applicability decision and review, not a fake pass.
   - MINOR issues — surface to the user; do not repair opportunistically.
3. **Deduplicate** — if multiple sub-agents found the same issue (e.g., a universal
   principle violation), merge into one finding.
4. **Cross-check** — if the sub-agent flagged something that you believe is actually
   correct, verify against the skill file before dismissing.

### Step 6 — Apply fixes

Only after a separate explicit repair request, apply the frozen snapshot
boundary to each input independently:

1. Frozen or unknown-state inputs stay findings-only; report unresolved issues
   without editing them. Severity never overrides immutability.
2. For an explicitly authorized new version, create a separate revised package
   and review its new request hash. Never transfer the original's approval or
   selection to it. Preserve the original and check it remains unchanged.
3. For an unfrozen draft within the repair scope, apply only targeted fixes.
   Keep chat-only drafts in chat; do not create files without a save request.
   Edit an existing draft file only when file editing is in the user's scope.
4. Preserve structure and formatting, and report which drafts or new versions
   changed separately from the frozen originals that were only reviewed.

### Step 7 — Re-review changed prompts (if any fixes were applied)

If any CRITICAL or MAJOR fixes were applied, re-review the changed prompts:
- Review the changed prompt inline, or delegate if the user's explicit review
  delegation still applies.
- Confirm the fixed issues are resolved and no new issues were introduced.
- If new issues appear, fix and re-review again (maximum 2 re-review rounds).
- If issues persist after 2 rounds, surface to the user for a decision.

### Step 8 — Report to the user

Missing inputs, unchecked required rules or incomplete references make the
review incomplete. Re-review of a frozen input is findings-only.

For findings-only inputs, report findings as unresolved rather than "fixed".
Distinguish a complete review with failures from an incomplete review. A frozen
snapshot with blocking findings is NEEDS ATTENTION and remains unchanged; a
separately reviewed new version never replaces its historical result.

```text
Reviewed snapshot: <file or chat version>
Coverage: complete | incomplete (<unavailable inputs or checks>)
Open findings by severity: <critical>, <major>, <minor>
Findings: <source evidence and recommended change for each open issue>
Outcome: ready | needs attention | incomplete
```

For an authorized repair, identify the new version, list its changes and
report the rechecked outcome. Count a finding as resolved only for a version
in which the correction was verified.

## Multi-prompt review

When reviewing multiple prompts (e.g., all prompts for a scene's shots):

1. Group prompts by type.
2. Review each type inline; only explicit delegation uses sub-agents.
3. Review all prompts of the same type in one pass.
4. Collect all findings, deduplicate, and apply fixes only to eligible drafts
   or separately authorized new versions. Frozen inputs remain findings-only.
5. Re-review only the prompts that had CRITICAL or MAJOR fixes applied.

This is efficient because:
- Same-type prompts share the same checklist — one sub-agent loads it once.
- Explicitly delegated batches may run in parallel without blocking each other.
- The main agent only re-reviews prompts that actually changed.

## Universal directing principles

This is a policy summary, not the checklist dispatched to the reviewer.
Include the complete [Universal checklist](references/review-checklists.md#universal--all-prompts)
in every worker payload.

The workspace policy owner is the tracked production contract, with stable
rule IDs in `../../contracts/rules.json`. The bundled checklist provides
modality-specific review guidance, not a competing source of workspace policy.
Its source metadata is `references/rule-provenance.json`; bundle integrity
validation detects unreviewed checklist changes.

Check declared applicability before applying a heuristic: narrative shots need
observable events and intent; static character sheets, location plates, UI,
product references, music beds, SFX, and ambience do not need a story obstacle.
Static assets need composition and visible-consistency checks. Prefer positive
observable direction; concise technical exclusions and explicit preservation
constraints are permitted. Supported parameters are checked against the selected
tool/mode, and exact screen text remains an output-QA requirement.

## Element completeness review

In addition to checking prompt quality, the sub-agent **must** review the
complete set of prompts for a scene or project against the **Element
identification checklist** in AGENTS.md. This is a separate pass from the
per-prompt quality review — it checks whether the plan or prompt set is
*missing* elements that should exist, not whether existing prompts are
well-written.

### How to run the element completeness pass

When the sub-agent receives a set of prompts for review, it also receives:

1. The beat structure / scene description for each shot.
2. The full Elements table from the project's `project.md` or plan (if
   available).

The sub-agent walks every beat of every scene/shot and checks whether every
required visible element has a corresponding reference. Incidental objects
do not automatically require a sheet, and generated native sound does not
require a separate library asset. Canonical inputs may be unresolved during
draft breakdown; dependent production submission requires their evidence:

| Check | What to look for |
|---|---|
| On-camera characters | Do recurring or identity-critical on-camera characters have approved canonical references, while incidental people use approved descriptors? For screen-only callers, lock the visible call UI and describe moving callers/dialogue in text; do not attach character sheets as static screen content. |
| Locations / settings | Do recurring or geography-critical spaces have approved canonical location references? Incidental settings may use scene-level direction or keyframes; a distinct transitional or screen-only setting alone does not require a location sheet. |
| Props (held/operated) | Do branded, recurring, story-critical objects and scene-variant wearables have an approved `prop_` reference? Incidental objects may remain text-only; always-worn outfit items stay in the character sheet. Is independently relevant packaging accounted for? |
| Screen / UI surfaces | Does every phone screen, laptop screen, tablet, monitor, signage, or text-heavy surface that shows specific content have a `screen_` reference? |
| Brand / title cards | Does every ad/scene that needs a brand end card, lower third, or logo plate have a `card_` image defined? |
| Audio assets | Does every explicitly separate or reusable audio asset have a defined source? Native full-soundscape generation does not require separate sound-bed assets. |
| Costume variants | If a character wears a different outfit in different scenes, is the variant noted or generated as a separate prop sheet? |

### Reporting element findings

The sub-agent reports element completeness findings in a separate section:

```text
### Element Completeness Review

#### Missing elements
1. [CRITICAL] <Element description> — appears in <ad/scene> beat <timestamp>
   but a required canonical reference is missing; fidelity cannot be verified.
   Suggested action: Generate a <char_/loc_/prop_/screen_/card_> reference.

2. [MAJOR] <Element description> — referenced in <ad/scene> but not in the
   Elements table. May need a dedicated sheet.

#### Element coverage
- Characters: <count> defined, <count> referenced, <list any gaps>
- Locations: <count> defined, <count> referenced, <list any gaps>
- Props: <count> defined, <count> referenced, <list any gaps>
- Screen UIs: <count> defined, <count> referenced, <list any gaps>
- Title cards: <count> defined, <count> referenced, <list any gaps>
- Audio assets: <count> defined, <count> referenced, <list any gaps>
```

### Severity for element findings

- **CRITICAL:** A required identity/product/text reference is absent from a
  production request, preventing its fidelity requirements from being checked.
  Resolve the required input before dependent submission.
- **MAJOR:** An explicitly required production input is insufficiently defined
  to check its requested quality or continuity. Incidental people/settings and
  native sound do not become missing-reference findings solely from visibility.
- **MINOR:** An element could enhance the production but isn't strictly
  required (e.g. ambient SFX library for a quiet scene).

## Reference file

The consolidated review checklists for all prompt types live in:
`references/review-checklists.md`

Load the relevant section(s) when constructing the sub-agent prompt. The reference is
organized by prompt type with a table of contents at the top for quick navigation.

## Compose with other skills

- After a prompt passes, return its snapshot path (if one exists), request hash,
  reference bindings and review result to the user; generated-media review
  happens in the destination workflow.
- For end-to-end production coordination, say so: it is out of scope in this workspace.
- This skill is user-invoked only and stands alone; it does
  not call generation tools itself.
