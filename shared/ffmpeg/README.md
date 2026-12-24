# Render encode recipes (ffmpeg)

Every video-producing skill in this repo encodes its final deliverable with
ffmpeg. These are the shared recipes so each skill doesn't reinvent flags.
(Skills carry a mirror at `references/ffmpeg.md` so an installed skill stays
self-contained; the canonical copy is `shared/ffmpeg/README.md`.)

## Requirement

`ffmpeg` on `PATH`. Verify with:

```bash
ffmpeg -version
```

Windows: `winget install Gyan.FFmpeg` — macOS: `brew install ffmpeg` — Linux: distro package.

## Standard encode (image frames -> 1080p60 MP4)

```bash
ffmpeg -y -framerate 60 -i frame_%04d.png -c:v libx264 -pix_fmt yuv420p -crf 18 final.mp4
```

## Extract a review frame (visual frame review)

```bash
ffmpeg -y -ss <seconds> -i final.mp4 -frames:v 1 review_<t>.png
```

## Contact sheet (many review frames -> one image)

Tile N frames into one image so beats can be reviewed side by side instead of
scrubbing. `select` is zero-based over the input file; with a range render
that restarts numbering, output frame `n` is composition frame `A+n`.

```bash
ffmpeg -y -v error -i out.mp4 \
  -vf "select='eq(n\,0)+eq(n\,30)+eq(n\,60)+eq(n\,90)',scale=640:-1,tile=4x1:padding=4:color=white" \
  -fps_mode vfr -frames:v 1 out/sheet.png
```

## Verify the delivered file

```bash
ffprobe -v error -show_entries stream=codec_name,width,height,avg_frame_rate,duration,sample_rate,channels \
  -of default=noprint_wrappers=1 final.mp4
```

Check: video codec + `WxH` + fps as planned; an audio stream present with the
expected sample rate/channels when the piece has sound; stream durations match.

Skills: prefer these shapes before inventing custom flags. Skill-specific
needs (concatenation, audio muxing, motion blur, etc.) live in that skill's
own docs.
