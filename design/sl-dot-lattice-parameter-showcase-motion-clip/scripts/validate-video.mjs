#!/usr/bin/env node
// Validates a rendered clip: H.264, yuv420p (limited range), 30 fps, one of the supported canvases (16:9, 9:16, 4:3,
// 3:4; 1280×720 is the marketplace's own recording), duration bounds, and no flat (blank) frame among six evenly
// spaced samples.
//
// Usage: node scripts/validate-video.mjs <file.mp4> [--min-seconds N] [--max-seconds N] [--fps 30] [--aspect 16:9]
//                                        [--width W --height H] [--min-short 720] [--no-frame-check]
// The marketplace runs it as `<file> --min-seconds 5 --max-seconds 90` on its 1280×720 recording of the preview.
// An optional video-spec.json beside this script narrows the defaults: {"aspects": ["16:9"], "fps": 30, "minShortSide": 720}.
// Needs only Node and ffprobe/ffmpeg on PATH: the installed package has no node_modules.
import { execFileSync } from "node:child_process";
import { existsSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const RATIOS = { "16:9": 16 / 9, "9:16": 9 / 16, "4:3": 4 / 3, "3:4": 3 / 4 };
const BLANK_STD = 0.002; // grey standard deviation (0–1) below which a frame is flat: the research tooling's threshold
const USAGE = "usage: validate-video.mjs <file.mp4> [--min-seconds N] [--max-seconds N] [--fps 30] [--aspect 16:9] [--width W --height H] [--min-short 720] [--no-frame-check]";

const args = process.argv.slice(2);
const file = args[0];
if (!file || file.startsWith("--")) {
  console.error(USAGE);
  process.exit(2);
}
const val = (k) => {
  const i = args.indexOf(k);
  return i >= 0 ? args[i + 1] : undefined;
};
const numOpt = (k, d) => (val(k) === undefined ? d : Number(val(k)));
const specFile = join(dirname(fileURLToPath(import.meta.url)), "video-spec.json");
const spec = existsSync(specFile) ? JSON.parse(readFileSync(specFile, "utf8")) : {};
const aspects = val("--aspect") ? val("--aspect").split(",") : (spec.aspects ?? Object.keys(RATIOS));
for (const a of aspects)
  if (!RATIOS[a]) {
    console.error(`unknown aspect ${a} (supported: ${Object.keys(RATIOS).join(", ")})`);
    process.exit(2);
  }
const wantFps = numOpt("--fps", spec.fps ?? 30);
const minShort = numOpt("--min-short", spec.minShortSide ?? 720);

let info;
try {
  info = JSON.parse(execFileSync("ffprobe", ["-v", "error", "-print_format", "json", "-show_format", "-show_streams", file], { encoding: "utf8" }));
} catch {
  console.error(`FAIL ${file}\n  - ffprobe could not read it: is FFmpeg installed and is the file a finished video?`);
  process.exit(1);
}
const v = info.streams?.find((s) => s.codec_type === "video");
const problems = [];
const duration = Number(info.format?.duration);
let fps = 0;
let aspect = null;
if (!v) problems.push("no video stream");
else {
  if (v.codec_name !== "h264") problems.push(`codec ${v.codec_name}, expected h264`);
  if (v.pix_fmt === "yuvj420p" || v.color_range === "pc")
    problems.push(`full-range video (${v.pix_fmt}${v.color_range ? `, ${v.color_range}` : ""}): encode with -vf scale=out_range=tv -pix_fmt yuv420p -color_range tv`);
  else if (v.pix_fmt !== "yuv420p") problems.push(`pixel format ${v.pix_fmt}, expected yuv420p (plays everywhere)`);
  const [n, d] = String(v.avg_frame_rate).split("/").map(Number);
  fps = d ? n / d : n;
  if (!(Math.abs(fps - wantFps) <= 0.1)) problems.push(`frame rate ${Number.isFinite(fps) ? fps.toFixed(2) : v.avg_frame_rate}, expected ${wantFps}`);
  if (v.width % 2 || v.height % 2) problems.push(`odd dimensions ${v.width}×${v.height}`);
  if (v.sample_aspect_ratio && !["1:1", "0:1", "N/A"].includes(v.sample_aspect_ratio)) problems.push(`non-square pixels (SAR ${v.sample_aspect_ratio})`);
  const r = v.width / v.height;
  aspect = aspects.find((a) => Math.abs(r / RATIOS[a] - 1) <= 0.01) ?? null;
  if (!aspect) problems.push(`${v.width}×${v.height} is not ${aspects.length > 1 ? "one of " : ""}${aspects.join(", ")}`);
  if (Math.min(v.width, v.height) < minShort) problems.push(`${v.width}×${v.height} is below ${minShort}p`);
  const w = numOpt("--width", 0);
  const h = numOpt("--height", 0);
  if (w && v.width !== w) problems.push(`width ${v.width}, expected ${w}`);
  if (h && v.height !== h) problems.push(`height ${v.height}, expected ${h}`);
}
if (!(duration > 0)) problems.push("unknown duration");
if (duration < numOpt("--min-seconds", 0)) problems.push(`duration ${duration.toFixed(2)} s is too short (min ${numOpt("--min-seconds", 0)} s)`);
if (duration > numOpt("--max-seconds", 3600)) problems.push(`duration ${duration.toFixed(2)} s is too long (max ${numOpt("--max-seconds", 3600)} s)`);

// six evenly spaced frames, as reviewers and catalogue tools sample a clip: none may be a flat field
let sampled = 0;
if (v && duration > 0 && !args.includes("--no-frame-check")) {
  for (let k = 0; k < 6; k++) {
    const t = ((k + 0.5) / 6) * duration;
    let px;
    try {
      px = execFileSync("ffmpeg", ["-v", "error", "-ss", t.toFixed(3), "-i", file, "-frames:v", "1", "-vf", "scale=160:-2,format=gray", "-f", "rawvideo", "-"], { maxBuffer: 1 << 24 });
    } catch {
      problems.push(`could not decode the frame at ${t.toFixed(2)} s`);
      continue;
    }
    if (!px.length) {
      problems.push(`no frame at ${t.toFixed(2)} s`);
      continue;
    }
    let sum = 0;
    let sq = 0;
    for (const p of px) {
      sum += p;
      sq += p * p;
    }
    const mean = sum / px.length;
    const std = Math.sqrt(Math.max(0, sq / px.length - mean * mean)) / 255;
    sampled++;
    if (std < BLANK_STD) problems.push(`the frame at ${t.toFixed(2)} s is blank (a flat field, grey std ${std.toFixed(4)})`);
  }
}

if (problems.length) {
  console.error(`FAIL ${file}`);
  for (const p of problems) console.error(`  - ${p}`);
  process.exit(1);
}
console.log(`OK ${file} (${duration.toFixed(2)} s, ${v.width}×${v.height} ${aspect}, ${fps.toFixed(0)} fps, h264 yuv420p${sampled ? `; ${sampled} evenly spaced frames, none blank` : ""})`);
