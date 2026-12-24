# Remotion API catalog (v4.0.534, verified by rendered output)

Pinned: `remotion@4.0.534`, `create-video@<same>`, React 19. Scaffold:
`npx -y create-video@<v> --yes --blank <dir>` (directory is a POSITIONAL arg —
there is no `--path`; passing one silently breaks the scaffold),
`npm install`. Scripts: `dev` (studio), `build` (bundle), `lint` (`eslint src && tsc`).

## Extension packages (all pinned to the same version as `remotion`)

```bash
npm install --save-exact \
  @remotion/motion-blur@<v> @remotion/fonts@<v> \
  @remotion/paths@<v> @remotion/noise@<v> zod@4.5.4
```

(Bound to the remotion version they were verified with — never float these
independently.) What each is for:

- `@remotion/motion-blur` — `<CameraMotionBlur samples shutterAngle>` wraps
  the stage for filmic trails. Samples the current and just-past frames, so
  hard cuts stay clean — but verify with a ~5-frame cut test, never assume.
  Cost scales with `samples` (~6× at 6 samples); keep overlays, grain, and
  audio OUTSIDE it. `useCurrentFrame()` must be called *inside* the blur tree
  (see `motion-blur/common-mistake` in the Remotion docs).
- `@remotion/fonts` — `loadFont({family, url: staticFile(...), weight, stretch})`
  for self-hosted variable fonts; blocks rendering until ready. Declare full
  axis ranges so `font-variation-settings` can animate them.
- `@remotion/paths` — `evolvePath` (stroke draw-on via dasharray),
  `getLength`/`getPointAtLength` (moving heads along a path — note the latter
  can return `null`, so always provide a fallback point).
- `@remotion/noise` — `noise2D/3D/4D(seed, …)` deterministic organic motion.
  For discrete randomness use `random(seedOrNull)` from `remotion` itself —
  seeded only, never bare `Math.random()`.

## Frame model (the law)

```tsx
import {AbsoluteFill, Easing, interpolate, spring, useCurrentFrame, useVideoConfig} from "remotion";

const frame = useCurrentFrame();          // integer, 0-based
const {fps, durationInFrames} = useVideoConfig();
```

- `interpolate(frame, [0, fps], [0, 1], {easing, extrapolateLeft: "clamp", extrapolateRight: "clamp"})`.
  Always clamp both sides unless overshoot is intentional.
- `spring({frame: frame - delay, fps, config: {mass, stiffness, damping}})` —
  delay springs by subtracting frames; negative inputs return pre-rest values, fine.
- Canonical starter ease: `Easing.bezier(0.16, 1, 0.3, 1)` — a good default
  to deviate from deliberately, not a house style. Cast easings per video
  (see [art-direction.md](art-direction.md)).

## Composition

```tsx
<Composition id="Launch" component={Launch} durationInFrames={900}
  fps={30} width={1920} height={1080} calculateMetadata={...} />
```

Registered in `Root.tsx`, rendered by id. `calculateMetadata` computes
duration/props dynamically (verified present in template; use for data-driven lengths).

One composition, two prop tiers via zod `schema` + `defaultProps`
(draft: effects off for speed; final: effects on — see
`examples/blur-stage.tsx`):

```tsx
const schema = z.object({
  motionBlurSamples: z.number().int().min(0).max(16),
  grain: z.number().min(0).max(0.3),
  audio: z.boolean(),
});
<Composition id="Launch" component={Launch} schema={schema}
  defaultProps={{motionBlurSamples: 6, grain: 0.07, audio: true}}
  durationInFrames={900} fps={30} width={1920} height={1080} />
```

## Sequencing

```tsx
import {Sequence} from "remotion";
<Sequence from={2 * fps} durationInFrames={3 * fps}><Callout /></Sequence>
```

`from`/`durationInFrames` are absolute frame numbers. Nest freely. For
captions: map a script array to `<Sequence>` blocks (see examples).

## Layout / assets

- `<AbsoluteFill style={{justifyContent, alignItems}}>` centers content; style with inline CSS only.
- `staticFile("voiceover.mp3")` + `<Audio src={...}>` for narration;
  `<Html5Audio src={staticFile("track.wav")}>` for plain file playback
  (muxed into the MP4 on render — verify the audio stream with ffprobe);
  `useVideoConfig` math for caption sync. Audio duration must equal video
  duration to the frame.
- Props: pass via CLI `--props` as a FILE on Windows (shells strip inline quotes).
- SVG `<defs>` ids (clip paths, filters) must be unique per component instance —
  build them with React's `useId()`, or repeated/blur-cloned trees collide.

## Render CLI (verified)

```bash
npx remotion render MyComp out.mp4 --overwrite            # full, direct MP4
npx remotion render MyComp draft.mp4 --frames=0-89 --codec=h264 --crf 23
npx remotion still MyComp still_30.png --frame=30          # frame review
```

`--frames` accepts lists/ranges (`0,30-59,90-`), ranges inclusive; with
`--sequence` it emits images instead. `--codec h264|h265|av1|vp8|vp9|png|prores`,
`--crf` quality, `--scale` upscales vectors cleanly. Browser auto-provisions on
first render; `--browser-executable` overrides. `--overwrite` is default-on.

Range renders restart numbering at 0: in a `--frames=A-B` output file,
output frame `n` is composition frame `A+n`. Account for the offset in every
review sheet and measurement command, or you will review the wrong frames.
