// Entry point for the 3 December 2026 news-image entry.
//
// What this program is for: the make.fun "news in one image" competition
// asks for a single picture that sums up the day's world news. The artwork
// itself was drawn ahead of time (see draw.py for how it was produced) and
// is committed to this repository as entry.png beside this file.
//
// What this program does at grading time: it delivers those exact bytes to
// the grader's output location with a plain file copy. There is no drawing,
// no clock access and no network use here, so the result is identical on
// every run and cannot drift between the practice and scored passes.

import fs from "node:fs";
import path from "node:path";
import url from "node:url";

const repoDir = path.dirname(url.fileURLToPath(import.meta.url));
const source = path.join(repoDir, "entry.png");

// The output-copy step: the grader tells us where to deliver the image
// through MAKEFUN_OUTPUT_DIR (falling back to /output when unset). Create
// that directory if needed, then copy the committed artwork into it under
// the same file name the scorer expects.
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
fs.mkdirSync(outDir, { recursive: true });
const target = path.join(outDir, "entry.png");
fs.copyFileSync(source, target);

// A short copy would hand the judge a broken picture, so verify the byte
// count matches the source exactly and fail loudly if it does not.
const sourceBytes = fs.statSync(source).size;
const targetBytes = fs.statSync(target).size;
if (targetBytes !== sourceBytes) {
  throw new Error(`incomplete copy: ${targetBytes} of ${sourceBytes} bytes`);
}
console.log(`wrote ${target} (${targetBytes} bytes)`);
