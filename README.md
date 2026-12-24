# animation-skills

A monorepo of [Agent Skills](https://agentskills.io) that turn an AI coding agent
into an animation studio: math explainers, code-driven product videos, GPU 3D
motion graphics, and web animation — all generated from code, rendered to MP4.

> Formerly `manim-animator` (single skill). Manim now lives at `skills/oss/manim/`
> and still works as before.

## Skills

| Skill | Bucket | License | Use for |
|---|---|---|---|
| `manim` | oss | MIT | Math/physics/CS explainer videos (3Blue1Brown style) |
| `motion-canvas` | oss | MIT | TS explanatory videos, animated charts |
| `threejs` | oss | MIT | GPU 3D: product spins, particles, shaders |
| `wgpu-shaders` | oss | MIT/Apache-2.0 | Rust GPU shader-art procedurals |
| `remotion` | source-available | Remotion License | React video: marketing, UI walkthroughs |
| `gsap-motion` | proprietary-free | GSAP Standard License | Web UI motion, scroll stories |

**License warnings (read before commercial use):**
- `source-available/` (Remotion) is NOT OSI open-source: https://www.remotion.dev/docs/license
- `proprietary-free/` (GSAP) is gratis but proprietary with a non-compete clause: https://gsap.com/community/standard-license/

## Design direction (shared by every skill)

Every skill follows [shared/art-direction.md](shared/art-direction.md) — the
same rules live at `references/art-direction.md` inside each skill:

- **Fresh direction:** when the brief is open, pitch 2–3 distinct art
  directions and pick one; never default to an example's look.
- **Anti-repeat:** a new project must differ from recent outputs along at least
  two axes (palette family, entrance language, composition, tempo, texture).
- **Examples are technique demos, never house style.** Learn the how, change
  the what.

Shared encode recipes live in [shared/ffmpeg/README.md](shared/ffmpeg/README.md)
(mirrored as `references/ffmpeg.md` inside each skill).

Both shared docs are mirrored into every skill by `scripts/sync_shared.py`, so
each skill folder is fully self-contained — in the repo and after install. Edit
only the canonical copy under `shared/`, then run the sync; `check.py` fails on
drift.

## Install

With the skills CLI (recommended — picks up all 6 skills despite the license-bucket nesting):

```bash
npx skills add Hmzbo/animation-skills              # everything
npx skills add Hmzbo/animation-skills -s manim     # one skill: -s motion-canvas|threejs|wgpu-shaders|remotion|gsap-motion
npx skills add Hmzbo/animation-skills -l            # list before installing
```

Add `-g` for a global install, or run inside your project for a project-level one.
Targets are auto-detected: OpenCode (`.opencode/skills/` or `~/.config/opencode/skills/`),
Claude Code (`~/.claude/skills/`), or any agentskills client (`~/.agents/skills/`).

Manual fallback (no npx — plain copy, same flat result):

```bash
python scripts/install.py --list
python scripts/install.py --skill manim --target ~/.config/opencode/skills
python scripts/install.py --all --target ~/.claude/skills
```

## Repo layout

```
skills/oss/{manim,motion-canvas,threejs,wgpu-shaders}/
skills/source-available/remotion/
skills/proprietary-free/gsap-motion/
shared/art-direction.md       # canonical design-direction rules (mirrored into each skill)
shared/ffmpeg/README.md       # canonical encode recipes (mirrored into each skill)
scripts/{install.py,check.py,sync_shared.py}
plans/                        # local working plans (gitignored)
animations/ media/ test/      # render output + lab (gitignored, never commit)
```

Each skill folder carries its own `SKILL.md`, `references/`, `examples/`, and
`scripts/` (plus `template/` for wgpu-shaders) — nothing it links to lives
outside the folder.

## Validate

```bash
python scripts/check.py                 # frontmatter, licenses, in-skill links, shared mirrors
python scripts/sync_shared.py --check   # mirrors match shared/
```

Per-skill toolchain checks:

| Skill | Preflight |
|---|---|
| `manim` | `uv run skills/oss/manim/scripts/preflight.py` |
| `motion-canvas` | `node skills/oss/motion-canvas/scripts/preflight.mjs` |
| `threejs` | `node skills/oss/threejs/scripts/preflight.mjs` |
| `wgpu-shaders` | `python skills/oss/wgpu-shaders/scripts/preflight.py` |
| `remotion` | `node skills/source-available/remotion/scripts/preflight.mjs` |
| `gsap-motion` | `node skills/proprietary-free/gsap-motion/scripts/preflight.mjs` |

## Example prompts

- **manim** — "Animate solving x + 10 = 1 step by step." · "Explain integrals as area under a curve, with Riemann rectangles getting finer." · "Visually explain the Pythagorean theorem."
- **motion-canvas** — "Explain how a neural network learns, as an animated chart story." · "Make a 3-scene product walkthrough for a CLI tool."
- **threejs** — "Studio-lit product spin with a slow dolly, 4 seconds." · "Seeded particle wave field with a camera fly-through."
- **wgpu-shaders** — "A 6-second seamless-looping plasma piece with a sunset palette." · "An SDF shape-morph grid at 60 fps."
- **remotion** — "A 15-second beat-synced kinetic-type launch trailer." · "Walk through a dashboard UI with captions and a data callout."
- **gsap-motion** — "A landing-page hero intro that renders as both a live page and an MP4." · "A 6-second staggered stat-card reveal."

## License

Repo scaffolding is MIT (`LICENSE`). Each skill dir carries its own `LICENSE`
or `LICENSE.note` with upstream terms — the skill license governs the skill.
