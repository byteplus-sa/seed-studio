# Generation transport (optional)

Load this contract only when the user explicitly asks to generate, submit, run,
or render a prompt. Every other request stays prompt-only: deliver the
block in chat.

## Modes

| Mode | When | Result |
| --- | --- | --- |
| Prompt-only (default) | No generation request, or no usable transport | Copy-paste block for Lumina |
| Prompt + generation | The user asks for generation and a transport is usable | Exact package shown to the user, then a confirmed submit and job status |

Composition is identical in both modes. Generation never changes how a prompt is
written; it only adds a submit step after the prompt is delivered.

Confirmation is per-submit generation opt-in, not financial approval. Do not
require a project or generation budget, spending cap, cost estimate or spending
authorization. Cost information is optional. Missing pricing never blocks
prompt delivery or an otherwise valid, confirmed submit. Provider limits still
apply; report actual rejections without bypassing them or recommending cap setup.

## Detect the transport

Detect from the session; never assume, and never ask for, read back, print or
store credentials. Authentication belongs to existing caller-managed runtime
configuration; this workspace never configures it.

1. **Connected MCP**: discover tools on the selected connection, including
   deferred tools. Connection names and host prefixes can vary. Match the
   discovery and operation tools on the same connection.
   - Hosted Seed MCP offers `ark_list_models`. Start a new workflow with
     `{"input": {}}`. Match the selected exact model or service and the
     operation's live schema. For video, look for `seedance_create_task`
     and `gen_task_get` for status. Use the live input envelope. Keep model,
     reference roles and native Draft controls explicit when required by the
     repository. Discovery alone does not establish account access.
   - Legacy Ark MCP offers `ark_job_capabilities`. Use its returned operation
     support and matching live submission and status tools. Keep the arguments
     and task identifiers specific to this connection.
   - A catalog without the required operation, an unavailable control, or a
     tool on a different server cannot complete the binding. Keep the prompt
     usable and resolve the gap with the caller before submitting. For an
     existing task, use its original connection and status tool.
2. **arkcli**: `command -v arkcli` succeeds and the profile is authenticated.
   Use the `arkcli-auth` skill to check status and the `arkcli-gen` skill for
   `arkcli +gen`; do not hardcode flags here.
3. **Explicit direct HTTP/curl**: use this route only when the user explicitly
   requests direct HTTP or `curl` generation. Check that `curl` is available,
   and that an existing caller-managed runtime configuration provides the
   documented endpoint and authentication. Verify the current official API
   contract for the requested model and operation before constructing the
   payload; do not copy transport-specific fields from another client. Never
   put credential values in prompts, shell arguments, logs or repository files.
   If no secure runtime authentication mechanism is established, stay
   prompt-only and report the missing configuration; do not request secrets.
4. **Multiple available**: prefer the compatible connected MCP for ordinary generation requests
   (structured submit/get/cancel and durable artifacts). Use arkcli when the
   user names it or the selected MCP cannot do the job. An explicit direct HTTP request
   selects `curl`; it is never an automatic fallback.
5. **No usable selected transport**: stay prompt-only, say generation was not
   attempted, and describe the missing transport or runtime configuration.
   Run auth or configuration flows only if separately asked.

Use one transport per job. Do not fail over mid-job: a failed or timed-out
submit may still have created a task, so check job status before any retry.
For an asynchronous direct HTTP operation, capture the provider task ID from
the response and poll that same ID using the documented status endpoint. For
a synchronous operation, use the returned result and request identifier when
available; never invent a task ID or polling endpoint. Reconcile ambiguous
responses before repeating a submit. A timeout does not prove the operation
failed or that no job was created.

## Preflight and authorization

Follow [review-mode.md](review-mode.md). Review depth and approval authority are
separate. Default needs a single inline request preflight, not a checklist
report. Neither approval mode authorizes submission: creative selection
does not replace the exact-package confirmation below. Strict mode does not
invoke manual prompt review or require a review record.

Previously covered exact standard Seedance 2.5 and access-confirmed Premium
bindings use native draft mode for every new generation: explicit
`resolution: "480p"` and boolean `draft: true`. This applies to first tests,
edits, extensions and creative retries, as well as probes, regardless of review
depth or delivery resolution. Never substitute ordinary 480p for their native draft mode.
If the selected transport cannot expose it, resolve the capability mismatch or
stay prompt-only; do not silently drop the flag.

**Current 2.6 routes.** Regular `dreamina-seedance-2-6-261215` and Flash
`dreamina-seedance-2-6-flash-261215` use ordinary generation only. Omit
`draft` entirely, including false, and never use `draft_task_id`. Verify
the exact operation, output and access on the chosen route. Flash needs
project-specific access evidence beyond discovery. Keep explicit pins and
the existing unpinned default. Future Draft and promotion support must each
be verified separately.

New exact model/operation bindings, including other 2.5 variants, use only a
verified profile independently bound to provider, transport, tool schema revision
and validity. New native operations use their evidenced native controls.
Use a confirmed direct final without a preview only when verified policy
permits. A required or requested ordinary preview uses the evidenced
resolution, even when 480p is also supported. Label it non-promotable. Do not
infer native Draft from a family substring or force unsupported 480p.
Missing, malformed, expired, wrong-destination or unknown evidence leaves
execution unresolved, not prompt-only creative writing.

After the caller inspects and explicitly selects a successful native draft,
verify promotion support and the provider deadline before preparing
promotion using its `draft_task_id` and supported output settings. Require the
exact selected task, unchanged reference hashes and creative inputs, matching
valid model/operation/profile/transport and final inspection. Preserve historical
task identity and selection records; relabeling cannot make an ordinary task native.
Confirm
promotion separately; it is another generation request. Do not resend or change the
prompt, references, duration, ratio or audio settings during promotion. A
creative change requires a new native draft. Inspect the final output again.
Record every returned native draft task ID durably under
[Native Draft ID retention](#native-draft-id-retention), not only in chat.
Retention is not selection or permission to promote.

For verified ordinary previews, do not add an unsupported draft flag or promote
their task ID; a final is a separately confirmed fresh generation with its own
supported settings and final inspection.

1. The user has been shown the exact prompt and the ordered references.
2. The submitted prompt and reference order are byte-identical to what the
   user saw. Any change means showing it again.
3. Show a submit summary and wait for an explicit yes: transport, model,
   operation, native-draft/test/promotion stage, duration/resolution/count,
   and ordered references. Count every variation. Approval covers that submit
   only, including retries and promotion; it is not a financial approval.
   Optionally include known cost information, without requiring a price lookup
   or treating an unknown price as zero.

## In scope

- Seedance, Seedream, and Seed Audio generate, edit, and variation jobs.
- Job polling, cancel, and fetching a result reference for the user.
- Uploading reference files the user selected for this generation, without
  repeating authorization for each file. Respect offline/privacy constraints.

## Still out of scope

- Unrequested provider administration, 3D generation and Blender. Authorized
  local trimming, muxing, assembly and export use the existing permissions in
  the root workspace instructions; this contract does not retract them.
- Exact-copy, typography, logo, UI, and deterministic HTML/CSS/SVG work.
- Bulk or unattended generation loops. Submit what was confirmed, then report.
  Retries, variations and promotion each require their own confirmation.

## Native Draft ID retention

**Save every returned Seedance native Draft ID before polling, downloading,
review or another submission; do not wait for success or selection.** This
includes native 480p attempts returned with failure or moderation rejection.
Apply this to future attempts only; do not backfill or rewrite historical jobs.
The calling agent owns these records for authorized generation; prompt leaves
stay chat-first and do not submit or manage tasks.

1. Resolve a project destination and create a unique local attempt record at
   `projects/<project>/generations/<asset-stem>-<attempt-id>.md` before submission.
   Use a distinct, safe lowercase kebab-case attempt ID and exclusive creation;
   never derive a filename from an unvalidated provider response. Keep resolved
   paths inside the project. If no destination can be resolved or written,
   resolve that before submitting. This minimal record does not require saving
   an authored prompt file or creating a production registry.
2. Record the exact model, operation, transport/connection, UTC submission time,
   native controls, prompt SHA-256, effective parameters, ordered reference
   hashes and roles, and available capability/profile identity. Unavailable
   values stay explicitly unknown. Local attempt IDs are not provider task IDs.
3. On the first response containing a provider task ID, persist the exact value
   as `provider_task_id` immediately and read back the record to verify it.
   Save the ID before interpreting optional status fields; invalid status
   metadata must not discard it. A missing or blank ID leaves
   `submission_unknown` for reconciliation on the original transport; never
   invent an ID or substitute a request ID. A definitive no-task rejection
   remains a failed attempt with no provider ID, not a fabricated Draft.
4. Never clear or replace a returned provider task ID. Keep
   failed, cancelled, rejected, superseded and expired attempts, including
   independent variants and retries. Append timestamped provider/review
   observations and selection decisions; retain earlier observations. Each
   authorized retry or creative revision has a new attempt ID and a separate
   record. Serialize writes per record and use atomic replacement while
   preserving all prior content; concurrent attempts never share a file.
5. A promotion has its own attempt record and its own returned provider ID.
   Store `params.draft_task_id` as the selected original provider Draft ID,
   plus the source attempt record, and link the final back from that source.
   Preserve the source ID and earlier final attempts. Keep actual provider
   expiry separately from local save time; unknown expiry requires verification,
   not an inferred fresh promotion window. Retention is not promotion permission:
   successful selected native state, unchanged inputs, valid capabilities and
   separate submit confirmation remain required.

A save failure stops further polling, review and submission. Report the local
attempt and known provider ID for recovery, inspect the persisted record and
retry only the local save of that same ID; never regenerate to repair persistence.
A process crash between a provider response and its local save still needs
reconciliation. Resume the same task after poll timeouts. A prompt pasted into
an external UI produces no observable ID here: do not claim it was captured;
ask for the actual returned ID and selected destination when recording that run.

Never persist credentials, account data, signed URLs or raw responses. Store
sanitized identifiers, hashes, statuses and durable artifact references only.
Recording a job does not authorize a download, generation, retry or promotion.

## Results and records

Report task id, status, and the result reference in chat. Native Draft attempts
and their promotion lineage must be saved as above. Other generation provenance
remains optional: on explicit request, write a record to
`projects/<project>/generations/<asset-stem>.md` with the actual transport/connection, model, provider task or request identifier when available,
date, and the prompt file. Keep historical transport labels intact. Never store signed URLs,
keys, or account data. Download media only when asked.

A moderation rejection is evidence to diagnose. Revise only legitimately,
show the changed prompt, and confirm again before resubmitting.
Never disguise restricted inputs or infer unlimited retry scope.
