# Named time treatments

These phrases illustrate requested effects. Adapt timing, motion and endpoints to the shot.

| Ramp | Intent | Canonical phrase template |
|---|---|---|
| Linear | Constant speed, no emphasis | `<Subject> moves at a constant, even speed throughout the clip.` |
| Auto | Model-inferred pacing | `Use natural pacing: accelerate or slow where the action itself demands it.` |
| Slow Motion | Everything moves in deliberate slow-motion detail | `At <N>s, the action drops into slow motion; <subject> moves in deliberate slow-motion detail until <end state>.` |
| Bullet Time | Action freezes into slow motion while the camera orbits | `Bullet time: at <N>s, <action> freezes into slow motion; <subject> stays near-frozen in detail until <end state>. The camera orbit direction belongs to seedance-camera-presets.` |
| Flash In | Fast acceleration into a beat | `At <N>s, the action snaps forward into fast motion, accelerating into <beat>; the frame lands hard on <beat>.` |
| Flash Out | Fast deceleration out of a beat | `At <N>s, <beat> plays at full speed, then the action drops sharply and decelerates out into <end state>.` |
| Impact | Hard hit / staccato on a beat | `At <N>s, <action> hits in a single sharp impact beat — <detail> — then the frame holds for half a beat.` |
| Ramp Up | Gradual acceleration | `From <start time> to <N>s, the motion gradually speeds up, building tension until <N>s when <climax action> bursts forward.` |
| Ramp Down | Gradual deceleration | `At <N>s, the motion gradually slows from full speed, easing into <end state> by <end time>s with no abrupt stop.` |

### Time treatments

These are prompt-authoring heuristics, not additional provider parameters or
claims of verified model support. Choose one time treatment per stage instead
of stacking it with a conflicting speed ramp.

| Treatment | What to specify | Canonical phrase template |
|---|---|---|
| Time-lapse / timelapse | Compressed event, visible progression, framing, end state | `From <start>s to <end>s, show a time-lapse of <event>: <visible changes> progress rapidly from <initial state> to <final state>, with <subject or landmark> consistently framed.` |
| Freeze frame | Exact visible pose, hold window, resume or cut | `At <N>s, freeze the entire picture on <subject's visible pose>; hold that same still image until <M>s, then <resume the action / cut to the next shot>.` |
| Progressive change | The part that changes first, timed stages by body part or region, source-led crossing speed, unbroken motion | See [Progressive change](#progressive-change) |

A freeze frame holds the entire picture, including camera and background.
Bullet time instead allows camera motion around near-frozen action. Time-lapse
must show an event progressing through time; a fast camera move alone is not
time-lapse. A long real-world interval is story content; output duration remains
a generation parameter outside the prompt.

## Source notes

Seedance 2.5 sources consulted for the original examples on 2026-08-13.

- [Seedance 2.5 Prompt Guide (Lark)](https://bytedance.larkoffice.com/docx/A88jd0B47oAd8zxWp5ycZFMfnxh) — official timestamp syntax (`At Ns`, `0-3 seconds...`) and the bounce-speed-ramp technique
- [BytePlus ModelArk prompt guide](https://docs.byteplus.com/en/docs/ModelArk/2607689) — official prompt guidance
- [Seedance 2.5 launch blog](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5) — official announcement
