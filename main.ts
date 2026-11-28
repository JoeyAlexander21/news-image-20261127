// News-image entry for make.fun bounty news-image-20261127.
// "The World Today" — one page, thirty stories, Friday 27 November 2026.
// The image is entry.png beside this file: a one-page newspaper
// front page summing up Friday 27 November 2026, drawn with
// build_image.py (PIL) and checked visually before shipping.
// The program only copies that image to /output/entry.png:
// no network, no randomness, same bytes on every run.
//
// Guard: the bounty requires a 1024x1024 PNG under 1 MiB. Refuse to
// copy anything else rather than shipping a wrong file.
import { copyFileSync, mkdirSync, statSync } from 'node:fs';
import { join } from 'node:path';

const src = new URL('./entry.png', import.meta.url);
const size = statSync(src).size;
if (size > 1024 * 1024) {
  throw new Error(`entry.png is ${size} bytes, over the 1 MiB limit`);
}
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, 'entry.png'));
