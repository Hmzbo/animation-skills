import {CameraMotionBlur} from "@remotion/motion-blur";
import {AbsoluteFill, Html5Audio, staticFile} from "remotion";
import {z} from "zod";

// Quality-tier props for the composition (see references/remotion-api.md).
// Draft: {motionBlurSamples: 0, grain: 0, audio: false} — fast iteration.
// Final: {motionBlurSamples: 6, grain: 0.07, audio: true} — delivery.
export const stageSchema = z.object({
  motionBlurSamples: z.number().int().min(0).max(16),
  grain: z.number().min(0).max(0.3),
  audio: z.boolean(),
});
export type StageProps = z.infer<typeof stageSchema>;

// Layering contract, as a component: blur wraps the STAGE only. Overlays,
// grain, and audio live outside it — blur must never average the grain or
// smear overlay text, and useCurrentFrame() must always be called inside
// the blur tree (i.e. inside `stage`). Use this inside a registered
// composition, e.g. <EffectLayers {...props} stage={<Scenes />}
// overlay={<FrameHud />} grainLayer={<GrainOverlay opacity={props.grain} />} />.
export const EffectLayers: React.FC<
  StageProps & {
    stage: React.ReactNode;
    overlay?: React.ReactNode;
    grainLayer: React.ReactNode;
    audioSrc?: string;
  }
> = ({motionBlurSamples, grain, audio, stage, overlay, grainLayer, audioSrc = "track.wav"}) => (
  <AbsoluteFill style={{background: "#0b0e14"}}>
    {motionBlurSamples > 1 ? (
      <CameraMotionBlur samples={motionBlurSamples} shutterAngle={180}>
        {stage}
      </CameraMotionBlur>
    ) : (
      stage
    )}
    {overlay}
    {grain > 0 ? grainLayer : null}
    {audio ? <Html5Audio src={staticFile(audioSrc)} /> : null}
  </AbsoluteFill>
);
