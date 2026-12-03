// news-image-20261203: a one-page newspaper front page summing up Thursday
// 3 December 2026's world news. The image is drawn deterministically by
// tools/draw_frontpage.py and shipped as entry.png beside this file; this
// program (Node 22, standard library only) copies it to the output
// directory. Outside the grader's container, MAKEFUN_OUTPUT_DIR stands
// in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });

// Validate the shipped image before copying: whole PNG, at most 1 MiB.
const src = new URL('./entry.png', import.meta.url);
const bytes = readFileSync(src);
const pngMagic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!bytes.subarray(0, 8).equals(pngMagic)) throw new Error('entry.png is not a PNG');
if (statSync(src).size > 1048576) throw new Error('entry.png exceeds 1 MiB');
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width > 1024 || height > 1024) throw new Error('entry.png exceeds 1024x1024');
copyFileSync(src, join(outDir, 'entry.png'));
