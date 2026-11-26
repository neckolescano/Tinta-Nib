# Remotion patterns

## Contents
- Core API
- Video.tsx with transitions
- Kinetic headline (word stagger)
- Stat counter
- Logo reveal
- Device frame with screen recording
- Captions
- Music with fade out

## Core API
| Need | Use |
|------|-----|
| Current frame inside a component | `const frame = useCurrentFrame()` |
| fps, width, height, duration | `const { fps, width, height, durationInFrames } = useVideoConfig()` |
| Map frame → value | `interpolate(frame, [0, 20], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })` |
| Physical motion 0 → 1 | `spring({ frame, fps, config: { damping: 200 } })` |
| Delay a spring | `spring({ frame: frame - 10, fps })` |
| Full-screen layer | `<AbsoluteFill>` |
| Show children from frame X for N frames | `<Sequence from={X} durationInFrames={N}>` (the frame resets to 0 inside) |
| Scenes back to back | `<Series>` / `<TransitionSeries>` |
| Files in public/ | `staticFile("logo.png")` |

## Video.tsx with transitions
```tsx
import { TransitionSeries, linearTiming } from "@remotion/transitions";
import { fade } from "@remotion/transitions/fade";
import { slide } from "@remotion/transitions/slide";
import storyboard from "../storyboard.json";
import { scenes } from "./scenes";

const FPS = 30;
const T = 15; // transition length in frames

export const Video: React.FC = () => (
  <TransitionSeries>
    {storyboard.scenes.map((s, i) => {
      const Scene = scenes[s.id];
      return (
        <React.Fragment key={s.id}>
          {i > 0 && (
            <TransitionSeries.Transition
              presentation={i % 3 === 0 ? slide() : fade()}
              timing={linearTiming({ durationInFrames: T })}
            />
          )}
          <TransitionSeries.Sequence durationInFrames={Math.round(s.duration * FPS) + (i > 0 ? T : 0)}>
            <Scene {...s} />
          </TransitionSeries.Sequence>
        </React.Fragment>
      );
    })}
  </TransitionSeries>
);
```
Transitions overlap neighbouring scenes, so each scene after the first gets `T` extra frames to keep the total length equal to the storyboard.

## Kinetic headline (word stagger)
```tsx
export const Headline: React.FC<{ text: string }> = ({ text }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center" }}>
      <h1 style={{ fontSize: 120, fontFamily: theme.display, color: theme.fg, display: "flex", gap: 28, flexWrap: "wrap", maxWidth: 1600, justifyContent: "center" }}>
        {text.split(" ").map((w, i) => {
          const p = spring({ frame: frame - i * 4, fps, config: { damping: 200 } });
          return (
            <span key={i} style={{ opacity: p, transform: `translateY(${(1 - p) * 40}px)` }}>{w}</span>
          );
        })}
      </h1>
    </AbsoluteFill>
  );
};
```

## Stat counter
```tsx
const value = interpolate(frame, [0, 40], [0, target], {
  easing: Easing.out(Easing.cubic), extrapolateLeft: "clamp", extrapolateRight: "clamp",
});
<span style={{ fontVariantNumeric: "tabular-nums" }}>{Math.round(value).toLocaleString()}{suffix}</span>
```
Use `tabular-nums` so the digits don't jitter while counting.

## Logo reveal
```tsx
const s = spring({ frame, fps, config: { damping: 12, stiffness: 120 } });
const mask = interpolate(frame, [10, 30], [0, 100], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
<Img src={staticFile("logo.svg")} style={{ transform: `scale(${s})`, width: 360 }} />
<div style={{ clipPath: `inset(0 ${100 - mask}% 0 0)`, fontSize: 72 }}>{productName}</div>
```

## Device frame with screen recording
```tsx
const zoom = interpolate(frame, [60, 90], [1, 1.6], { easing: Easing.bezier(0.16, 1, 0.3, 1), extrapolateLeft: "clamp", extrapolateRight: "clamp" });
<div style={{ width: 1400, borderRadius: 24, overflow: "hidden", boxShadow: "0 40px 120px rgba(0,0,0,.45)", border: `12px solid ${theme.frame}` }}>
  <div style={{ transform: `scale(${zoom})`, transformOrigin: "70% 30%" }}>
    <OffthreadVideo src={staticFile("demo.mp4")} startFrom={0} muted />
  </div>
</div>
```
Set `transformOrigin` to the spot you want to zoom into, such as the button being clicked.

## Captions
Install `@remotion/captions`. Keep captions as `{ text, startMs, endMs }[]` in `public/captions.json`. Group into pages of 3–6 words with `createTikTokStyleCaptions({ captions, combineTokensWithinMilliseconds: 1200 })`, and highlight the word currently spoken. Place captions in the lower third, 44–56 px, with a solid or blurred plate behind them.

If there is a voiceover but no transcript, transcribe it first (for example with `@remotion/install-whisper-cpp`), then load the result.

## Music with fade out
```tsx
<Audio
  src={staticFile("music.mp3")}
  volume={(f) => interpolate(f, [0, 15, durationInFrames - 45, durationInFrames], [0, 0.35, 0.35, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })}
/>
```
Under a voiceover, keep music at 0.15–0.25.
