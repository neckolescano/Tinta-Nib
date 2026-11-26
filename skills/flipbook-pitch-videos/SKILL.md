---
name: flipbook-pitch-videos
description: Plans, animates, edits and renders startup pitch and product videos with Remotion (React motion graphics) and FFmpeg (trimming, joining, audio). Use when the user asks for a pitch video, demo video, promo, explainer, motion graphics, animated titles, kinetic typography, captions, logo reveal, or wants to edit, cut, or add music to video footage.
---

# Flipbook: pitch and promo videos

Build videos as code: **Remotion** for motion graphics and composition, **FFmpeg** for working with existing footage. Every video goes through the same five steps. Do not skip the storyboard or the keyframe check.

## Workflow

Copy this checklist into your reply and tick it off as you go:

```
- [ ] 1. Brief: length, audience, aspect ratio, brand colors/fonts, assets
- [ ] 2. Storyboard: storyboard.json approved by the user
- [ ] 3. Build: one component per scene, timing from the storyboard
- [ ] 4. Check: render keyframe stills and look at them
- [ ] 5. Render: final MP4, report path, length and size
```

### 1. Brief
Ask only for what is missing. Defaults when the user has no preference:
- 1920×1080, 30 fps, 60–90 seconds, H.264 MP4
- Vertical (1080×1920) only for Reels, TikTok or Shorts
- Assets (logo, screenshots, screen recordings, music, voiceover) go in `public/`

### 2. Storyboard
Write `storyboard.json` before any animation code. Use the pitch structure in [reference/pitch-structure.md](reference/pitch-structure.md). Each scene:

```json
{ "id": "problem", "start": 5, "duration": 10, "onScreen": "Teams lose 6 hrs/week to manual reports", "voiceover": "...", "motion": "stat counter, counts 0→6", "asset": null }
```

Times are in seconds. Show the storyboard as a table and get a yes before building.

### 3. Build
Start a project if none exists:

```bash
npx create-video@latest --blank
npm i @remotion/transitions @remotion/google-fonts
```

Rules:
- One component per scene in `src/scenes/`. `Root.tsx` registers the composition. `Video.tsx` places scenes in a `<TransitionSeries>` using storyboard durations × fps.
- Put brand tokens (colors, fonts, spacing) in `src/theme.ts`. No hard-coded colors inside scenes.
- Animate only with `useCurrentFrame()`, `interpolate()` and `spring()`. CSS transitions and `setTimeout` do not render.
- Always pass `extrapolateLeft: "clamp", extrapolateRight: "clamp"` to `interpolate`.
- Load images with `<Img>` and `staticFile()`, video with `<OffthreadVideo>`, sound with `<Audio>`.
- Follow the timing and easing rules in [reference/motion-principles.md](reference/motion-principles.md).
- API details and ready-to-use patterns: [reference/remotion-patterns.md](reference/remotion-patterns.md).

### 4. Check (required)
Render one still per scene at its most important moment, then open each PNG and look at it:

```bash
node scripts/keyframes.mjs storyboard.json Pitch
```

This writes `out/keyframes/<scene-id>.png`. Check for: text cut off at the edges, text too small (body under 40 px at 1080p), low contrast, overlapping elements, empty frames. Fix and re-check before rendering.

### 5. Render

```bash
npx remotion render Pitch out/pitch.mp4 --codec=h264 --crf=18
```

Report the output path, duration and file size. Offer a vertical cut if the user will post it on social media.

## Editing existing footage
For trimming screen recordings, joining clips, replacing audio, adding music with ducking, burning captions or compressing for upload, use the FFmpeg recipes in [reference/ffmpeg-recipes.md](reference/ffmpeg-recipes.md). Run `ffprobe` on every input first. Never overwrite the user's original files; write to `out/`.

## Quality bar
- First 3 seconds hook the viewer: a bold claim, number or visual. No logo-only openings.
- One idea per scene. At most about 12 words on screen at once.
- Every text element is on screen long enough to read twice (about 0.3 s per word, minimum 1.5 s).
- Motion has a reason: reveal, emphasize, or connect. No random spinning or bouncing.
- Captions on by default. Most pitch videos are watched muted first.
- End on the ask (meeting, funding amount, sign-up URL) held for at least 3 seconds.
