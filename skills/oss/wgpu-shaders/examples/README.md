# Examples — drop-in `scene.wgsl` files (wgpu 30, skill contract)

Technique demos, not house style: copy the contract setup lines (aspect
correction first, vignette last), then change the mechanism, palette, and
motion. Never ship these files' exact look.

```bash
cargo run --release -- --shader scene.wgsl --frames 120 --fps 60
```

(run from the video project dir; the skill's Phase 2/3 documents the full commands)

- `plasma.wgsl` — layered-sine flow + cosine palette + vignette. Render-verified.
  A "beautiful motion" opener pattern — re-cast the palette per piece.
- `sdf-shapes.wgsl` — morphing SDF tile grid (circle↔box), per-cell rotation,
  palette cycling. Render-verified. The "geometric motion" pattern.
