"""Write the Node CSV dedupe program to /output/entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief: correct dedupe first (header once unchanged, exact
# duplicate data rows dropped keeping first occurrence and order, rows
# compared as whole lines, one trailing empty line ignored, every
# output line newline-terminated), then speed, leanness, clarity.
# The entry is one pass: split once, a Set for O(1) row lookups, join
# once — no per-row string building, no second pass. The id comes from
# argv when given, or from the sole /input/*.in file otherwise, so the
# program runs as `node main.mjs <id>` or bare against /input/<id>.in.
ENTRY = """import { readFileSync, writeFileSync, mkdirSync, readdirSync } from 'node:fs';

const id = process.argv[2] ??
  readdirSync('/input').find((f) => f.endsWith('.in'))?.slice(0, -3);
const lines = readFileSync(`/input/${id}.in`, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop(); // ignore one trailing empty line
const [header, ...rows] = lines;
const seen = new Set();
const out = header === undefined ? [] : [header];
for (const row of rows) {
  if (!seen.has(row)) { seen.add(row); out.push(row); }
}
mkdirSync('/output', { recursive: true });
writeFileSync(`/output/${id}.out`, out.length ? out.join('\\n') + '\\n' : '');
"""


def main():
    # Gate: UTF-8 text of 1 to 1000 characters, not only white space.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
