# Quality loop — from "it rendered" to showreel-grade output (v1)

Rendering without errors is the floor. This loop is what makes output look
*designed*. Follow it in order; every section ends with a gate. It covers
craft execution — measurable and checkable. Taste itself lives in
[art-direction.md](art-direction.md): the
fresh-direction and anti-repeat rules apply before anything below. A video
that passes every gate below but looks like your last video still failed.

## 1. Design system first (Phase 1, before storyboarding)

Invent the system for THIS video before any scene — never inherit the last
video's. Write it into `plan.md` — the decisions every later choice is
checked against (method in [art-direction.md](art-direction.md)):

- **Palette**: construct one background, one ink, one to three accents with
  roles — then hex-lock them (`#0E0E11` style, never color names). Every
  element uses only these. Never ship the examples' hexes verbatim.
- **Type**: pick the faces for this video's mood — at most two (one display,
  one mono/label). Self-host the files under `public/fonts/` (OFL-licensed)
  and load them with `@remotion/fonts` (blocks rendering until ready). If the
  system stack IS the look, still review a rendered still — render machines
  differ. Never assume font metrics: read the real cap-height/axis ranges
  from the font tables and calibrate positions from stills (see §4).
- **Motion language**: cast 2–3 easings for this video's character (e.g.
  expo-out entrances, quint camera drifts, one spring config) and reuse
  nothing else *within this video*. Next video casts fresh. Fixed entrance
  durations (e.g. 6–10 frames), short holds. Nothing on screen is ever fully
  static — idle drift beats a freeze frame. Vary entrance patterns across
  scenes — the same slide-up five times is a template, not a system.
- **Rhythm grid**: pick an integer **frames-per-beat** `B`, then
  `BPM = 60 · fps / B`, so every beat lands on an integer frame. The tempo
  itself is a creative choice (frantic 140 vs stately 90). Beats are where
  cuts, entrances, and accents *may* land — syncopation is allowed once the
  grid exists. Derive music/SFX timing from the same grid and the mix will
  cut itself.
- **Beats table**: one row per scene — global frame window, one-line action,
  the primitives used, the audio event on its beats.

**Handoffs, not accidents.** Each scene's first frame must continue the
previous scene's last frame: geometry that continues (zoom into a shape, iris
wipe), a shared element that morphs, a deliberate hard cut on a downbeat —
or, when the story wants rupture, a designed shock cut (contrast flip,
scale smash, silence). Overlapping `<Sequence>` windows *are* the
transitions (later siblings paint on top). The rule is continuity-of-intent:
every transition must be a choice, never a default. A lazy crossfade between
two unrelated looks is what gives templates away.

Gate: `plan.md` contains the art direction choice, palette hexes, font
choices, the named easings, the integer `B`, and a beats table with global
frames. No code until it does.

## 2. Foundation before scenes (Phase 2 order)

Write `src/lib/` before any scene file:

- `theme.ts`: sizes, fps, duration, palette tokens, type tokens **with measured
  metrics** (cap-height, axis ranges), the rhythm constants, one table of
  global scene windows. Scenes import these; they never hardcode layout numbers
  twice.
- `motion.ts`: `prog(f, start, dur)` (clamped 0→1 window progress),
  a keyframe-track helper (`kf`), a closed-form spring, `clamp`/`lerp`,
  seeded `rand(seed)` (wrap Remotion's `random`), a color mixer. Prefer
  closed-form easing over iterative springs when motion-blur sub-sampling is
  in play: fractional frames must evaluate exactly, not integrate.
- `fonts.ts`: the `loadFont()` calls (imported once for side effects).

Then register **one composition with a zod schema** whose props are quality
tiers, and keep two prop files:

```json
// draft-props.json — fast iteration
{"motionBlurSamples": 0, "grain": 0, "audio": false}
// final-props.json — delivery
{"motionBlurSamples": 6, "grain": 0.07, "audio": true}
```

```bash
npx remotion render MyComp out/draft.mp4 --props=./draft-props.json --frames=0-89 --codec=h264 --crf 23
```

**Layering contract** (see `examples/blur-stage.tsx`): motion blur wraps the
stage only. Overlays (HUD, captions), grain, and audio live *outside* it —
blur must never average the grain or smear overlay text, and
`useCurrentFrame()` must always be called *inside* the blur tree. Render
still-review every font weight used before finals.

Gate: `tsc --noEmit` clean, and a 3-second draft renders.

## 3. Review loop (Phase 3 — where quality is actually made)

**Contact sheets, not scrubbing.** Render a range once, then tile N frames
into one image and review them side by side. Put a frame counter in an
overlay so every tile self-identifies:

```bash
npx remotion render MyComp out/range.mp4 --props=./draft-props.json --frames=100-224 --codec=h264 --crf 23
# NOTE: output frame n = composition frame 100+n. Ranges restart at 0.
ffmpeg -y -v error -i out/range.mp4 \
  -vf "select='eq(n\,0)+eq(n\,14)+eq(n\,28)+eq(n\,42)+eq(n\,56)+eq(n\,70)+eq(n\,84)+eq(n\,98)+eq(n\,104)+eq(n\,110)+eq(n\,116)+eq(n\,122)',scale=640:-1,tile=4x3:padding=4:color=white" \
  -fps_mode vfr -frames:v 1 out/sheet.png
```

Tile the entrance beat of every scene plus every transition frame. Checklist
per tile: text inside safe area; no overlaps or collisions; legible at target
size; brand hexes exact; handoff continuous with the neighboring tiles; action
on the beat grid.

**Measure, don't eyeball.** Centering and edge clearance are numbers. Extract
one frame as raw pixels and take the bounding box of each palette color
(`scripts/measure-bbox.mjs` in this skill — copy it into the project). If the
ink bbox centre is +30 px off, shift the constant by 30 and re-render the
range. Calibrate, don't guess.

**Blur smoke test.** Motion blur multiplies render cost ~6× and can destroy
flat colors. Before any full final, render ~5 frames across the fastest move
*and* one hard cut with final blur samples, and check: trails read as speed
(not mud), flats stay flat, cuts are clean with no ghost of the prior scene.

**Audio checks.** Duration must equal video duration to the frame
(`ffprobe` both). Peak ≈ −1 dBFS, mean ≈ −10…−14 dB (`-af volumedetect`);
eyeball one waveform image for the arc (hits → build → drop → tail).

Gate: every entrance beat and transition reviewed as a still or tile,
measurements confirm centering/clearance, blur smoke test clean.

## 4. Final gates (Phase 4)

```bash
npx remotion render MyComp out/final.mp4 --props=./final-props.json --codec=h264 --crf 18
cp out/final.mp4 final.mp4   # (Copy-Item on Windows)
ffprobe -v error -show_entries stream=codec_name,width,height,avg_frame_rate,duration,sample_rate,channels -of default=noprint_wrappers=1 final.mp4
```

Verify: video stream is `WxH@fps` h264; **audio stream present** (codec,
sample rate, channels); both durations equal the composition length.
Then append a status section to `plan.md`: deliverable spec, prop files used,
and every bug the frame review caught — that list is institutional memory
for the next video.
