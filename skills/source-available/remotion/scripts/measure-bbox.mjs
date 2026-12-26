#!/usr/bin/env node
// Bounding box of pixels near a colour in one video frame — "measure, don't eyeball".
// Copy into the project, then:
//   node scripts/measure-bbox.mjs out/draft.mp4 40 "#0E0E11" [tolerance=40] [y0=100] [y1=980] [width=1920] [height=1080]
// Reports the bbox, its centre, and the centre's offset from frame centre.
// Use it to calibrate centering shifts and edge clearance numerically.
import {execFileSync} from 'node:child_process';

const [video, frameArg, hex, tolArg, y0Arg, y1Arg, wArg, hArg] = process.argv.slice(2);
if (!video || frameArg === undefined || !hex) {
  console.error('usage: measure-bbox.mjs <video> <frame> <#rrggbb> [tolerance] [y0] [y1] [width] [height]');
  process.exit(2);
}
const W = Number(wArg ?? 1920);
const H = Number(hArg ?? 1080);
const frame = Number(frameArg);
const tol = Number(tolArg ?? 40);
const y0 = Number(y0Arg ?? 100);
const y1 = Number(y1Arg ?? 980);
const target = [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16));

const raw = execFileSync(
  'ffmpeg',
  ['-v', 'error', '-i', video, '-vf', `select=eq(n\\,${frame})`, '-fps_mode', 'vfr', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
  {maxBuffer: W * H * 3 + 1024},
);

let minX = W, minY = H, maxX = -1, maxY = -1, count = 0;
for (let y = y0; y < y1; y++) {
  for (let x = 0; x < W; x++) {
    const o = (y * W + x) * 3;
    if (Math.abs(raw[o] - target[0]) <= tol && Math.abs(raw[o + 1] - target[1]) <= tol && Math.abs(raw[o + 2] - target[2]) <= tol) {
      count++;
      if (x < minX) minX = x;
      if (x > maxX) maxX = x;
      if (y < minY) minY = y;
      if (y > maxY) maxY = y;
    }
  }
}
if (count === 0) {
  console.log(`frame ${frame}: no pixels near ${hex}`);
} else {
  const cx = (minX + maxX) / 2;
  const cy = (minY + maxY) / 2;
  console.log(
    `frame ${frame} ${hex}: x ${minX}..${maxX} (w ${maxX - minX + 1}, centre ${cx}, off ${cx - W / 2}) · y ${minY}..${maxY} (h ${maxY - minY + 1}, centre ${cy}, off ${cy - H / 2}) · px ${count}`,
  );
}
