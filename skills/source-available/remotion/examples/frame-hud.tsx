import {AbsoluteFill, useCurrentFrame} from "remotion";

// Review HUD: timecode + frame counter + beat indicator. Difference-blended
// white stays legible on any background, and the frame number makes every
// contact-sheet tile self-identifying (see quality-loop.md §3).
const pad = (n: number, l = 2) => String(n).padStart(l, "0");

export const FrameHud: React.FC<{fps: number; framesPerBeat: number}> = ({fps, framesPerBeat}) => {
  const f = Math.floor(useCurrentFrame());
  const beat = Math.floor(f / framesPerBeat) % 4;
  const box: React.CSSProperties = {
    position: "absolute",
    fontFamily: "monospace",
    fontSize: 18,
    letterSpacing: "0.12em",
    color: "#FFFFFF",
    whiteSpace: "pre",
    fontVariantNumeric: "tabular-nums",
  };
  return (
    <AbsoluteFill style={{mixBlendMode: "difference"}}>
      <div style={{...box, left: 64, bottom: 44}}>
        {`00:00:${pad(Math.floor(f / fps))}:${pad(f % fps)}   F ${pad(f, 4)}`}
      </div>
      <div style={{...box, right: 64, bottom: 44, display: "flex", gap: 7}}>
        {[0, 1, 2, 3].map((i) => (
          <div
            key={i}
            style={{
              width: 11,
              height: 11,
              border: "2px solid #FFFFFF",
              background: i === beat ? "#FFFFFF" : "transparent",
            }}
          />
        ))}
      </div>
    </AbsoluteFill>
  );
};
