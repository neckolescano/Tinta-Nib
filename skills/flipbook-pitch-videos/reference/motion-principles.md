# Motion principles

## Timing (at 30 fps)
| Movement | Frames | Seconds |
|----------|--------|---------|
| Small UI element in (button, icon) | 8–12 | 0.27–0.4 |
| Headline in | 15–20 | 0.5–0.67 |
| Full-screen transition | 15–24 | 0.5–0.8 |
| Stagger between list items / words | 3–5 | 0.1–0.17 |
| Number count-up | 30–45 | 1–1.5 |
| Hold after an animation settles, before the next | 15+ | 0.5+ |

Exits are faster than entrances: about 60–70% of the entrance duration.

## Easing
- Never use linear motion for position or scale. It looks mechanical. Linear is fine for opacity and for constant pans.
- Entrances: ease-out (fast start, soft landing). Exits: ease-in.
- Default spring for UI-style moves: `spring({ frame, fps, config: { damping: 200 } })`. This gives a smooth landing with no overshoot.
- Playful or logo pops: `config: { damping: 12, stiffness: 120 }`. Small overshoot. Use at most once or twice per video.
- `interpolate` with `easing: Easing.bezier(0.16, 1, 0.3, 1)` gives a strong ease-out for slides and wipes.

## Composition
- Safe area: keep text at least 80 px from every edge at 1080p (5% margin). Vertical videos: also keep the bottom 20% clear of key text, where app UI covers it.
- Type sizes at 1080p: headline 96–140 px, subhead 56–72 px, body/captions 40–48 px.
- Maximum two typefaces. Use weight and size for hierarchy.
- Contrast: text over footage needs a scrim (a dark gradient at 40–60% opacity) or a solid plate.

## Choreography
- Move one thing at a time. The eye follows the thing that moves.
- Stagger related items (words of a headline, cards in a row) by 3–5 frames, in reading order.
- Connect scenes: carry a color, shape or element across a transition, so cuts feel intentional.
- Match motion to the voiceover: the key word appears on screen as it is spoken (within 3 frames).

## Things to avoid
- Everything animating at once.
- Bounce or overshoot on every element.
- Text on screen for less than 1.5 s.
- Spinning or 3D flips with no meaning.
- More than three transition styles in one video. Pick one main transition and one accent.
