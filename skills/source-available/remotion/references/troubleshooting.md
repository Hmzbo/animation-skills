# Remotion troubleshooting (v1 — extended by render verification)

## Scaffold / install

- `create-video` is interactive by default. Agents scaffold with
  `npx -y create-video@<pinned> --yes --blank <dir>` and pin the version in
  the plan — CLI flags move between majors. **The directory is a positional
  argument**: there is no `--path` flag (observed: passing one produced a
  half-scaffolded dir + npm enoent). Verify `package.json` exists after
  scaffolding before installing.
- First render provisions Chromium + bundles (minutes, once). Start it early;
  everything after is incremental.

## Code

- **Wall-clock leaks**: CSS `animation`/`transition`, `Date.now()`,
  `Math.random()`, `useState` counters all break frame determinism. Every
  visual must derive from `frame`. When output flickers between identical
  renders, grep for these first.
- **Unclamped interpolate**: without `extrapolateLeft/Right: "clamp"`,
  pre/post-range frames extrapolate wildly — titles flying in from infinity
  in stills outside the designed range.
- **Windows `--props`**: inline JSON loses its quotes in CMD/PowerShell.
  Always `--props=./props.json`.
- **Fonts**: render machines differ from dev machines. System stacks for
  drafts; self-hosted webfonts wired before finals, then still-review every
  weight used. Never trust assumed metrics (cap-height, axis ranges) — read
  them from the font tables and calibrate positions against stills.
- **`getPointAtLength` returns `T | null`**: the typechecker rejects
  unguarded use. Always provide a fallback point.
- **`useId()` for SVG defs**: duplicate `clipPath`/`filter` ids across
  repeated component instances (or motion-blur clones) silently apply the
  wrong def. Build every def id from `useId()`.

## Render

- `out/` is disposable — never hand-edit, never commit. Stills go to `out/`
  too; copy only `final.mp4` up one level for delivery.
- OOM on long 4K renders: `--disallow-parallel-encoding` trades speed for
  memory. Halve `--scale` before touching codecs.
- Font/glyph tofu in stills: missing typeface on the render side — fix fonts,
  not frames.
- **Reviewing the wrong frames**: `--frames=A-B` output restarts at 0
  (output `n` = composition `A+n`). An empty/wrong `select=` filter silently
  yields the file's first frames — always sanity-check tile frame numbers
  against the overlay counter before judging a sheet.
- **Motion-blur damage**: the blur composites additively, so saturated flats
  can blow out and fast moves can turn to mud. Smoke-test ~5 frames across
  the fastest move plus one hard cut at final sample counts before any full
  final. Grain overlays must sit outside the blur, or they get averaged away.
- **Audio longer/shorter than video**: the MP4 muxes whatever the file holds.
  `ffprobe` both streams and compare durations; tails and late hits must end
  inside the composition length.
