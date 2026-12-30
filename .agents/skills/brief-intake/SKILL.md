---
name: brief-intake
description: Shape a creative brief in chat. Use for a brief interview, shared direction across prompts, or an inline mini-bible. Hand off footage inspection; skip intake for routine prompt edits.
---

# Brief Intake

Translate intent into a usable creative direction. Genre is context, not a
lookup key that selects a look. Preserve the user's existing creative choices
and authorization; distinguish recommendations from confirmed decisions.

## When to use

Use during project development, when a brief needs sharpening, or when the user
requests recommended directing choices. This leaf capability writes a brief or
proposal; it does not invoke other skills or generate media. A routine prompt
edit goes directly to the prompt skill unless the user asks for an interview.

## 1. Read intent and constraints

Read the supplied brief and existing confirmed decisions first. Use these as
reading cues, not questions to send in bulk:

| Input | Question it answers |
| --- | --- |
| Audience and context | Who sees it, and where or under what viewing conditions? |
| Intended reaction | What should the viewer feel, understand, remember, or do? |
| Central visual idea | What specific event, contrast, image, or recurring action carries that reaction? |
| Story/product truth | Which supplied facts, characters, relationships, and claims must remain accurate? |
| Constraints | Runtime, format, available references, delivery needs, forbidden changes |
| Tone/genre references | What useful quality is being borrowed, and which convention should be avoided? |
| Confirmed decisions | Which axes and identities are already accepted? |
| Where the feeling lives | Which channels carry the intended feeling: performance, sound, light, framing, edit, literal effects or a combination? |
| Source bible | Is there a source text, script, brand book or prior canon whose lines and details must survive every stage? |
| Quality bar | Whose reaction is the bar: a named person, the user's own taste, or a past version of the user? |
| Sound plan | Is the deliverable silent, on-camera dialogue, ambience or score, and is a separate sound bed acceptable? |
| Look | Is this preservation/conform, a requested look, or delegated art direction that can propose a custom palette, lens or capture-format look? |
| On-screen copy | Which captions, title, CTA or end card should be listed separately for post? |

When a tone or genre reference is a **concrete brand video ad or other footage**
(URL, campaign name, or user-supplied file) meant for visual or motion
inspiration, record it under constraints or creative intent and **hand off** —
this skill does not fetch or analyze media. Downstream work needs media the
reviewer can actually inspect, preferably a decodable local copy. Prefer an
**agent video pass** when the client can watch it, or **local frame extraction**
(`ffmpeg`/`ffprobe`) read as images, with measured timing and timestamped
evidence. Inspiration-only use stays inspection-only. Route authorized
adaptation prompts through `template-factory`, using direct reference by
default or storyboard on explicit request, with no uploads or generation.

When native perception is insufficient, the caller may use an available
capable analysis tool under the user's privacy and offline constraints.
Do not require uploads or tool setup for analysis the host can already perform.
A local CLI does not prove on-device inference; explicit offline work requires
verified on-device perception or human evidence. Audio needs actual auditory
perception or documented human listening. Transcripts, scripts and article
write-ups can support words or claims, but cannot replace visual inspection or
establish soundscape. These are handoff requirements, not tool calls by this leaf.

**Interview before drafting when the answer would change the work.** In an
underspecified brief, separate what the user supplied, what they have asked
you to invent, and what is still theirs to decide. For a new moving-image
brief, for example, look for the intended audience response, what carries
attention, and why the ending matters. A held ending can be the point.
Leave details that don't affect this deliverable open. An absent genre or
scene title is not a reason to stop.

- Ask **1-3 short, focused questions per turn** about the most consequential
  unanswered choices. Honor "interview me first" even if you could draft now,
  and "one at a time" literally. A quick contrast can clarify a choice;
  don't turn the question into two speculative treatments.
- **Wait for the reply.** Don't append a treatment, mini-bible, scene map or
  prompt that depends on the answer, even labeled `proposed` or `defaulted`.
  Silence or "not sure yet" is not creative delegation.
- Carry answers forward in chat: keep the user's words and locks, distinguish
  delegated decisions from open ones, and update only what changed. Ask the
  next question only if a material gap remains. Otherwise give the requested
  result, without a recap for approval or another interview round.

For delegated creative authorship, invent in-scope fictional staging, actions,
imagery, performance intentions and visual metaphors that serve the brief.
Label additions as creative proposals, not established source facts or user
approvals. Preserve factual claims, supplied scripts, identities, source edits
and explicit locks. A source-preserving task changes only its authorized
`may_change` scope; creative delegation does not reopen protected material.
Missing facts remain unresolved. A one-line idea can be enough: if the user
asks you to invent the story, propose it now within those bounds. Delegating
the look alone doesn't delegate the story.

Three questions sharpen a dramatic brief without adding a questionnaire.
Answer them from the brief when you can and ask only when the answer changes
the result:

- **Where does the feeling live?** Suggestion, spectacle, absurdity, intimacy
  and counterpoint are equal tools. Choose their scale and frequency from
  intent, without a ceiling on stylized imagery or a minimum spectacle quota.
  Preserve quiet observation when requested; maximalism need not be reduced
  to a single symbolic image. Fast, loud or saturated is not inherently better.
- **Is there a counterpoint?** A location, prop or sound that plays against
  the genre can suggest a fictional world's rules without dialogue (a test
  held in a library may suggest an improvised lab, not prove there are no computers). Propose one only
  when it serves the reaction.
- **What must survive from the source?** Extract only the lines, images or
  details that apply. Cite the supplied passage, heading or beat; a link to
  unavailable material is a locator, not evidence of its contents.

State the creative spine in one sentence: **For [audience/context], show
[specific idea] so the viewer [intended reaction].** This is an aid to reasoning,
not mandatory output syntax. A static asset can use a visual contrast rather
than a narrative event; a sound-only brief can use a sonic idea.

### Full multi-scene brief

Once material choices are settled or delegated, return the inline mini-bible in
three compact sections for a full multi-scene brief.
Respect a narrower request or supplied format.

- **Creative Bible** — State the premise, audience response and visual and
  sound direction. Include relevant characters, world and continuity anchors.
- **Scene Breakdown** — Follow the audience through the scenes in order.
  Connect each action or hold to its purpose, the state it leaves and a
  visible or audible check.
- **Project Rules** — Separate confirmed locks and prohibitions from proposed
  choices. Identify allowed variation, local exceptions and the source or
  approval behind each constraint. Keep unresolved decisions explicit.

Keep these sections in chat. If the user asks to save the brief, write them
in the requested destination or the selected project's `project.md` prose.
Preserve existing locks. A prompt request alone creates no project files.
If a requested save has no clear, writable destination, return the prose
inline and explain what is missing. Only report a save after verifying it.

### Scope and handoff

**Match the deliverable once grounded.** When shaping a multi-scene brief,
when linked assets need shared direction, or when the user asks for a bible,
give the compact **inline mini-bible** now. For direction alone, stop there.
For direction and just one paste-ready asset, give the direction separately
and **one** prompt, for that asset. For prompt text only, use the cues silently
and return only the requested text. A direct single prompt or scoped edit
doesn't need an intake interview or a bible just because it belongs to a series.
No project setup, file, shot list, blanket approval or generation is needed.

- State what the audience should perceive. Turn that idea into a few things
  they could see or hear. Say why each matters, where it holds, and what can
  change in a particular asset.
- Keep supplied facts, wording and reveal order with their source locator
  and actual decision status. The source owns the events; do not rewrite it.
  Mark authored direction `proposed`, not a source fact or lock. Promote only
  actual decisions under the approval modes below. Flag conflicting sources
  and leave the affected choice open rather than blending them.
- For a grounded multi-scene brief, **show the ordered scene or beat map in
  chat** as part of the direction. Use one short row or numbered line per
  beat: its purpose or sustained state, how the shared rule looks or sounds
  here, and what a viewer or listener could check. A promise to map it later
  or a list of mood words is not a map.
- If the script or brief supplies events, follow its order, preserve any
  names and cite the relevant line or beat. Untitled events can have short
  descriptive labels or numbers. Without a source breakdown, propose a
  sequence from the grounded premise and label the structure `proposed`, not
  canon. Don't require scene names, invent a source, or impose a scene count.
  For non-narrative assets use design or listening checks per asset instead;
  don't invent scenes to fill rows.
- Translate only the current asset's cues into its prompt. Keep locators,
  IDs, rationale, open inputs and checks outside the paste-ready text. Revise
  a local exception and its dependents only.

For a moving-image brief, flag sound-route decisions that affect the result.
Choose by sound ownership: native dialogue or requested diegetic sound in
wordless scenes, picture-only for an exact master or controlled post sound,
and purposeful silence serve different needs. Native audio can add unwanted
music or voices despite exclusions, so propose picture-only when strict control
matters and confirm supported destination controls. A draft can suggest sound
or leave its route open. If audio ownership is unresolved and affects the
requested result, ask before generation. Wordless scenes may use native sound.
Preserve any accepted audio choice; separate lip-sync audio remains opt-in.
For delegated art direction, a custom
palette, lens character or film look may be proposed without a named preset.
Neutral or ungraded is equally valid. For technical conform or source-preserving
edits, retain original colours and optics without added grade, grain, halation
or vignette unless that axis is authorized to change. Preserve approved palettes,
lens locks and explicit ungraded delivery. State which look belongs in the
generation prompt and which is a destination post treatment. These are scoped
chat proposals, not new mandatory axes, saved plans or approvals.

Carry early sound and edit intent in the chat handoff: what picture reveals or
withholds, where attention or a response needs time, and what sound or silence
does there. Suggest observable acceptance checks tied to those moments, such as
hearing a latch only after its release is visible or retaining a listener's
non-response before the cut. Keep these outside the paste-ready prompt when
they are editorial notes. No final audio asset, saved plan, automatic review,
production registry or additional tool is required. Final cues follow the
measured edit; uninspected playback and unheard sound remain unverified.

## 2. Choose the appropriate depth

- **Grounded or delegated brief (default):** give one compact treatment using
  only the axes the creative spine needs. When camera/light planning or
  energy direction is requested, tie their stance and energy level (restrained,
  standard or kinetic) to the intended reaction. Do not produce alternatives or
  a questionnaire merely because a project is new.
- **Exploration:** when the user asks for alternatives or help inventing a
  concept, distinguish treatments by central idea, viewpoint, or emotional
  strategy, not a lens or palette swap. Give the key visible or sonic moment,
  rationale and tradeoff for each. A recommendation is not a selection.
- **Interview or full Q&A (opt-in):** use the turn-taking above at the
  requested depth. If the premise is clear, start with a useful question
  about the choice they want to explore; don't answer it on their behalf.

For example, an invitation to feel welcome might use a subjective doorway view
with people making room, or a still overhead table accumulating personal objects.
The alternatives change the storytelling mechanism; warmer versus cooler grading
of the same shot does not constitute two treatments.

## 3. Derive applicable axes from the idea

Every recommended choice needs a concrete visible or audible purpose and a
tradeoff where it affects feasibility. Choose fewer coherent instructions over
an exhaustive preset stack. For a requested shot plan, carry the accepted
camera/light stance through the shots; a static camera is a valid choice when
the format or intended reaction calls for it.

| Axis | Derivation | Composition hint for a calling agent |
| --- | --- | --- |
| Structure | Narrative development needs an event and progression; one-off static assets do not | `scene-craft` |
| Acting | Specify an observable reaction/tactic only if a performer matters; match detail to framing | `seedance-acting-console` |
| Camera | Choose viewpoint, framing, and necessary movement to reveal the central idea | `seedance-camera-presets` |
| Lens | In delegated art direction, propose custom perspective, separation and optical character; preserve source optics and lens locks in scoped edits | `seedance-lens-presets` |
| Lighting | Motivate a source and guide attention to the story/product truth | `seedance-lighting-presets` |
| Grade | Propose a custom look within delegated art direction; preserve approved palettes and ungraded conform/source edits; disclose prompt versus post route | `color-grade-palettes` |
| Pacing | Give the action enough time; stillness, repetition, contrast, and escalation are choices | `seedance-pacing-presets` |
| Staging | Define geography only when action or relationships depend on it | `blocking-map` |
| Medium | Preserve requested medium; propose only when the idea benefits from that choice | `seedance-animation-styles` |
| Audio | Honor silent/native/soundtrack requests; separate lip-sync audio remains opt-in | `seed-audio-prompt` / `seed-audio-commercial` |

These hints do not require loading sibling skills. Never require acting for a
product-only still, a camera move for an audio brief, or a speed ramp because a
genre is energetic. Genre examples such as noir concealment or comic reaction
holds are optional creative heuristics, not model requirements or performance
claims. A bright noir comedy can use information withholding in cheerful light;
it need not inherit a neon palette or fear performance.

For hybrid briefs, combine compatible intent, not the first matching genre row.
When signals truly conflict, preserve explicit choices and identify the smallest
remaining decision. Explain what each interpretation would make the viewer feel.

## 4. Confirm and persist the right scope

Use the caller's review and approval modes independently. Default review means
one compact self-check, not a checklist report. Under `approve_for_me`, choose
coherent in-scope defaults and label them `agent_confirmed`; under
`ask_for_approval`, recommend and wait. Neither mode replaces explicit user
locks, a request to be interviewed, or a decision the user reserves. Neither
fills in unknown facts or consequential language choices.
An exploration request asking the user to choose remains unselected.

Present the proposed direction with reasons, then identify decisions actually
requiring acceptance: a new concept, a changed lock, or an impactful assumption.
Do not demand a fixed checklist of confirmations for prompt-only drafts. Silence,
an undisplayed default, and acceptance of one axis never approve an entire set.
An explicit acceptance of a displayed set confirms that set. Existing task
instructions can already establish an accepted choice; do not request it again.

When project-file updates are in scope, record in `project.md`:

```yaml
creative_intent:
  audience: first-time visitors
  reaction: feel welcome
  central_idea: a crowded table makes room for one more place setting
  feeling_lives_in: the space the family makes, not anyone's words
  quality_bar: the user's memory of their grandmother's table
  source: user_confirmed
directorial_axes:
  camera:
    value: static overhead framing keeps the new place setting visible
    rationale: the change in shared space carries the welcome
    source: proposed
  audio_mode:
    value: native
    source: user_confirmed
    approval_evidence: "User requested native table ambience."
locked:
  audio_mode: native
```

`proposed` means recommendation; `defaulted` means a disclosed working assumption;
`agent_confirmed` choices may enter `locked` under `approve_for_me`, while
`user_confirmed` choices retain the user's evidence. Preserve prior evidence for unchanged
choices. Scene overrides carry their own value/source/evidence and do not overwrite
project-wide locks. For a one-axis revision, change that axis and identify any
actual downstream dependency; do not reopen the whole brief. In prompt-only or
chat-only work, return the proposal without creating project files.

## Worked repairs and checks

Read [worked repairs](references/worked-repairs.md) for an interview through
handoff, source-led and proposed beat maps, or look-alike alternatives.
These are hypothetical teaching cases, not measured generation outcomes.

Before returning a proposal, check that it serves the stated reaction, names a
specific idea, says where the feeling lives, respects constraints, accepted
choices and any source bible, and omits irrelevant axes. Check audience
response, attention, ending and any relevant sound/edit acceptance suggestions
without reopening settled choices. Unknowns remain labeled; recommendations
awaiting a user choice remain unapproved. Evaluate the reasoning and usefulness,
not exact headings.
