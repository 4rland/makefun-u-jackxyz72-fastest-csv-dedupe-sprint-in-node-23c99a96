#!/usr/bin/env python3
"""Writes the entry text: a short Node program (main.mjs) that deduplicates
CSV rows -- header once unchanged, exact duplicate data rows removed keeping
the first occurrence in original order, whole-line comparison, one trailing
empty line ignored, every output line newline-terminated."""

import os

ENTRY = """import { readFileSync, writeFileSync, readdirSync, mkdirSync } from 'node:fs';
// Dedupe every /input/<id>.in into /output/<id>.out.
mkdirSync('/output', { recursive: true });
for (const name of readdirSync('/input')) {
  if (!name.endsWith('.in')) continue;
  const lines = readFileSync('/input/' + name, 'utf8').split('\\n');
  if (lines.at(-1) === '') lines.pop(); // ignore one trailing empty line
  const seen = new Set();
  const out = lines.length ? [lines[0]] : []; // header once, unchanged
  for (let i = 1; i < lines.length; i++) { // one pass, one Set lookup per row
    const size = seen.size;
    seen.add(lines[i]);
    if (seen.size > size) out.push(lines[i]); // first occurrence wins
  }
  writeFileSync('/output/' + name.slice(0, -3) + '.out',
    out.length ? out.join('\\n') + '\\n' : '');
}
"""


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
