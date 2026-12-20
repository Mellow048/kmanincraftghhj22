#!/usr/bin/env node
// Checks an "In this town" script or Kmanincraft `narration.md` against measured pace and beat shape.
// Adapted from https://github.com/viewgum/in-this-town-story-skill (CC BY 4.0: https://creativecommons.org/licenses/by/4.0/).
// Modifications for kmanincraftghhj22:
//   - Parses fenced ```narration blocks from narration.md, strips [01] shot prefixes & # clip / @word markers
//   - Adds --allow-final-cta so a single story-locked closing CTA warns instead of failing (mid-story CTAs still FAIL)
//   - Adds Kmanincraft AI-cliche checks (WARN)
//
// Node 18+, zero dependencies.
// Usage: node scripts/check_itt_script.mjs [--seconds 90] [--allow-final-cta] [--json] <file>  (or pipe stdin)
// Exit 0: no FAIL (WARN lines are advice). Exit 1: >=1 FAIL. Exit 2: bad usage or empty script.
import { readFileSync } from "node:fs";
import { pathToFileURL } from "node:url";

export const WPM = 264; // median read of 30 measured transcripts (viewgum/in-this-town-story-skill)
export const WORDS_PER_SECOND = WPM / 60; // 4.4

const BANNED_ALWAYS = [
  [/\b(?:it was|it had all been) (?:all )?(?:just )?a dream\b|\bthen I woke up\b/i, "ends in a dream"],
  [/\band that'?s when I learned\b|\bthe moral\b|\blesson (?:is|was) that\b/i, "says a lesson out loud"],
  [/\bpart (?:two|2)\b|\bto be continued\b/i, "asks for a part two"],
];

const CTA_PATTERN = /\bfollow (?:for|me|us)\b|\bsubscribe\b|\blike and (?:share|subscribe)\b|\bhit the like\b/i;

const AI_CLICHES = [
  /\bnobody knew\b/i,
  /\blittle did (?:they|he|she|I|we) know\b/i,
  /\beverything changed\b/i,
  /\bin a world where\b/i,
  /\bdeep down\b/i,
  /\ba quiet lesson\b/i,
  /\bsome say\b/i,
  /\bhave you ever wondered\b/i,
];

/** Extracts spoken narration lines from either plain text or a Kmanincraft narration.md file. */
export function extractSpoken(raw) {
  const fenced = raw.match(/```narration[^\n]*\n([\s\S]*?)```/i);
  const body = fenced ? fenced[1] : raw;
  return body
    .split(/\r?\n/)
    .map((line) => line.trim())
    .filter((line) => line && !line.startsWith("#") && !line.startsWith("//"))
    .map((line) =>
      line
        .replace(/^\[[0-9]+[a-z]?\]\s*/i, "") // strip [01] / [01a] cue IDs
        .replace(/`[^`]*`/g, " ")
        .replace(/\s+@[\w.-]+/g, "") // strip inline @word markers
        .replace(/\s{2,}/g, " ")
        .trim(),
    )
    .filter((line) => /\p{L}/u.test(line))
    .join("\n");
}

/** Splits text into sentences (one per line, plus splits after . ! ? before a new sentence). */
export function sentences(text) {
  return text
    .split(/\n+/)
    .flatMap((line) => line.split(/(?<=[.!?]["”’]?)\s+(?=["“A-Z0-9])/))
    .map((s) => s.trim())
    .filter((s) => /\p{L}/u.test(s));
}

export const wordCount = (text) => (text.match(/[\p{L}\p{N}][\p{L}\p{N}'’-]*/gu) ?? []).length;

const median = (values) => {
  if (!values.length) return 0;
  const sorted = [...values].sort((a, b) => a - b);
  const mid = Math.floor(sorted.length / 2);
  return sorted.length % 2 ? sorted[mid] : (sorted[mid - 1] + sorted[mid]) / 2;
};

function placeOf(list, test) {
  let before = 0;
  const total = list.reduce((sum, s) => sum + wordCount(s), 0);
  for (const s of list) {
    if (test.test(s)) return Math.round((100 * before) / Math.max(total, 1));
    before += wordCount(s);
  }
  return null;
}

/** Runs all checks: { words, seconds, sentences, results: [{ level, check, detail }] }. */
export function checkScript(rawText, { seconds, allowFinalCta = false } = {}) {
  const text = extractSpoken(rawText);
  const list = sentences(text);
  const words = list.reduce((sum, s) => sum + wordCount(s), 0);
  const lengths = list.map(wordCount);
  const out = [];
  const add = (level, check, detail) => out.push({ level, check, detail });

  const first = list[0] ?? "";
  if (/^(?:In (?:this|my) (?:town|world)),/i.test(first)) add("PASS", "rule first", `"${first}"`);
  else {
    add(
      "FAIL",
      "rule first",
      `the first sentence should state the rule and start "In this town," (got "${first.slice(0, 80)}")`,
    );
  }
  const ruleWords = wordCount(first);
  add(
    ruleWords >= 8 && ruleWords <= 12 ? "PASS" : "WARN",
    "rule length",
    `${ruleWords} words (measured rule sentence: 8 to 12, median 12)`,
  );

  const est = words / WORDS_PER_SECOND;
  add("PASS", "length", `${words} words, about ${Math.round(est)} s at ${WPM} WPM`);
  if (seconds) {
    const target = Math.round(seconds * WORDS_PER_SECOND);
    const off = Math.abs(words - target) / target;
    add(
      off <= 0.15 ? "PASS" : "WARN",
      "length vs target",
      `aimed at ${seconds} s (~${target} words); this is ${Math.round(off * 100)}% ${words > target ? "over" : "under"}`,
    );
  }

  const med = median(lengths);
  add(
    med <= 9 ? "PASS" : "WARN",
    "sentence length",
    `median ${med} words/sentence across ${list.length} sentences (measured median: 7)`,
  );
  const long = list.filter((s) => wordCount(s) > 16);
  add(
    long.length ? "WARN" : "PASS",
    "long sentences",
    long.length
      ? `${long.length} over 16 words; split into one picture each: ${long.map((s) => `"${s.slice(0, 60)}..."`).join(" ")}`
      : "none over 16 words",
  );

  add(
    /\bI\b/.test(text) ? "PASS" : "WARN",
    "first person",
    /\bI\b/.test(text) ? 'told as "I"' : 'no "I": 27 of 30 measured scripts use first person "I"',
  );

  const trouble = placeOf(list, /^(?:Until|Then (?:one|came)|One (?:day|morning|afternoon|night|evening)|But one)\b/i);
  add(
    trouble === null ? "WARN" : trouble >= 20 && trouble <= 45 ? "PASS" : "WARN",
    "the trouble",
    trouble === null
      ? 'no turn line like "Until one afternoon" or "One night"; measured trouble lands near 35%'
      : `at ${trouble}% of words (measured: ~35%)`,
  );

  const idea = placeOf(list, /\b(?:that'?s when I realized|then I realized|and I thought|I looked down|I knew|suddenly I saw)\b/i);
  add(
    idea === null ? "WARN" : idea >= 50 && idea <= 75 ? "PASS" : "WARN",
    "the idea",
    idea === null
      ? 'no realization line like "That\'s when I realized"; measured idea lands near 64%'
      : `at ${idea}% of words (measured: ~64%)`,
  );

  const last = list.at(-1) ?? "";
  add(
    wordCount(last) <= 12 ? "PASS" : "WARN",
    "last line",
    `${wordCount(last)} words: "${last}" (measured last line: ~8 words echoing the rule with one change)`,
  );

  const nowLine = placeOf(list, /^Now\b/);
  add(
    nowLine !== null && nowLine >= 80 ? "PASS" : "WARN",
    "new normal",
    nowLine !== null && nowLine >= 80
      ? `line starting "Now" at ${nowLine}%`
      : 'no line starting "Now" near the end (93-100% in measured scripts)',
  );

  const quotes = (text.match(/["“][^"”]+["”]/g) ?? []).length;
  add(quotes <= 6 ? "PASS" : "WARN", "quoted lines", `${quotes} quoted (measured median: 3)`);

  for (const [pattern, what] of BANNED_ALWAYS) {
    const hit = list.find((s) => pattern.test(s));
    if (hit) add("FAIL", "never", `${what}: "${hit.slice(0, 80)}"`);
  }

  for (let i = 0; i < list.length; i++) {
    if (!CTA_PATTERN.test(list[i])) continue;
    const isFinal = i === list.length - 1;
    if (isFinal && allowFinalCta) {
      add("WARN", "final cta", `closing CTA allowed by --allow-final-cta: "${list[i].slice(0, 80)}"`);
    } else {
      add("FAIL", "never", `asks viewer to follow/like/subscribe: "${list[i].slice(0, 80)}"`);
    }
  }

  const clicheHits = AI_CLICHES.map((re) => list.find((s) => re.test(s))).filter(Boolean);
  if (clicheHits.length) {
    add("WARN", "ai cliches", `${clicheHits.length} flagged: ${clicheHits.map((s) => `"${s.slice(0, 60)}"`).join(", ")}`);
  } else {
    add("PASS", "ai cliches", "none detected");
  }

  return { words, seconds: Math.round(est), sentences: list.length, results: out };
}

function main(argv) {
  const args = argv.slice(2);
  const json = args.includes("--json");
  const allowFinalCta = args.includes("--allow-final-cta");
  const at = args.indexOf("--seconds");
  const seconds = at >= 0 ? Number(args[at + 1]) : undefined;
  if (at >= 0 && !(seconds > 0)) {
    console.error("--seconds needs a positive number, such as 60 or 90");
    return 2;
  }
  const file = args.filter((a, i) => !a.startsWith("--") && (at < 0 || i !== at + 1))[0];
  let text;
  try {
    text = readFileSync(file ?? 0, "utf8");
  } catch {
    console.error(
      "usage: node scripts/check_itt_script.mjs [--seconds 90] [--allow-final-cta] [--json] <script-or-narration.md>",
    );
    return 2;
  }
  if (!extractSpoken(text).trim()) {
    console.error("no spoken script text found");
    return 2;
  }
  const report = checkScript(text, { seconds, allowFinalCta });
  if (json) console.log(JSON.stringify(report, null, 2));
  else {
    for (const r of report.results) console.log(`${r.level.padEnd(4)}  ${r.check}: ${r.detail}`);
    const fails = report.results.filter((r) => r.level === "FAIL").length;
    const warns = report.results.filter((r) => r.level === "WARN").length;
    console.log(`\n${fails} FAIL, ${warns} WARN`);
  }
  return report.results.some((r) => r.level === "FAIL") ? 1 : 0;
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  process.exitCode = main(process.argv);
}
