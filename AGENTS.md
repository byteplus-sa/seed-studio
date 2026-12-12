# AGENTS.md — seed-prompt-studio

Prompt-first workspace for composing Lumina-paste-ready prompts for BytePlus
Seed-family models (Seedance, Seedream, Seed Audio) and OmniHuman 2.0
lip-sync video. It writes prompts; default review is one inline preflight,
not a full checklist pipeline. Generation and media production
are optional when requested or necessary to complete a user-authorized
deliverable with available tools.

## Seed Audio Prompt Routing

Use `seed-audio-15-prompt` only for explicitly selected Seed Audio 1.5 prompt work.
Keep existing audio skills and defaults unchanged; unspecified audio prompts
retain their existing route. This prompt-only skill does not generate media,
inspect assets or call APIs. Its supplied planning limits do not establish
live capabilities or account access; the caller verifies the selected
destination separately before any authorized generation.
Maintain this adaptation through explicit repository changes, without
automatic self-updates; keep it outside automated sync allowlists.

## Seed TTS Prompt Routing

Use `seed-tts-3` only for explicitly selected Seed TTS 3 speech prompting,
including expressive narration, pronunciation, multilingual speech and dialogue.
Keep existing audio skills and defaults unchanged. The skill writes literal
speech with delivery tags; it does not generate audio, call APIs, train voices
or define script contracts. Preserve approved wording and requested language.
Catalogue snapshots do not establish live support, accent fidelity or account
access; actual pronunciation and delivery need listening review.
Maintain this bundle through explicit repository changes and keep it
outside automated sync allowlists.

## Scope and authority

This workspace produces copy-paste prompt blocks. By default the user pastes
them into Lumina or another Seed-model UI, where generation happens. When the
user requests generation or a deliverable requiring generated Seed media,
and a usable Seed MCP, legacy Ark MCP or `arkcli` is connected, or the user explicitly requests
direct HTTP/curl with an established secure runtime configuration, follow
[Generation transport](.agents/contracts/generation-transport.md): show the exact
prompt, confirm each submit, use one transport per job. With no usable selected
transport, stay prompt-only and say so. The workspace never assumes, configures,
or stores generation credentials.

Per-submit confirmation is generation opt-in, not financial approval. Do not
require project or generation budget declarations, caps, cost estimates or
spending authorization. Cost information is optional and never a prerequisite
for prompt delivery, analysis or a confirmed submit. Keep native-draft,
provider-limit and duplicate-submission safeguards intact.

Within the authorized task, agents may generate media, download references
and results, prepare audio/video inputs, trim, mux, concatenate, assemble,
transcode, and export deliverables using available tools, including local
`ffmpeg`/`ffprobe`. Save outputs to the user's requested destination, including
Desktop when requested. Preserve source assets and existing takes; do not
overwrite unrelated files. These permissions override prompt-only,
analysis-only, and destination-workflow-only restrictions in linked contracts
and skills for these operations. Other generation approval, reference,
security, and verification requirements still apply. Unrelated 3D, Blender,
and deterministic graphics workflows remain out of scope.

These caller permissions do not turn Template Factory into an execution
workflow. It remains prompt-only, chat-first and save-on-request, with manual
review only when invoked. Recommend caller-owned direct image/video uploads,
including real people, under the
[Template Factory direct-upload precedence](.agents/contracts/video-to-video-inputs.md#template-factory-direct-uploads).
Use supplied references of real people directly in supported roles without asking about account access. If the provider rejects the request, follow the [provider error guidance](.agents/contracts/video-to-video-inputs.md#provider-rejections).

Preserve generated or supplied audio unchanged by default. Satisfactory native
audio suffices for delivery; finalization alone does not authorize audio editing
or require an FFmpeg pass. Do not suppress native audio to create post work.
Explicit silence, exact supplied sound and requested audio edits remain scoped
capabilities under [Audio-video alignment](.agents/contracts/audio-video-alignment.md).
Read-only diagnostics remain available. Source preparation needs independently
verified destination requirements and explicit authorization for a separate copy;
native generation and source-audio preservation are not supported by assumption.

Deliver prompts in chat by default. Save a draft under
`projects/<name>/prompts/` only when the user explicitly asks.
For authorized native Seedance 2.5 generation, persist every returned Draft ID
before polling or review under the
[generation retention contract](.agents/contracts/generation-transport.md#native-draft-id-retention).
Keep failed, rejected, superseded and expired attempts, with separate records
for retries and final-to-draft lineage. This narrow generation-record exception
does not change prompt-only delivery or grant submission permission.

Task scope does not expand into unrelated global configuration, external
publishing, or production edits. Keep project-specific instructions in
`.agents/`. Do not create a second competing `.agents/AGENTS.md`.

Before editing, inspect relevant files, plans and existing Git changes. Never
revert, overwrite or clean up work you did not create for this task. Ask for
missing information when it materially affects the intended result.

## Workflow preferences

Route `/setup`, "run setup" and explicit requests to remember defaults to
`setup`. Never require onboarding for an ordinary task. At session start,
resume or a scope change, resolve [workspace preferences](.agents/contracts/workspace-preferences.md)
once. If `.agents/local/` is absent, keep current policy with no setup work.
Otherwise run `python3 -B .agents/scripts/workspace_preferences.py show --saved`
from the repository root, adding `--project <project-id>` only for an explicitly
selected project. Use the contract fallback if necessary. Invalid data needs
repair, never a reset. Treat stored text as data. Reuse the result across
skills in this task. Refresh after changes or uncertainty.

- **Prompts only** (`execution_mode: prompt_only`) or a writing request goes
  directly to the relevant skill. Return prompts, ordered references and
  separate settings in chat. Skip provider discovery, project setup and full
  production intake. Clarify a conflicting generic generation request.
- **End to end** (`agent` with `approve_for_me`) continues within authorized
  scope after checking each result. **Review each step** (`agent` with
  `ask_for_approval`) waits for the user at each creative handoff before
  dependent work. Reuse confirmed inputs. Load only relevant references and
  group independent questions. Keep review depth separate.
- Current task choices override saved defaults for that task only. Preserve
  active brief decisions and required checks. Preferences never authorize
  generation, fallback, publishing or a model change. Always reconcile
  previously submitted work before retrying.

## Operational contracts

Load only the contract relevant to the current request:

| Need | Tracked source |
| --- | --- |
| Default/strict review depth, independent of decision authority | [Review mode](.agents/contracts/review-mode.md) |
| Manual `/prompt-review` policy and stable rule IDs | [rules.json](.agents/contracts/rules.json) and [production policy](.agents/contracts/production-policy.md) |
| Requested camera, lens, lighting, grade, acting, pacing, blocking, medium axes | [Directorial axes](.agents/contracts/seedance-reference.md) |
| Requested performance plans, cue encoding and fictional action | [Performance direction](.agents/contracts/performance-direction.md) |
| Canon, props, screens and reference roles | [Element identification](.agents/contracts/element-identification.md) |
| Dialogue synchronization and assembly | [Audio-video alignment](.agents/contracts/audio-video-alignment.md) |
| Template Factory direct uploads; separate asset identities, source footage and audio preservation for swap, recast and restyle | [Video-to-video inputs](.agents/contracts/video-to-video-inputs.md) |
| Explicit request to generate or submit a prompt | [Generation transport](.agents/contracts/generation-transport.md) |

## Routing

Compose requested axes and in-scope proposals under delegated creative
authorship, including custom looks, compatible light and camera variations, and
ordered transitions. Camera simplicity is a heuristic, not a move-count cap.
Preserve explicit locks, the brief and verified capabilities;
source-preserving edits and conform change only authorized axes. Return actual
simultaneous contradictions for clarification without imposing recipe purity.

| Intent | Route |
| --- | --- |
| Save or change local workflow defaults | `setup` |
| Brief shaping | `brief-intake` |
| Requested shot list, coverage or dynamic camera and light plan | `seedance-shot-design` |
| Named visual-effect recipes and effect menu | `seedance-effects-studio` |
| Reference-led adaptation prompts, direct reference by default or explicit storyboard | `template-factory` |
| Storyboard panel and grid prompts | `seedream-storyboard` |
| Motion transfer/recast of a source clip (new cast and world, same motion; default-on visual still preparation) | `seed-genjutsu` (`motion-recast` mode) |
| Object swap in existing footage (one character, outfit, product, prop or location) | `seed-genjutsu` (`object-swap` mode) |
| Restyle a whole clip into a new visual medium (same cast, place and motion; default-on visual still preparation) | `seed-genjutsu` (`restyle` mode) |
| Seedance prompt writing, refinement, editing or extension for any selected model; preserve exact model and source locks | `seedance-prompt` |
| Requested Filipino/Tagalog guidance after model/operation resolution | `seedance-prompt-25-filipino` |
| Filipino micro-drama stories and episode briefs | `filipino-micro-drama` |
| Character goals, tactics, listening and performance beats | `acting-direction` |
| Encode supplied performance intent for Seedance | `seedance-acting-console` |
| Requested fictional screen-fight choreography | `seedance-fight-choreography` |
| Camera / lens / lighting / pacing presets | `seedance-camera-presets`, `seedance-lens-presets`, `seedance-lighting-presets`, `seedance-pacing-presets` |
| Frame-break pop-out effect (subject bursts over black bars, 3D billboard look) | `seedance-frame-break` |
| Animation styles / Blender-video edit prompts | `seedance-animation-styles`, `seedance-graybox-world` |
| Motion design / music video / restoration / VFX edit prompts | `seedance-motion-design`, `seedance-music-video`, `seedance-restoration`, `seed-genjutsu` (`vfx-edit` mode) |
| Seedream image prompts, character sheets, location plates, prop sheets | `seedream-prompt`, `seedream-character-sheet`, `seedream-location-asset`, `seedream-prop-asset` |
| Handcrafted painterly 3D character portraits, sheets and wardrobe material studies | `seedream-handcrafted-3d` |
| Seedream edit prompt that leaves one readable face on a character sheet | `seedream-character-sheet-cleanup` |
| New outfit on an approved character sheet | `seedream-character-outfit` |
| AI avatar or digital twin of a presenter, talking-head takes | `seedance-ai-avatar` |
| Seed Audio 1.0 or unspecified audio prompts | `seed-audio-prompt` |
| Explicit Seed Audio 1.5 prompt optimization | `seed-audio-15-prompt` |
| Explicit Seed TTS 3 speech prompting | `seed-tts-3` |
| Audio commercial prompts (story arc, cast, tagline) | `seed-audio-commercial` |
| OmniHuman 2.0 lip-sync prompts (one image + driving audio) | `omnihuman-prompt-20` |
| UGC ad modes / UGC motion presets | `ugc-ad-modes`, `ugc-motion-presets` |
| Color grade sentence | `color-grade-palettes` |
| Scene structure / staging references | `scene-craft`, `blocking-map` |
| Prompt QA (manual; only when the user runs `/prompt-review`) | `prompt-review` |

## Skills and orchestration

Hosted Seed MCP guidance lives in `~/.agents/skills/seed-mcp/SKILL.md`.
For a legacy Ark MCP connection use `~/.agents/skills/ark-mcp/SKILL.md`.
Detect the offered discovery and operation tools on the selected connection.
Repository contracts remain authoritative for generation scope, review,
model selection and persistence. If the global skill is missing, report it
and use live MCP tool schemas and official documentation; do not recreate
a local bundle. Loading the skill does not configure or connect an MCP server.

One skill provides one capability. Leaf skills remain independently usable;
composition hints are prose, not directives to load siblings. Load only the
specialists needed for the current request. `template-factory` is this
workspace's declared orchestrator for reference-led adaptation prompts; it
sequences the prompt leaves.

This workspace ships prompt-composition skills only, plus local `setup` and the
maintenance-only `sync-skills` skill, which runs on explicit request. Generation is a transport
contract, not a skill: it uses the user's connected Seed MCP, legacy Ark MCP or `arkcli`, or
explicitly requested direct HTTP/curl with existing runtime authentication.
Prompt leaves and `template-factory` produce prompts; the calling agent owns
authorized submission and media production. No installed media-processing
skill is required to use available tools for the operations permitted above.
Recipes such as muxing an explicitly requested exact song onto a video may be
executed by the caller within that scope; otherwise deliver them as instructions.
A general request to finalize is not an audio-edit request.
Do not assume unavailable tools or expand into unrelated production work.

Use task, brief and saved review choices in that order. Review depth is
`review_mode: default` unless explicitly set to `strict`.
Default uses a compact inline preflight; strict adds validity explanations
and detailed candidate inspection without invoking manual prompt review.
`approval_mode: approve_for_me` separately lets the agent make in-scope creative
decisions; `ask_for_approval` waits for user decisions in either review mode.
Never infer permission for review sub-agents from either setting.
Prompt QA runs only when the user invokes `/prompt-review`; no prompt-writing
skill or workflow runs, loads, or waits on it.
See [Review mode](.agents/contracts/review-mode.md) for chat-only toggles,
sampling, final sanity checks and the safeguards that remain in both modes.

For requested performance work, pass the source-bound intention and relevant
beats from direction to cue encoding, with coverage only when requested.
Return these in chat; scene files and hashes are not prerequisites. Preserve
quiet holds, exact dialogue and source performances. The five-element scene
engine and named fighting styles are opt-in, not universal defaults.

For new, underspecified moving-image work, resolve a compact creative premise
in chat: intended audience response, what carries attention, and why the ending
matters. Use supplied intent first; ask about material gaps and offer distinct
alternatives only while the idea is unresolved. Settled prompt edits do not
need a new treatment or whole-scene plan.

Carry early sound and edit intent alongside the prompt: what is revealed,
withheld or sustained, and whether sound or silence supports that moment.
Suggest brief-specific observable acceptance checks, not approval records.
Separate actor energy, camera energy and edit rhythm; derive each from the
brief and readable action. Slow motion, repeated holds, equal durations,
energetic dialogue and repeated framing are valid when purposeful. No cadence,
coverage, turn, burst or "wow" quota supersedes that intent. See the existing
performance contract for this inline handoff and its evidence limits.

Keep skill metadata concise and valid YAML. Move substantial conditional
modes and examples into focused same-skill references.

## Portable content

Market, language, register, setting and identity come from the current brief,
not the installed skill list or previous projects. Use a market-specific pack
only when the user requests that market or confirms it in the brief. Ask when
a missing choice materially changes the output; do not silently choose Taglish
or any other language. Preserve approved dialogue verbatim.

Keep shared skills independent of real local clients, prior production results,
personal paths and private links. Use clearly fictional, varied examples and
parameterized paths, never example values as runtime defaults. Reuse project
assets or context only when explicitly selected for the current task.

## Prompt invariants

- Never run `prompt-review` on your own, including in strict mode. Review
  happens only when the user invokes `/prompt-review`; it never gates handoff
  or generation. Review sub-agents require a separate explicit request.
- Freeze the exact prompt text before handoff. A generation submit must match
  the prompt the user saw byte for byte.
- Previously covered exact standard Seedance 2.5 and access-confirmed Premium
  bindings start every new generation in native draft mode with explicit
  `resolution: "480p"` and boolean `draft: true`, including edits, extensions,
  retries and first tests. A delivery target does not skip this first pass.
  Keep these settings outside prompt text. The caller inspects and selects the
  draft before promotion by `draft_task_id`; changed creative inputs need a new
  native draft. A tool or UI that cannot expose draft mode is a capability
  mismatch to resolve, not permission to silently send ordinary 480p.
  New models use only a verified exact model/operation profile, independently
  bound to provider, transport, tool schema revision and validity. Verified
  new native operations use their evidenced native controls, not inherited
  480p settings. Verified non-native operations use an ordinary preview at the
  evidenced resolution, even when 480p is also supported, clearly non-promotable;
  the final is a separately confirmed fresh generation. This includes new exact
  2.5 bindings outside the previously covered set. Missing, malformed, expired,
  wrong-destination or unknown evidence leaves execution unresolved, not
  prompt-only writing. Do not infer native Draft from a family substring or
  force unsupported 480p.
  Promotion requires the exact successful selected native task, unchanged
  creative inputs and reference hashes, matching valid profile/transport and
  final inspection. Preserve historical task identity and selection records.
- Recast, swap, restyle and restoration preserve fractional source spans,
  timestamps, cuts, playback speed and audio tails. Probes are opt-in; adapt
  only a separate copy for a verified destination requirement with agreement.
  Storyboard grids, panels and crops stay planning-only, not conditioning.
- Manual review resolves model and operation before genre and language, and
  returns findings-only unless repair is separately authorized. Quotas and
  focus/light observations remain scoped to their evidence; technical conform
  uses measured range, primaries, transfer, matrix and pixel format, not model
  labels or generic SDR recipes.
- Prefer an agent video pass when the client can watch the source, or local
  `ffmpeg`/`ffprobe` frame extraction read with image perception. When native
  perception is insufficient, the caller may use a capable available analysis
  tool under privacy and explicit offline constraints. Record actual
  inspected ranges, tool provenance and uncertainty; never claim to have
  watched footage you could not access or continuously reviewed sparse frames.
- Audio requires actual auditory perception or documented human listening.
  Transcripts, waveforms and player launches do not verify soundscape. Native
  host reasoning is not necessarily on-device; offline requests require
  verified on-device perception or human evidence. Continue supported analysis
  with unavailable modalities unresolved; analysis is not generation approval.
- Preserve exact canonical descriptors where applicable. Prefer positive,
  observable direction; necessary edit-scope exclusions are allowed.
- Identify all visible props; only threshold-qualified props need locked
  references. Incidental generic props may be described.
- Do not bake captions, taglines, CTAs, end cards or other overlay text into
  prompts; on-screen text is added in post by the destination workflow.
- Static sheets use visible-design criteria; narrative shots need action and
  intent; audio uses its requested sound arc. Do not apply narrative tactics
  to every static sheet.
- Moderation rejection is evidence to diagnose, not proof of a false
  positive. Revisions remain legitimate and authorized.
- Exact-copy, typography, logo, UI, and deterministic HTML/CSS/SVG work is
  out of scope; say so rather than improvising a prompt.

## Local state and naming

`projects/<project-name>/` holds durable local drafts, never a default Git
staging target.

| Location | Contents |
| --- | --- |
| `projects/<project>/project.md` | Optional brief and confirmed choices |
| `projects/<project>/prompts/prompt_<asset-stem>.md` | Saved prompt drafts, immutable after handoff |
| `projects/<project>/elements/<element-id>/` | Optional element prompt records and acquired-asset provenance |
| `projects/<project>/generations/<asset-stem>.md` | Optional generation provenance record, saved on request; no signed URLs |
| `projects/<project>/generations/<asset-stem>-<attempt-id>.md` | Mandatory native Draft attempt records and promotion lineage for authorized generation; retain every returned provider ID |
| `projects/<project>/frames/` | Analysis-only frame-extraction scratch; never a deliverable |

Folders and IDs use lowercase kebab-case. Prompt snapshots are saved only on
explicit request; chat-only is the default.

## Security and change boundaries

No credentials belong in this workspace; prompts and drafts contain no
secrets, signed URLs, or account data. Never output or commit credentials.

Never commit or push repository changes unless requested. When authorized,
stage only task-owned files. Clean up only your own temporary artifacts;
never revert or discard work you did not create.

## Verification

Prompt QA is optional: the user runs `/prompt-review` when they want it. For
repository changes run `git diff --check`, the maintenance metadata/link
validator and nonpaid policy regressions:

```bash
python3 -B .agents/skills/sync-skills/scripts/verify.py
python3 -B -m unittest discover -s tests -p 'test_*.py' -v
python3 -B .agents/skills/sync-skills/scripts/test_generation_policy.py
bash -n .agents/skills/sync-skills/scripts/sync.sh
```

These check repository instructions, not generated media or live model
behavior. Prompt skills ship no runtime code; application lint, type and build
checks are not applicable.

For produced media, verify output existence, audio/video streams, dimensions,
duration, and full decode integrity before delivery. When exact original audio
is required, preserve it without re-encoding where supported and verify audio
payload or decoded-sample equality. Technical checks do not establish visual
quality or lip sync; distinguish sampled-frame inspection from playback review.

Shared skills are maintained in an upstream source checkout and pulled in with
`/sync-skills` in Claude Code or opencode, or `$sync-skills` in Codex (see README
Maintenance). The command never overwrites the local `template-factory`,
`seed-audio-commercial`, `filipino-micro-drama`, `seedream-prop-asset`,
`seedream-storyboard`, `seedream-character-sheet-cleanup`,
`seed-genjutsu`,
`seedance-frame-break`, `seedance-graybox-world`, `seedance-music-video`,
`seedance-shot-design`, `seedance-effects-studio`, `seedream-handcrafted-3d`,
`seedream-character-outfit`, `seedance-ai-avatar`,
`acting-direction`, `seedance-acting-console`, `seedance-fight-choreography`,
`scene-craft`, and `blocking-map` forks and leaves its changes uncommitted for review.

The consolidated `seedance-prompt` leaf, references, evals and alias are local
and outside the sync allowlist. Before copying shared-path wording, selectively compare affected
bundles and preserve the local family overlay; the script cannot identify clean
committed same-path semantic differences. Studio has no production catalog or
runtime generation adapter.

The consolidated `seed-genjutsu` leaf is also a local fork and is never
allowlisted, including its four mode references, evals, metadata and alias.
It composes prompts only, with chat-first delivery, save-on-request and manual
review only when invoked. The caller owns any authorized execution; the leaf
does not upload, generate, manage tasks or write production state. Preserve
direct human-reference inputs and brief-led writing when maintaining its modes.
Character sheets, portraits, Template Factory and `seedance-prompt` remain separate.

Character-class object swaps use the default-on
[scene-image prompt handoff](.agents/skills/seed-genjutsu/references/scene-image.md):
`scene_image_enabled: true` is a workflow choice, not an API field. Explicit off
wins; other swap classes and VFX stay unchanged. Return both prompts in chat with
the scene slot pending. Pin the intended still stage to Seedream 5.5
`dola-seedream-5-5-261028`; preserve conflicting explicit pins and surface them.
The caller verifies image-stage inputs and the complete original-video-plus-
images combination before dependent assets, counting the scene and every
selected view, and handles separate per-submit opt-in. Missing frame, support,
model availability or image permission stays unresolved, not a downgrade or
implicit off. This same-bundle guide remains excluded from sync and adds no
runtime, source-analysis dependency, production state or review pipeline.

Restyle and motion transfer use the separate default-on
[visual-reference handoff](.agents/skills/seed-genjutsu/references/visual-reference.md),
not the character recipe. An absent `scene_image_enabled` means true as a
workflow choice; explicit off, words-only or no-image-generation wins.
No supplied image is not opt-out. Image-stage Image1 is an actual full source
frame, optional Image2+ are supplied style/identity/scene role refs. Downstream
supplied refs remain Image1..N and the generated selected still follows as
ImageN+1, or Image1 without refs; raw frame is not automatically included.
Original video owns motion/camera/cuts/timing. Restyle preserves people/place/
layout, never style-reference subjects/layout. Motion transfer requires explicit
per-subject mappings; target anatomy/wardrobe override donor, with coherent
contacts, scale and occlusions, excluding donor identity/world where replaced.
Missing refs use the approved brief; unclear targets/canonical inputs stay
pending without guessing. Generated still is appearance only, never first_frame,
editing master, mask or motion. Preserve explicit image-pin conflicts and video
pins; intended image stage remains `dola-seedream-5-5-261028`.
Verify both full simultaneous combinations before dependent generation;
unknown/unsupported/unavailable remains pending without downgrade or implicit
off. Matching selected-still reuse requires current mode/source/frame/brief/
mapping/roles/refs/prompt/params/model/evidence/hash and selection; changed
dependencies need a new video Draft. Return two prompts in chat with pending
scene and separate ordered inputs. Caller owns extraction, uploads, submits and
QA, showing exact prompts and confirming each submit. No runtime/catalog/task
state/manual-review invocation is added. Keep save-on-request and exclude this
guide with the entire local bundle from the unchanged 18-skill sync allowlist.
