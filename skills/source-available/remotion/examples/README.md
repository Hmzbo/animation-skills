# Examples — Remotion compositions (v4, rendered patterns)

Each file is a component: register it behind a `<Composition>` in `Root.tsx`
(see `references/remotion-api.md`). All motion derives from `frame` only.

Technique demos, not house style: learn the how, change the what. Never ship
these exact hexes, fonts, or layouts — cast fresh per video (see
[art-direction.md](../references/art-direction.md)).

- `title-slide.tsx` — slide-up + fade title over 1s (`interpolate` + bezier).
  Smoke-rendered (title legible at 1s still).
- `spring-badge.tsx` — `spring()` pop-in delayed 1s. The callout/CTA pattern.
- `captioned-sequence.tsx` — script array mapped to `<Sequence>` caption
  blocks synced by seconds×fps. The narration pattern.
- `blur-stage.tsx` — the layering contract as `EffectLayers`: motion blur wraps
  the stage only; overlays, grain, and audio live outside it. Zod props switch
  draft/final tiers (blur/grain/audio off vs on). Use inside a registered
  composition. Typechecked against the pinned toolchain.
- `grain-overlay.tsx` — deterministic `feTurbulence` film grain, re-seeded
  from the frame number. Mount outside the blur stage so it never averages away.
- `frame-hud.tsx` — difference-blended timecode + frame counter + beat
  indicator for review. Makes every contact-sheet tile self-identifying
  (see `references/quality-loop.md`).
