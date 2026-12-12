---
name: sync-skills
description: >-
  Maintenance only: sync this repo's allowlisted prompt-composition skills
  from the upstream source checkout and leave the changes uncommitted for
  review. Run only on explicit request (/sync-skills in Claude Code and
  opencode, $sync-skills in Codex).
argument-hint: "[all | skill-name ...]"
disable-model-invocation: true
---

# Sync skills from the upstream source

Preview and update the allowlisted skill bundles from the upstream checkout
into this repo without deleting destination files. Leave all changes
uncommitted for review. This is the single source for the procedure;
Claude Code, Codex and opencode all run it.

## Scope

The allowlist lives in [scripts/sync.sh](scripts/sync.sh) — 18 skills. Never
sync:

- `seed-genjutsu` is the local prompt-composition replacement family; never allowlist
  it, its mode references, evals or alias. The retired `seedance-object-swap`,
  `seedance-motion-recast`, `seedance-restyle` and `seedance-vfx-prompt` bundles
  and aliases must not be restored. VFX is no longer allowlisted.
  The leak scan rejects retired family names in active wording and paths;
  commit-pinned GitHub source-document links remain provenance only.
  Preserve direct human-reference inputs, brief-led writing, chat-first delivery,
  save-on-request and manual-review-only behavior. Do not import production
  execution, source-mapping dependencies, runtime adapters or catalogs.
  Preserve [visual-reference.md](../seed-genjutsu/references/visual-reference.md)
  for default-on restyle/motion preparation and the distinct character
  `scene-image.md` binding order. The guides, metadata and evals stay excluded
  with the whole local bundle; never expand the 18-skill allowlist. Same-path
  upstream versions do not authorize overwriting these prompt-only handoffs.
- `seedance-prompt` is the locally maintained consolidated prompt bundle,
  including its references and evals. The retired `seedance-prompt-20` and
  `seedance-prompt-25` bundles and aliases must not be restored. They are not
  allowlisted; exact-name references to them trigger the leak scan without
  blocking the retained `seedance-prompt-25-filipino` specialist.
- `acting-direction`, `seedance-acting-console`, `seedance-fight-choreography`,
  `scene-craft` and `blocking-map` are locally maintained prompt-only craft
  adaptations. Preserve chat plans, optional frameworks, source locks and
  manual-review boundaries; do not mirror their production counterparts.
- `template-factory` and `seed-audio-commercial` — deliberate local forks
  whose content diverges upstream.
- `filipino-micro-drama`, `seedream-prop-asset`, `seedream-storyboard`,
  `seedream-character-sheet-cleanup` and `seedance-frame-break` —
  prompt-only local forks of upstream skills, with generation and orchestrator
  references removed.
- `seedance-graybox-world` and `seedance-music-video` — local rewrites that
  are newer than their upstream copies (Blender-video edit prompts; black-sync
  timing reference and rights-holder wording).
- `seedance-shot-design` and `seedance-effects-studio` — local prompt-only
  adaptations; upstream stage gates, mandatory reviews and production tooling
  must not be restored by a mirror.
- Keep `setup`, its local preferences helper and `sync-skills` outside the
  allowlist. Never copy or inspect private settings under `.agents/local/`.
- `seedream-handcrafted-3d` — local prompt-only adaptation with chat delivery,
  destination-UI settings and no bundled generation evidence.
- `seedream-character-outfit` and `seedance-ai-avatar` — prompt-only local
  forks; upstream sample, QA and provenance steps that call generation,
  voice-separation or transcription tools are removed.
- Everything under `.agents/contracts/` — locally maintained variants.
- Every skill not on the allowlist.

## What a sync keeps and what it brings back

A sync copies upstream wording verbatim, and upstream is not prompt-only.

- **Kept automatically:** each skill's `agents/` folder is never copied or
  deleted, so local-only `agents/` folders and local policy edits such as
  `policy: allow_implicit_invocation: false` in `prompt-review/agents/openai.yaml`
  survive.
- **Ownership gate:** [scripts/ownership.py](scripts/ownership.py) inventories
  whole selected bundles, including references and evals. Destination-only
  files and directories block both `plan` and `apply` with exit 6, even when
  committed and clean. Absence upstream does not establish permission to
  delete a local overlay. No sync option bypasses this gate.
- **Caught automatically:** references to tools and skills this workspace does
  not ship (`ark-mcp`, `showcase-html`, MCP tool names, `seed_understand`,
  deleted-skill names, upstream scripts), and code files inside a skill. The
  names live in [scripts/forbidden-refs.txt](scripts/forbidden-refs.txt);
  `plan` previews the count per skill, `apply` exits 4 until they are scrubbed,
  and `verify.py` fails on any that remain. Add a line to that file when
  upstream gains a skill or tool that should stay out.
- **Restore by hand:** local edits the scan cannot see, listed below.

## Local edits to re-apply after a sync

### Model-neutral overlay protection

Before applying a sync, compare the complete selected bundles, including
same-path references and evals, against the local model-neutral overlay.
The script protects dirty destinations and destination-only files, not clean
committed same-path wording differences. Stop before copying affected bundles
and use selective manual comparison and an authorized merge that preserves
these contracts; do not rely on restoring them after an overwrite.

Keep `seedance-prompt` local and outside the allowlist, including its
alias. All general Seedance callers use that consolidated leaf, preserving
the selected exact model and operation evidence. Preserve model-first manual findings-only review,
fractional source timing and audio tails, opt-in probes, restoration first-Draft
versus final settings, evidence-scoped quotas and measured-stream conform.
Do not import runtime adapters, a catalog or production/provider machinery
into Studio. Keep upstream provenance and historical records unchanged.
No dirty-source override bypasses destination or ownership protection.
Preserve custom pacing, brief-led motion design, and the edit boundary for
an explicitly requested audio change when comparing shared skill files.

### Audio-preservation overlay

Before copying affected bundles, use selective manual comparison of shared-path
skills, references and evals to preserve the local audio-preservation overlay.
Satisfactory native audio remains unchanged; finalization alone does not authorize
editing or a mandatory FFmpeg pass. Do not restore mute/extract/mux requirements,
post-bed defaults, native suppression or automatic word surgery. Keep explicit
silence, exact-song/source-tail preservation, scoped audio edits, independent
capability checks and read-only diagnostics. Preserve local contracts and manual
review rules; no production catalog or runtime adapter belongs in this workspace.
Dirty-destination and destination-only ownership guards remain in force; do not
overwrite an overlay and rely on restoring it afterward.

Prompt review is manual and isolated in both depth modes. Strict adds validity
detail and candidate inspection, not pipeline invocation. Creative approval
authority never replaces per-submit generation opt-in. After a sync, restore:

- `prompt-review`: `disable-model-invocation: true` in `SKILL.md` and the
  manual-only `/prompt-review` trigger in the description.
  Also remove upstream's `scripts/` folder and its references: this workspace
  ships no code in skills.
- `seedream-prompt`, `seed-audio-prompt`: the "Submission boundary" paragraph must not mention a
  "hash-bound prompt review" or a review stage.
- `seedance-prompt-25-filipino`: the caller-ownership sentence must not say
  "complete prompt review".
- `omnihuman-prompt-20`: the "Output" section must not tell the caller to
  pass the card through a prompt review step before generation.
- `brief-intake`: preserve independent review/approval modes, compact default
  output, mode-authorized agent choices and explicit user locks
  ([production policy](../../contracts/production-policy.md)).
- Preserve one image sample by default and proposed strict-mode comparisons;
  explicit counts win and every submit still needs confirmation. Preserve
  mandatory native video drafts and save-on-request behavior in both modes.
- Any other synced skill that gains a `prompt-review` reference: remove it.
  Only the `prompt-review` skill itself may name `prompt-review`.
- Remove inherited project/generation budget declarations, spending caps,
  cost-estimate prerequisites and financial approval gates. Preserve deliberate
  per-submit generation opt-in, manual review, native drafts, provider limits,
  duplicate-submission protection. Cost information stays
  optional. Keep external provider budget facts if present, but do not restore
  recommendations to configure caps. Timing, prompt-length, reference-count
  and panel-count constraints are not financial budgets.
- The local `seedance-prompt` and its performance reference: preserve inline intent,
  listener tasks and sustained attention without mandatory saved plans or
  review gates. `seedance-lens-presets` keeps conditional anamorphic markers,
  locked framing/medium, and separate optical and output settings.
- `brief-intake`: preserve compact premise completeness for underspecified new
  moving-image work (audience response, attention, ending), alternatives only
  for unresolved intent, and early sound/edit acceptance suggestions in chat.
- The consolidated Seedance compiler plus manual review references: retain
  brief-led body energy, readable energetic dialogue, optional failure-specific
  burst remedies, and no cadence, coverage, turn or hold quotas. Keep the
  local inline creative-comparison procedure; do not restore absent harnesses.
- `ugc-motion-presets`: keep energy and scene lengths brief-led. Preset beat
  counts and dynamics flags are not provider requirements; preserve subject
  safety, debris boundaries and a requested full arc without default compression.
- `seedance-camera-presets`: preserve source geometry for OTH and standalone POV
  without mandatory looker/reaction coverage or exception records. Keep coherent
  requested choreography beyond the default one or two moves; simplification is
  an optional failure-specific remedy. Restore matching eval expectations.
- `seedance-pacing-presets`: keep progressive-change timing and stage intervals
  source- and readability-led. Slowdown is an optional failure-specific remedy,
  not a fixed cadence. Preserve requested camera paths without a numeric move
  cap, and restore the source-timing and failure-repair evals.

The craft adoption is pinned to
[Cinema Studio PR #7](https://github.com/byteplus-sa/seed-cinema-studio/pull/7),
revision `e302ab982bc6714597983733d371e6bbbff0248c`. Future updates to these
forks require selective manual comparison, not allowlist expansion or a mirror.

## Arguments

The skill names given with the invocation, space-separated, or `all`. Names
must be on the allowlist. None or `all` syncs the full allowlist.

## Procedure

Run the scripts from the repo root. Each script is self-contained, so no
shell state has to carry between commands.

### 1. Plan

```bash
bash .agents/skills/sync-skills/scripts/sync.sh plan <names or all>
```

It checks the source (default `../ark-director`, overridden by
`SKILLS_SOURCE`), prints the source revision and this repo's working-tree
changes, validates the names, checks the source scope, and lists which skills
would change. It copies nothing.

- **Exit 1** - stop and report the error. Missing directories, symlinks in
  selected content or bundle paths, unsupported file types, file/directory
  conflicts, and inventory or rsync preview failures stop before copying.
  Excluded metadata and cache paths are not inventoried. Never sync from
  another path unless the user sets `SKILLS_SOURCE`.
- **Exit 5** — modified, staged, untracked or ignored destination paths
  intersect the selected bundles. Stop before copying anything, list the
  paths, and ask the user how to preserve or resolve that work. Both `plan`
  and `apply` refuse this state before previewing or copying bundles.
  Never automatically stash, commit, discard or overwrite it. Resolve only
  with explicit authorization, then rerun `plan`. Excluded `agents/`
  metadata and cache files are preserved and do not block the sync.
- **Exit 6** - destination-only paths have unresolved ownership. Report every
  listed path and leave the entire selection untouched. A clean committed
  overlay and an upstream deletion look the same without pinned ancestry.
  Prefer a selective manual merge that retains local files, or ask the owner
  for an explicit decision per path. Never infer deletion permission from
  approval to sync. In particular, preserve
  `seedream-location-asset/references/lighting-states-and-plates.md`.
  Rerun `plan` only after the authorized resolution; do not expand the
  allowlist, stash work, or remove files just to clear this gate.
- **Exit 3** — dirty source paths intersect the sync scope; the sync would
  copy unreviewed upstream work. The plan is still printed. List those paths
  and ask the user to confirm before applying.
- A "would bring in N reference(s)" line under a skill means upstream's copy
  of it mentions tools or skills this workspace does not ship. Tell the user
  how many skills are affected, and expect to scrub them after applying.
- Unrelated destination changes do not block a scoped sync. Leave them alone
  and distinguish them from the sync diff.

The sync copies the source **working tree**, not its committed revision.

### 2. Apply

```bash
bash .agents/skills/sync-skills/scripts/sync.sh apply <names or all>
```

After the user confirmed a dirty **source** scope, prefix `SYNC_ALLOW_DIRTY=1`.
This never bypasses the destination guard, which checks all selected bundles
before any copy. Do not edit selected bundles concurrently with the sync;
the preflight is not a lock against external editors.
The ownership inventory and checksum-based rsync dry runs complete for every
selected bundle before any write. Apply uses the same checksum comparison
without deletion flags: upstream additions and shared-path updates are copied,
but upstream removals and renames require explicit manual ownership resolution.
Each skill's `agents/` folder is left alone. The script never creates a skill
directory and never touches `.agents/contracts/`.

Shared-path wording differences still require review and the local repairs
below; this is not a three-way merge and cannot identify committed same-path
forks by ancestry. Copy-time I/O failures can leave partial updates. Stop and
inspect the diff rather than automatically retrying, restoring, or discarding
work. A successful preview is not a transaction or a concurrency lock.

After copying, `apply` scans the synced skills and lists every forbidden
reference as `file:line`. **Exit 4** means the sync is not finished: the copy is
in place but upstream wording leaked in. Do not report success.

### 2b. Scrub

For every `file:line` the scan listed, edit the skill so it is prompt-only
again: delete the reference, or reword the sentence so it describes the user's
paste-and-generate step instead of a tool call. Keep upstream's real content
changes (new rules, examples, grammar). Then restore the local edits listed
above. Delete any code file the scan flags rather than editing it.

### 3. Verify

```bash
python3 .agents/skills/sync-skills/scripts/verify.py
python3 -B .agents/skills/sync-skills/scripts/test_generation_policy.py
bash -n .agents/skills/sync-skills/scripts/sync.sh
python3 -B -m unittest discover -s tests -p 'test_*.py' -v
```

It checks that frontmatter names match their directories, that relative
Markdown links resolve, that no `.DS_Store` or `__pycache__` sits under
`.agents/`, and that no skill mentions a tool or skill this workspace does not
ship. It must report `forbidden references: 0` before the sync is done. Report
every problem it lists, and repeat step 2b until it is clean.
The repository-level regression tests check these local policy repairs and
eval-data integrity, not actual generated-media quality. They are outside leaf
skill bundles and do not expand the sync allowlist or change tool policy.
`tests/test_sync_overlay_preservation.py` runs the sync only inside temporary
Git source/destination repositories. It covers clean committed overlays,
dirty destinations, upstream-only changes, unchanged bundles, symlinks,
type conflicts and preflight failures without syncing real checkouts.

The nonpaid policy regressions check the retained submission safeguards,
absence of inherited financial prerequisites, JSON validity and eval IDs.
Representative scenarios live in
[generation-policy-evals.json](../../contracts/generation-policy-evals.json);
they describe expected behavior, not paid generation or model benchmark results.

### 4. Report

Summarize as a table: skill | unchanged / updated | files that changed. Then
include:

- The source revision hash from the plan.
- `git status --short` and `git diff --stat` so the user can review the sync
  diff directly.
- If any synced `SKILL.md` changed its frontmatter description, list those
  skills and ask whether the README skill-table row should be updated. Do not
  rewrite README rows automatically — several rows are deliberately reworded
  for this prompt-only workspace.
- How many forbidden references the scan found and that the scrub removed them
  (`verify.py` clean), and which local edits were restored.
- State that nothing was committed. If nothing changed, say so plainly.
