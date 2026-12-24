import {useId} from "react";
import {AbsoluteFill, useCurrentFrame} from "remotion";

// Deterministic film grain. feTurbulence is re-seeded from the frame number,
// so the same frame always renders the same grain. Mount OUTSIDE any motion
// blur (see blur-stage.tsx) so it is never averaged away.
export const GrainOverlay: React.FC<{width: number; height: number; opacity: number}> = ({
  width,
  height,
  opacity,
}) => {
  const frame = Math.floor(useCurrentFrame());
  const id = useId().replace(/:/g, "");
  return (
    <AbsoluteFill style={{mixBlendMode: "overlay", opacity, pointerEvents: "none"}}>
      <svg width={width} height={height}>
        <filter id={`grain-${id}`} x="0" y="0" width="100%" height="100%">
          <feTurbulence
            type="fractalNoise"
            baseFrequency="0.8"
            numOctaves={2}
            seed={frame % 113}
            stitchTiles="stitch"
          />
          <feColorMatrix
            type="matrix"
            values="0.33 0.33 0.33 0 0  0.33 0.33 0.33 0 0  0.33 0.33 0.33 0 0  0 0 0 0 1"
          />
        </filter>
        <rect width={width} height={height} filter={`url(#grain-${id})`} />
      </svg>
    </AbsoluteFill>
  );
};
