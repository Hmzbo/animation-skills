---
name: remotion
description: Plan, code, and render data-driven videos with Remotion 4 (React/TypeScript frame model rendered headlessly to MP4). Acts as a creative director to lock a design system and beat grid, then writes lib-first interpolate/spring compositions, draft-renders ranges, reviews contact sheets with measured calibration, and delivers an MP4 path. Use for marketing videos, UI walkthroughs, branded explainers, and captioned narrations when you want full programmatic control. SOURCE-AVAILABLE, not OSI open-source — check commercial terms before use.
license: Remotion License (source-available)
compatibility: Requires node 18+ and npm; Chromium (auto-provisioned by Remotion on first render); ffmpeg on PATH for encoding. Review https://www.remotion.dev/docs/license before commercial use.
metadata:
  author: animation-skills
  version: "1.1.0"
---

# Remotion

Produce data-driven videos with Remotion: React components as video.
Act as a creative director first — Remotion rewards systems thinking (one
caption component reused 20 times beats 20 bespoke scenes). Systems thinking
is not house style: every video invents its own design system (see
[references/art-direction.md](references/art-direction.md) — the
fresh-direction and anti-repeat rules are mandatory when the brief is open).
Then act as a Remotion engineer: everything is a pure function of the current
frame.

The frame model is absolute law: components receive `frame` (integer) and must
render deterministically from it. No `useState` counters, no `Date.now()`, no
randomness without seeds. Same frame => same pixels, or renders drift.

Rendering without errors is the floor, not the goal. The method that turns
competent output into designed output — design system, rhythm grid, handoffs,
contact-sheet review, measure-don't-eyeball calibration — lives in
[references/quality-loop.md](references/quality-loop.md). Follow it phase by
phase; each section ends with a gate.

## Workflow at a glance

```
Phase 0 PREFLIGHT -> Phase 1 PLAN -> Phase 2 CODE -> Phase 3 DRAFT (range)
    -> Phase 4 FINAL (full) -> Phase 5 DELIVER
                                   ^
        revisions: edit -> DRAFT again -> user approves -> FINAL
```

## Project layout contract

Scaffolded projects live under the current working directory:

```
<cwd>/videos-react/<topic-slug>/
├── plan.md          # storyboard from Phase 1
├── package.json     # create-video template (remotion 4 pinned)
├── remotion.config.ts
├── src/
│   ├── index.ts     # entry (registerRoot)
│   ├── Root.tsx     # <Composition> registry — Phase 2 edits this
│   └── scenes/*.tsx # one component per scene/beat
├── out/             # renders — never hand-edited, gitignored
└── final.mp4        # delivered video (copied from out/, Phase 4)
```

`<topic-slug>` is short kebab-case. Reuse the folder for revisions.

## Phase 0: Preflight

```bash
node <skill-dir>/scripts/preflight.mjs
```

Verifies node 18+, npm, ffmpeg. The Chromium binary is provisioned by Remotion
itself on first render (network needed once) — or point at an existing one
with `--browser-executable`. If no browser can be provisioned, set strategy
now: code + typecheck only, renders user-assisted — say so at delivery.

## Phase 1: Plan (no code yet)

Read [references/remotion-api.md](references/remotion-api.md) and classify into one tier:

| Tier | Criteria | Approval gate |
|---|---|---|
| S Simple | 1 composition, title + 1-2 callouts, <= 5s | Auto-proceed |
| M Moderate | Multi-sequence story, captions, charts, audio, <= 30s | Auto-proceed |
| L Large | Multi-act, voiceover sync, 30s+ | Present plan, WAIT for approval |

Tiers estimate effort and approval only — they never prescribe style,
palette, structure, or pacing. Two videos in the same tier should still look
like different videos (see the anti-repeat rule in
[references/art-direction.md](references/art-direction.md)).

Write `<cwd>/videos-react/<slug>/plan.md`: title, arc, composition list (id,
duration, fps, size), per-sequence beats with primitives named concretely
(`interpolate` slide, `spring` pop, `<Sequence from>`), caption script if any,
audio assets. Before locking anything, follow the fresh-direction rule in
[references/art-direction.md](references/art-direction.md): pitch 2–3
distinct art directions when the brief is open, pick one deliberately, and
construct the palette for this video (never ship the examples' exact
hexes/easings/layouts — they demonstrate technique, not house style).
Follow [quality-loop §1](references/quality-loop.md): lock the design system
first (constructed palette hexes, font choices, named easings), quantize the
rhythm to an integer frames-per-beat (`BPM = 60 · fps / B`), and give every
scene a beats-table row with global frames **plus its handoff mechanism** —
every transition must be a choice (continuing geometry, morphing element,
hard cut on a downbeat, or designed shock cut — never a default). Fidelity
rules (the default for explainers — adapt to the format): title mirrors the
topic; state the point before visualizing; methods step by step. No code
until the beats table exists.

## Phase 2: Code

Scaffold non-interactively, then install:

```bash
npx -y create-video@<pinned> --yes --blank <cwd>/videos-react/<slug>
npm install --prefix <cwd>/videos-react/<slug>
```

(Pin the create-video version the skill was verified against; record it in the
plan. Never float major versions — the CLI surface moves.)

Write `src/lib/` **before** any scene (see [quality-loop
§2](references/quality-loop.md)): size/fps/timing constants, palette and type
tokens with measured metrics, motion helpers (`prog` window progress,
keyframe tracks, closed-form spring, seeded `rand`), font loading. Scenes
import from `lib`; layout numbers live in exactly one place.

Install the extension packages pinned to the remotion version (blur, fonts,
paths, noise — see [references/remotion-api.md](references/remotion-api.md)),
then write `src/scenes/*.tsx` and register one `<Composition>` per
deliverable in `src/Root.tsx` with a zod schema whose props are quality
tiers (draft: effects off; final: effects on — see
[examples/blur-stage.tsx](examples/blur-stage.tsx)):

```tsx
<Composition id="Launch" component={Launch} durationInFrames={900}
  fps={30} width={1920} height={1080} />
```

Consult [references/remotion-api.md](references/remotion-api.md),
[references/troubleshooting.md](references/troubleshooting.md), and
[examples/](examples/) — examples demonstrate techniques (blur layering,
captions, grain, HUD). Learn the how, change the what: never ship an
example's exact palette, type, or layout (see
[references/art-direction.md](references/art-direction.md)).

Coding standards:

- Pure functions of `frame` (via `useCurrentFrame()`). Easing via
  `Easing.bezier` or `spring()` — never CSS animations (they run on wall time).
  Prefer closed-form easing when motion-blur sub-sampling is in play:
  fractional frames must evaluate exactly.
- Sequences compose with `<Sequence from={n} durationInFrames={m}>`; nest, don't overlap implicitly.
- Motion blur wraps the stage only; overlays, grain, and audio live outside
  it (see [examples/blur-stage.tsx](examples/blur-stage.tsx)).
- Fonts: system stacks in drafts; bundle webfonts before finals (render machines may lack them).
- Props flow top-down; validate with zod schemas when a composition takes inputs.

Gate before rendering (typecheck, seconds):

```bash
npx tsc --noEmit --prefix <cwd>/videos-react/<slug>
```

## Phase 3: Draft render (mandatory, never skip)

```bash
npx remotion render <CompId> <slug>/out/draft.mp4 --frames=0-89 --codec=h264 --crf 23
```

- `--frames=0-89` renders the first 3s at 30fps (ranges are inclusive).
- Remotion encodes MP4 itself — no separate ffmpeg step.
- Windows shells: pass `--props` as a FILE, never inline JSON (shell strips quotes).

**Visual frame review (mandatory):** contact sheets, not scrubbing (see
[quality-loop §3](references/quality-loop.md)):

```bash
npx remotion render <CompId> <slug>/out/range.mp4 --props=./draft-props.json --frames=100-224 --codec=h264 --crf 23
# output frame n = composition frame 100+n — offset every select/filter by the range start
ffmpeg -y -v error -i <slug>/out/range.mp4 -vf "select='eq(n\,0)+eq(n\,14)+eq(n\,28)',scale=640:-1,tile=3x1" -fps_mode vfr -frames:v 1 <slug>/out/sheet.png
# plus: npx remotion still <CompId> <slug>/out/still_<frame>.png --frame=<n>
```

Tile every entrance beat plus every transition frame (keep a frame counter
in an overlay — see [examples/frame-hud.tsx](examples/frame-hud.tsx) — so
tiles self-identify). Checklist per tile: text inside safe area, no overlap,
legible at target size, brand hexes exact, handoff continuous, action on the
beat grid. Centering and clearance are numbers: measure bounding boxes with
`scripts/measure-bbox.mjs` and calibrate constants from the measurements,
never from eyeballing. Smoke-test motion blur on ~5 frames across the
fastest move plus one hard cut at final sample counts before any full final.

## Phase 4: Final render

```bash
npx remotion render <CompId> <slug>/out/final.mp4 --props=./final-props.json --codec=h264 --crf 18
cp <slug>/out/final.mp4 <slug>/final.mp4
```

Default deliverable 1080p30; 60fps or 4K only on explicit request (set on the
`<Composition>`, not via flags — `--width/--height/--fps` overrides exist but
composition-source-of-truth wins for reproducibility). Verify with ffprobe:
video stream `WxH@fps`, **audio stream present** with matching duration (see
[quality-loop §4](references/quality-loop.md)). Append a status section to
`plan.md` — deliverable spec, prop files used, every bug the frame review
caught.

## Phase 5: Deliver

```
**Video ready**

Topic: <topic>
Plan recap:
- Sequence 1: <one line>
...

File: <absolute path to final.mp4> (<WxH>@<fps>, ~M:SS estimated)
Source: <absolute path to videos-react/<slug>/src/>

License note: Remotion is source-available, not OSI open-source. Confirm
https://www.remotion.dev/docs/license covers your use.

Want any changes? Range re-renders are fast; full render once satisfied.
```

## Revision policy

1. Edit `src/`. 2. `tsc --noEmit`. 3. Range re-render. 4. Iterate. 5. Full
render + redeliver. Never ship without a draft pass.

## Hard rules

- Frame-pure components only: no wall-clock, no unseeded random, no CSS animations.
- Always preflight before planning; always typecheck before rendering; always draft-range + stills review before finals.
- Never hand-edit `out/`; regenerate via the CLI.
- One video project per topic under `<cwd>/videos-react/<slug>/`.
- If any phase fails repeatedly (2+ fix attempts), report the blocker honestly.
