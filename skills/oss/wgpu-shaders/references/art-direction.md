# Art direction & variation (shared by all animation skills)

Two different determinisms exist. Do not confuse them:

- **Render determinism (KEEP):** same code → same pixels. Seeded randomness,
  pure functions of time/frame, pinned versions. This is correctness.
- **Design determinism (THE BUG — fix it):** same brief → same look.
  This happens when the agent defaults to the skill's example values
  (example palettes, example easings, example layouts) instead of choosing.
  A skill must never deliver a near-identical video twice for the same prompt.

## The fresh-direction rule (mandatory when the brief is open)

If the user did not fix the visual style, do this in Phase 1 before any code:

1. Pitch **2–3 distinct art directions**, each one line on palette + type mood
   + motion character + a feeling reference (e.g. "brutalist mono, hard cuts,
   snappy linear moves — photocopied zine" vs "warm paper, serif display,
   slow expo drifts — lecture hall" vs "neon chrome, springy overshoots,
   beat-synced strobes — club visuals").
2. Pick one deliberately and record it in `plan.md`. If the user gave
   direction, still name the lane — never drift into defaults by accident.
3. **Example values are placeholders, never the choice.** Every hex, font
   stack, easing, and layout number in a skill's `examples/` demonstrates a
   *technique* (how to draw a curve, how to stagger a chart). Learn the how,
   change the what: different palette family, different geometry, different
   timing. Shipping an example's exact look is a failed plan.

## The anti-repeat rule (new project, not a revision)

Starting a fresh project folder (not iterating on user feedback)? Then differ
deliberately from your recent outputs along at least two axes:

- palette family (dark neon → light paper, mono accent, earthy, pastel…),
- entrance language (slam / drift / draw-on / stagger / mask-reveal / typewriter…),
- composition (centered monument / asymmetric grid / full-bleed / split / diagonal…),
- tempo and motion character (snappy + hard cuts / floating + dissolves / mechanical + steps…),
- texture and finish (flat / grain / glow / glass / print / scanlines…).

Keep a "recently used" note in your reply when relevant so the user sees the
rotation. Revisions of the *same* video keep its system — consistency within
a video, variety across videos.

## Building a palette (not picking one)

Construct, don't select: one background anchor, one ink (text), one to three
accents with *roles* (focus / data-A / data-B, or energy / calm). Check
contrast of ink-on-background at the smallest size used. Starter families
below are inspiration, not a menu — mutate hue, flip light/dark, go
monochrome-plus-one, or sample from the topic itself:

dark-neon, warm-paper, cold-clinical, earthy-print, pastel-soft,
high-vis caution, monochrome-plus-one, duotone photographic.

Record hexes in `plan.md`. One system per video; every element uses only it.

## Motion character

Easing is casting: expo-out reads confident, springs read playful/physical,
linear reads mechanical, long quint drifts read cinematic, steps read
retro-digital. Name the video's motion character in the plan (2–3 easings +
typical durations), match it to the mood, and vary entrance patterns across
scenes — the same slide-up five times is a template, not a system.

## Composition

Beyond centered-monument: asymmetric grids, full-bleed fields with overlaid
type, split screens, diagonals, generous negative space, macro detail vs wide
establishing. The only hard laws are legibility minimums, checked at frame
review: everything inside the frame, no unintended overlaps, contrast that
reads at target size. Everything else is a choice — make a different one
than last time.
