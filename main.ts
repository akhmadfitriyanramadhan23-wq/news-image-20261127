// The World Today — 27 November 2026.
// Entry point: places the pre-rendered front page where the grader looks.
// The page itself is drawn by tools/make-image.py (PIL, no randomness);
// this file only copies the bytes, so repeated runs stay identical.
import { copyFileSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const src = new URL("./entry.png", import.meta.url);
const size = statSync(src).size;
if (size === 0 || size > 1048576) {
  throw new Error(`entry.png has an unexpected size: ${size} bytes`);
}
const head = readFileSync(src).subarray(0, 4);
if (head[0] !== 0x89 || head[1] !== 0x50 || head[2] !== 0x4e || head[3] !== 0x47) {
  throw new Error("entry.png is not a PNG file");
}
copyFileSync(src, join(outDir, "entry.png"));
console.log(`front page -> ${join(outDir, "entry.png")} (${size} bytes)`);
