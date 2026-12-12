# seed-prompt-studio

> A prompt-first workspace for composing **Lumina-paste-ready prompts** for BytePlus / Volcano Engine Seed models — **Seedance** (video), **Seedream** (images), and **Seed Audio** (audio) — plus **OmniHuman 2.0** lip-sync prompts.

This repository ships agent skills, not generation tooling. You describe what you
want, the agent composes a production-grade prompt from the skill libraries and
hands you a copy-paste block for the Lumina UI. Want a second opinion? Run
`/prompt-review` yourself; neither review mode invokes it automatically.

Generation is optional. With Seed MCP, legacy Ark MCP or `arkcli` connected, an explicit
generation request submits the exact prompt you saw after you confirm each
submit's model, ordered references and parameters. This is generation opt-in,
not financial approval: no project budget, cap, estimate or spending
authorization is required, and cost information is optional.
Creative approval is separate from generation opt-in.
Direct HTTP/curl is also supported when explicitly requested
and secure caller-managed runtime configuration already exists; it is never an
automatic fallback. Without a usable selected transport or generation request,
the agent stays prompt-only. The agent never stores credentials. Prompt skills
do not execute media work; the caller retains the root contract's permission
to produce explicitly authorized deliverables with available tools. See
[`generation-transport.md`](.agents/contracts/generation-transport.md).

Satisfactory native audio can be delivered unchanged. Finalization alone does
not authorize audio editing or require an FFmpeg/post-audio pass. Do not mute
native sound to create post work. Explicit silence, exact supplied songs and
requested audio edits remain scoped capabilities; read-only diagnostics and
listening remain distinct from editing. Native generation and source-audio
preservation require exact destination evidence, not a model-family assumption.
See [Audio-video alignment](.agents/contracts/audio-video-alignment.md).

Hosted Seed MCP guidance lives in `~/.agents/skills/seed-mcp/SKILL.md`.
For a legacy Ark MCP connection use `~/.agents/skills/ark-mcp/SKILL.md`.
Detect the offered discovery and operation tools on the selected connection.
Repository contracts remain authoritative for generation scope, review,
model selection and persistence. If the global skill is missing, report it
and use live MCP tool schemas and official documentation; do not recreate
a local bundle. Loading the skill does not configure or connect an MCP server.

## Choose a workflow

Run **`/setup`** or say **"run setup"**. Pick how you want to work and where
to remember it. Skip setup to keep the normal workflow.

| Choose | What happens |
| --- | --- |
| **Prompts only** | Get paste-ready prompts, ordered references and settings in chat. |
| **End to end** | The agent chooses passing creative results and continues through the work you authorized. |
| **Review each step** | The agent recommends a choice and waits for you before the next creative stage. |

Try **"Remember review each step for this workspace"** or **"Use agent mode
for this task only."** You can also set review depth, speed, language, style,
prompt detail and model suggestions separately. Confirmed defaults stay in
ignored `.agents/local/` files in this checkout. A named project can override
them. Setup leaves active briefs untouched and never grants permission to
generate or publish. See [workspace preferences](.agents/contracts/workspace-preferences.md)
for storage, supported systems and safe fallback.

Seed Studio still shows the exact package and asks before each submission.

## Review modes

Say **"use default review"** for the fast path or **"use strict review"** for
detailed checks. Chat-only work needs no configuration file. For saved projects,
set these independent fields in `project.md` frontmatter:

```yaml
review_mode: default
approval_mode: approve_for_me
```

`default` uses one inline preflight and a final sanity check: no full prompt
review report, repeated creative approvals or automatic three-image set.
`strict` adds validity explanations and detailed candidate inspection, but
does not invoke `/prompt-review` or gate handoff. Native video drafts remain
mandatory in both modes. Neither changes
who decides: `approve_for_me` selects in-scope creative choices, while
`ask_for_approval` waits for you. Explicit choices, scope,
privacy and publishing boundaries remain in force.
See [Review mode](.agents/contracts/review-mode.md).

## What this is / is not

| This repo **is** | This repo **is not** |
|---|---|
| Prompt composition skills for Seed-family models | A generation pipeline — you paste prompts into the destination UI, or opt in to a confirmed submit through your own Seed MCP, legacy Ark MCP or `arkcli`, or explicitly requested direct HTTP |
| An optional, user-invoked review (`/prompt-review`) | A renderer — static and motion graphics are out of scope |
| Chat-first delivery of paste-ready prompt blocks | A bundled media editor or 3D tool; authorized caller-owned media work uses available tools, not prompt leaves |
| Optional local prompt drafts under `projects/` | A production canvas — no stage machinery, no task registry |

## How it works

Previously covered exact standard Seedance 2.5 and access-confirmed Premium
bindings start every new generation in native draft mode:
`resolution: "480p"` plus boolean `draft: true`, not plain 480p. The caller
inspects and selects the draft before a separately authorized promotion by
`draft_task_id` to the delivery resolution. This includes edits, extensions
and creative retries and does not make prompt review automatic. New models use
their independently verified exact model/operation profile, provider, transport,
tool revision and validity. Verified non-native operations use a supported
ordinary preview labeled non-promotable; unknown controls block execution, not
creative prompt writing. Model names do not establish Draft or 480p support.
Promotion requires the selected successful native task, unchanged creative
inputs/reference hashes and matching unexpired profile, followed by final inspection.

For authorized generation, the caller saves **every returned native Draft ID**
before polling or review, including failed, rejected, superseded and expired
attempts. Each retry has a separate local record; finals retain their own IDs
and the selected source Draft ID. See
[Native Draft ID retention](.agents/contracts/generation-transport.md#native-draft-id-retention).
Prompt-only work remains chat-first and save-on-request.

All Seedance prompts use `seedance-prompt` without changing the selected model.
Its 2.5-based conventions retain useful 2.0 continuity and revision practices;
API controls require exact-model and destination evidence. Manual
review resolves model/operation before genre/language and returns findings only;
repairs need separate authorization. Source edits preserve fractional timing
and audio tails, with shorter probes only on explicit selection.

```mermaid
flowchart LR
  A[Brief or directed request] --> B[Prompt skill composition]
  B --> D[Copy-paste block in chat]
  D --> E[Paste into Lumina]
  D -.->|you run it, optional| C[/prompt-review/]
  D -.->|on request| F[(projects/&lt;name&gt;/prompts/)]
  D -.->|on request, usable selected transport| G[Confirm, then submit]
```

1. The agent routes your request to the relevant skill (grammar, presets,
   dialogue, acting, sheets, audio) and composes the prompt.
2. You receive one copy-paste block — prompt text, ordered reference bindings,
   and the parameter block. Paste it into Lumina.
3. Optionally, run `/prompt-review` to check a prompt against the workspace rule
   catalog. It remains manual in both modes and never gates handoff.
4. Drafts are saved locally only when you ask for them.

## Skills

| Skill | Summary |
| --- | --- |
| **setup** | Remember prompts only, end to end or review each step for this workspace or a named project. |
| **brief-intake** | Shape intent-led briefs and treatments; preserve confirmed decisions. |
| **prompt-review** | Manual user-invoked review of Seedance, Seedream and Seed Audio prompts; review sub-agents require a separate explicit request. |
| **template-factory** | Prompt-only video adaptations with direct source reference by default or an explicit storyboard; ordered inputs and evidence-limited handoff, no uploads or generation. |
| **seedance-prompt** | Consolidated 2.5-based composition, references, edits and extensions with useful 2.0 continuity and revision practices; flexible shot staging and sound ownership, selected models and source locks preserved, no execution. |
| **seed-genjutsu** | Source-video prompt composition in object-swap, motion-recast, restyle and vfx-edit modes; default-on Seedream 5.5 still handoffs for character swaps, restyle and motion transfer, with distinct binding orders and explicit off. Source locks, role refs, contacts, style recipes and scoped effects. Chat-first, save-on-request, manual review only; no uploads, generation or task lifecycle. |
| **seedance-prompt-25-filipino** | Opt-in Filipino dialogue support preserving approved words and requested language, register, code-switching and subtitle choices; separate accent notes, listening-based pronunciation review and opt-in separate lip-sync audio. |
| **filipino-micro-drama** | Opt-in Filipino-market micro-drama stories and episode briefs with genre formulas and cultural context, preserving approved words and requested language, register, code-switching and subtitle choices. Story material only. |
| **acting-direction** | Return source-bound performance plans in chat: goals, tactics, listening, triggers and readable consequences. |
| **seedance-acting-console** | Encode supplied performance intent as concise Seedance cues without repeating scene analysis. |
| **seedance-fight-choreography** | Plan requested fictional screen fights with stable actors, prop ownership and readable exchanges; no generation or real-world instruction. |
| **seedance-animation-styles** | Write Seedance animation prompts for claymation, needle felt, wood puppets, toy miniatures, rubber hose, painterly 2D, cubist ink, stylized 3D, silicone creatures, and wax crayon. |
| **seedance-frame-break** | Write Seedance 2.5 frame-break pop-out prompts: two fixed black bars with the subject's limbs drawn over them, four timed break-out stages, product-hero variant, failure repairs, and a user-run acceptance check. |
| **seedance-shot-design** | Plan requested shot coverage, camera moves, lens intent and motivated lighting; preserve fixed formats and confirmed axes. |
| **seedance-effects-studio** | Compose a selected visual effect from a 45-entry recipe menu, with reference roles, parameters, post needs and evidence limits. |
| **seedance-camera-presets** | Turn a named camera move (dolly, pan, orbit, crane, tracking, handheld, FPV, aerial, bullet time, dolly zoom, whip pan, one-take, static) into a drop-in Camera block. |
| **seedance-graybox-world** | Write Seedance edit prompts for Blender-rendered videos (playblasts, graybox/previz, finished renders); change appearance while preserving Blender's motion, camera, and timing. |
| **seedance-lens-presets** | Translate a lens, focal length, aperture, or sensor request into a canonical visible-result phrase for Seedance prompts or Seedream style. |
| **seedance-lighting-presets** | Translate a named lighting setup into a canonical Seedream `Lighting:` recipe and a matching Seedance visual-style lighting phrase. |
| **seedance-pacing-presets** | Describe a hold, change of pace or cut in the timing the brief calls for. |
| **seedance-motion-design** | Write Seedance motion-design prompts; storyboard panels stay planning-only and exact typography/UI stay in post. |
| **seedance-music-video** | Develop track-informed music-video treatments with intentional escalation, restraint, repetition or counterpoint and optional evidence-based synchronization. |
| **seedance-restoration** | Write Seedance video-to-video restoration prompts that remove grain, noise, scratch lines, dust, and flicker from aged footage while preserving the shot. |
| **seedream-prompt** | Write Seedream prompts for synthesized or edited imagery; exact typography, pricing, CTA, product grids, and logos are out of scope in this workspace. |
| **seedream-character-sheet** | Write structured Seedream prompts for three-panel character sheets and identity references — the face anchors Seedance uses. |
| **seedream-handcrafted-3d** | Write prompt-only Seedream packages for handcrafted painterly 3D portraits, character sheets and tactile wardrobe studies, with separate identity, costume and style reference roles. |
| **seedream-character-sheet-cleanup** | Write a Seedream edit prompt that removes the head from the full-body panels so the close-up is the only readable face; non-destructive, with an acceptance checklist. |
| **seedream-character-outfit** | Write a Seedream image-to-image prompt that changes the outfit on an approved character sheet while face, hair, build, layout and lighting stay identical; change contract, residual-original guard, garment-photo and accessory patterns, and outfit QA. |
| **seedream-location-asset** | Write structured Seedream prompts for cinematic location assets and reusable environment sheets. |
| **seedream-storyboard** | Write Seedream storyboard prompts from one hero panel to a multi-panel continuity board: sketch-default single-image grid or separate images, element binding, geometry and continuity contract, revision prompts. |
| **seedream-prop-asset** | Write prop and product identity-sheet prompts: acquisition first, front/back by default, identity-critical side views, continuous background and one canonical state. |
| **seed-audio-prompt** | Write structured Seed Audio 1.0 prompts for full-soundscape audio generation including dialogue, music, SFX, and ambience. |
| **seed-audio-15-prompt** | Repository-managed, prompt-only optimization for explicitly selected Seed Audio 1.5 speech, soundscapes, visual-script conversion and stem separation; no API execution. |
| **seed-tts-3** | Author explicitly selected Seed TTS 3 speech with sentence-level tags, pronunciation guidance, multilingual passages and stable dialogue turns; no API calls or audio generation. |
| **seed-audio-commercial** | Compose dramatic, story-driven audio commercial prompts with a five-act arc, multi-character voice profiles, and commercial SFX/music patterns. |
| **seedance-ai-avatar** | Prepare a presenter avatar and write lip-synced Seedance 2.5 talking-head prompts using a portrait or character sheet, a timbre-only voice clip, 1:1 and 9:16 templates, and take QA. |
| **omnihuman-prompt-20** | Write OmniHuman 2.0 lip-sync prompts for one image plus one driving audio track: speaking state, camera end states, ordered gestures, group-shot speaker choice, long-audio segmentation, input checks and symptom fixes. |
| **ugc-ad-modes** | Write hooks, scripts and Seedance prompts for nine ad modes using supplied product facts, audience objections, supported claims and accurate CTAs. |
| **ugc-motion-presets** | Turn a named UGC motion preset (Atomic, Outfit Switch, Eating Zoom, Yacht, ...) into a canonical Seedance prompt block with reference bindings, duration, and constraint flags. |
| **color-grade-palettes** | Compose requested or delegated custom palette sentences, preserving ungraded conform and source locks. |
| **blocking-map** | Describe positions and movement in words. Make an illustrated map when requested and keep it outside video inputs. |
| **scene-craft** | Write and audit scenes using an explicitly selected framework; the five-element engine is optional, not a universal defect gate. |

Character swaps use [scene-image prompt guidance](.agents/skills/seed-genjutsu/references/scene-image.md)
with `scene_image_enabled: true` by default, a workflow choice rather than an API
field. Explicit off keeps the direct-view recipe. The enabled package contains
the Seedream 5.5 (`dola-seedream-5-5-261028`) still prompt and dependent video
prompt with a pending scene slot, not a generated or approved image. Preserve
conflicting explicit pins for resolution. Original video owns motion/camera/
timing, `@Image1` target identity and `@Image2` scene appearance only; additional
views start at `@Image3`. The caller verifies both stages' complete inputs before
assets and handles separate per-submit opt-in. Missing frame, capability, model
availability or image permission remains unresolved without downgrade or skip.
Other swap classes, VFX, audio policy and the 18-skill sync allowlist are unchanged;
this guide remains part of the excluded local prompt-only bundle.

Restyle and motion transfer use
[visual-reference preparation](.agents/skills/seed-genjutsu/references/visual-reference.md)
with the same default-on workflow choice. Explicit off, words-only or
no-image-generation wins; **no supplied image is not opt-out**.
Image-stage Image1 is the actual full source frame; optional Image2+ are
supplied style/identity/scene role refs. Downstream supplied refs keep Image1..N,
then the generated selected still is ImageN+1, or Image1 without refs. Raw frame
is not automatically included. Original video owns motion/camera/cuts/timing;
still is appearance only, never first_frame, editing master, mask or motion.
Restyle keeps people/place/layout and ignores style subjects/layout. Motion
uses explicit per-subject mappings, target anatomy/wardrobe over donor, and
excludes replaced donor identities/world. Missing refs use the approved brief;
unclear targets/canonical inputs remain pending without guessing.
Both prompts stay in chat with a pending scene and separate ordered inputs.
Pin intended stills to `dola-seedream-5-5-261028`, preserve explicit pin conflicts
and video pins, and check both full combinations before dependent generation.
Unknown/unsupported/unavailable stays pending without downgrade or implicit off.
Reuse only a matching selected still with current mode/source/frame/brief/
mapping/roles/refs/prompt/params/model/evidence/hash and selection; dependency
changes need a new video Draft. Caller owns extraction, uploads, submits and QA,
showing exact prompts and confirming each submit. No runtime, catalog, task
state or review invocation is added; save only on request.

## Contracts

| Need | Source |
| --- | --- |
| Default/strict review depth and independent approval authority | [`.agents/contracts/review-mode.md`](.agents/contracts/review-mode.md) |
| Prompt review policy and stable rule IDs | [`.agents/contracts/rules.json`](.agents/contracts/rules.json), [`.agents/contracts/production-policy.md`](.agents/contracts/production-policy.md) |
| Camera, lens, lighting, grade, acting, pacing, blocking, medium axes | [`.agents/contracts/seedance-reference.md`](.agents/contracts/seedance-reference.md) |
| Performance plans, cue handoffs and optional manual checks | [`.agents/contracts/performance-direction.md`](.agents/contracts/performance-direction.md) |
| Canon, props, screens and reference roles | [`.agents/contracts/element-identification.md`](.agents/contracts/element-identification.md) |
| Dialogue synchronization and assembly | [`.agents/contracts/audio-video-alignment.md`](.agents/contracts/audio-video-alignment.md) |
| Source footage, selected identity references and audio preservation for swap, recast and restyle | [`.agents/contracts/video-to-video-inputs.md`](.agents/contracts/video-to-video-inputs.md) |
| Optional generation via Seed MCP, legacy Ark MCP or `arkcli` or explicitly requested direct HTTP | [`.agents/contracts/generation-transport.md`](.agents/contracts/generation-transport.md) |

## Repository structure

```
seed-prompt-studio/
├── AGENTS.md                       # workspace contract for agents
├── CLAUDE.md -> AGENTS.md          # symlink so Claude Code loads the same contract
├── .agents/
│   ├── contracts/                  # prompt-only policy, axes, descriptors, rule IDs
│   └── skills/                     # 41 prompt-composition skills + setup + sync-skills
├── .claude/skills/<skill> -> ../../.agents/skills/<skill>   # per-skill symlinks for Claude Code
├── .opencode/command/
│   └── sync-skills.md              # opencode /sync-skills wrapper around the shared skill
└── projects/                       # local drafts (save-on-request; never a default Git staging target)
    └── <project-name>/
        ├── project.md              # optional brief
        └── prompts/                # saved prompt snapshots
```

## Maintenance

`seed-tts-3` is adapted from a user-supplied consolidated prompting bundle.
Its catalogue snapshots retain provenance without internal-only links.
It is maintained manually outside automated sync allowlists; existing audio
defaults and generation permissions are unchanged.

Shared skills are maintained in an upstream source checkout. Run the sync from
any supported agent to sync the 18 allowlisted skill bundles into this repo:

| Agent | Command |
| --- | --- |
| Claude Code | `/sync-skills` |
| Codex | `$sync-skills` |
| opencode | `/sync-skills` |

All three run the same procedure in
[`.agents/skills/sync-skills/`](.agents/skills/sync-skills/SKILL.md), which only
runs when invoked explicitly. The local `template-factory`,
`seed-audio-commercial`, `filipino-micro-drama`, `seedream-prop-asset`,
`seedream-storyboard`, `seedream-character-sheet-cleanup`,
`seed-genjutsu`,
`seedance-frame-break`, `seedance-graybox-world`, `seedance-music-video`,
`seedance-shot-design`, `seedance-effects-studio`, `seedream-handcrafted-3d`,
`seedream-character-outfit`, `seedance-ai-avatar`,
`acting-direction`, `seedance-acting-console`, `seedance-fight-choreography`,
`scene-craft`, and `blocking-map` forks and all contracts are locally maintained and are never overwritten by a
sync. The command previews
changes, asks before copying unreviewed upstream work, and leaves the result
uncommitted for review. A scoped run — `/sync-skills seedream-prompt` — syncs
one skill only. A sync leaves each skill's `agents/` folder alone and scans the
result for references to tools and skills this workspace does not ship, stopping
until they are scrubbed. The sync source defaults to a sibling checkout at
`../ark-director` and can be relocated with `SKILLS_SOURCE`.

Performance craft was selectively adapted from
[Cinema Studio #7](https://github.com/byteplus-sa/seed-cinema-studio/pull/7),
merged revision `e302ab982bc6714597983733d371e6bbbff0248c`. The adaptation
preserves manual review, chat-first plans, existing generation authorization,
native draft settings and protected prompt-only forks. It does not install
Cinema production stages, a task registry or third-party source archives.

The consolidated leaf and its `.claude/skills/seedance-prompt` alias remain local
and outside the sync allowlist. Retired version-specific prompt bundles are
not syncable, and references to them trigger the forbidden-reference scan.
Model-neutral same-path references
and evals require selective manual comparison before copying; existing dirty
destination and destination-only ownership guards remain in force.
Studio introduces no runtime adapter or production catalog. Historical task,
selection and upstream provenance records are preserved. Conform is not a
creative grade: it requires measured range, primaries, transfer, matrix and
pixel format, with unknown or conflicting metadata unresolved.

The local `seed-genjutsu` bundle and alias are never allowlisted. Its four
modes consolidate only the former swap, recast, restyle and VFX prompt bundles;
they do not import production execution or source-mapping machinery.
Character sheets, portrait creation, Template Factory and `seedance-prompt`
remain separate. Future family updates require selective manual comparison,
preserving direct human inputs, brief-led writing and the existing sync guards,
including both `scene-image.md` and `visual-reference.md` local guides.

## License

Repository-authored code and documentation are licensed under the
[MIT License](LICENSE). Third-party components and assets retain their own
licenses and notices; this license does not relicense those materials.
