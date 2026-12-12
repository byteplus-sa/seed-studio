# Voice reference

Seedance 2.5 accepts up to 10 audio refs, ≤30s combined. A single clean 8–15s
clip of the presenter is enough to carry timbre, accent and pacing.

## Source the voice

Use a clean recording of the presenter's own voice, supplied by the user. If the
only source is a video with music, a second speaker or heavy room noise, ask the
user for an isolated voice track, from a voice-separation step they run or a
cleaner recording. Do not substitute a different voice.

## Select the clip

Use an existing compatible reference unchanged. A shorter excerpt or format
adaptation is conditional on independently verified exact-operation requirements
and explicit authorization for that separate copy. This is input preparation,
not a requirement to process any generated video's audio.

Find natural pauses:

```bash
ffmpeg -i voice-source.wav -af silencedetect=n=-40dB:d=0.25 -f null - 2>&1 | grep silence_
```

For an authorized excerpt, choose boundaries from inspected natural pauses,
record its exact offsets and retain the source untouched. Prefer compatible
stream copy and disclose any required encoding. Do not normalize, fade, downmix
or resample automatically; each change needs a verified need and explicit scope.
An alternate reference is optional, not an automatic second derivative.
Verify duration, streams and format with `ffprobe`, then listen to confirm words
and natural boundaries. Do not assume every operation requires mono 48 kHz.

## Binding

```
@Audio 1 defines <Name>'s voice timbre, accent and pacing only; do not reuse any words from @Audio 1.
```

Put the full new script in the `{}` dialogue block and state the language
("Dialogue language: <requested language and accent>").

## QA

- Transcribe the generated take and diff it against the script. No words from
  the reference clip may appear. Automatic transcription can mishear words and
  names, so listen to suspected differences before declaring a spoken error.
  Repeat the comparison on the actual final, including a promoted draft.
- Compare median pitch as a rough check. A human listen is still required, so
  say so in the handoff. A native listener judges accent and pronunciation;
  neither a transcript nor a pitch comparison establishes them.
