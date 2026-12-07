// news-image-20261206 — "The World Today — 6 December 2026" (v2, full-day edition)
// Copies the prebuilt front-page image to the judge output location.
// The repo is read-only at judge time, so this never re-renders.
import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "assets", "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const target = join(outDir, "entry.png");

const bytes = readFileSync(source);

// Validate the prebuilt image before shipping it: PNG signature, then
// the IHDR width/height must be exactly 1024x1024 and size <= 1 MiB.
const PNG_SIGNATURE = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
for (let i = 0; i < PNG_SIGNATURE.length; i++) {
  if (bytes[i] !== PNG_SIGNATURE[i]) throw new Error("assets/entry.png is not a PNG");
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  throw new Error(`expected 1024x1024, got ${width}x${height}`);
}
if (bytes.length > 1024 * 1024) throw new Error("entry.png exceeds 1 MiB");

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);
console.log(`entry.png written: ${bytes.length} bytes`);
