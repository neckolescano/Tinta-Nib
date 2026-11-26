#!/usr/bin/env node
// Renders one PNG still per storyboard scene so the video can be checked
// before the full render.
// Usage: node scripts/keyframes.mjs <storyboard.json> <compositionId> [entry] [fps]
//   entry defaults to src/index.ts, fps defaults to 30.
// Each still is taken 70% of the way into its scene: late enough that entrance
// animations have settled, early enough to come before the exit transition.
// Output: out/keyframes/<scene-id>.png

import { readFileSync, mkdirSync } from "node:fs";
import { execFileSync } from "node:child_process";

const [storyboardPath, compId, entry = "src/index.ts", fpsArg = "30"] = process.argv.slice(2);
if (!storyboardPath || !compId) {
  console.error("Usage: node scripts/keyframes.mjs <storyboard.json> <compositionId> [entry] [fps]");
  process.exit(1);
}

const fps = Number(fpsArg);
if (!Number.isFinite(fps) || fps <= 0) {
  console.error(`Invalid fps: ${fpsArg}`);
  process.exit(1);
}

let scenes;
try {
  const parsed = JSON.parse(readFileSync(storyboardPath, "utf8"));
  scenes = Array.isArray(parsed) ? parsed : parsed.scenes;
  if (!Array.isArray(scenes) || scenes.length === 0) throw new Error("no scenes array found");
} catch (err) {
  console.error(`Could not read storyboard ${storyboardPath}: ${err.message}`);
  process.exit(1);
}

mkdirSync("out/keyframes", { recursive: true });
const npx = process.platform === "win32" ? "npx.cmd" : "npx";

let failed = 0;
for (const s of scenes) {
  if (typeof s.start !== "number" || typeof s.duration !== "number" || !s.id) {
    console.error(`Skipping scene with missing id/start/duration: ${JSON.stringify(s)}`);
    failed++;
    continue;
  }
  const frame = Math.round((s.start + s.duration * 0.7) * fps);
  const out = `out/keyframes/${s.id}.png`;
  try {
    execFileSync(npx, ["remotion", "still", entry, compId, out, `--frame=${frame}`], {
      stdio: "inherit",
      shell: process.platform === "win32",
    });
    console.log(`OK  ${s.id} (frame ${frame}) -> ${out}`);
  } catch {
    console.error(`FAIL ${s.id} (frame ${frame})`);
    failed++;
  }
}

console.log(`\n${scenes.length - failed}/${scenes.length} keyframes rendered. Open each PNG and review it.`);
process.exit(failed ? 1 : 0);
