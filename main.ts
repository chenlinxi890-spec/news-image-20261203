// Entry for news-image-20261203: copies the front-page image drawn by
// draw_news.py (entry.png, 1024x1024) to /output/entry.png.
// MAKEFUN_OUTPUT_DIR overrides /output for local runs.
import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(new URL("./entry.png", import.meta.url), join(outDir, "entry.png"));
console.log("wrote entry.png");
