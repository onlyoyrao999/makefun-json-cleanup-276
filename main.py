#!/usr/bin/env python3
"""Write the JSON cleanup program (Node.js 22, standard library only).

The judged text is a self-contained JavaScript program: it reads a JSON
array of records from stdin, keeps the first record for each id, sorts
the survivors by ascending numeric id, and writes exactly the resulting
JSON array to stdout with every field preserved.
"""
import os

PROGRAM = """// JSON cleanup: keep the first record per id, sort by numeric id,
// and preserve every field. Node.js 22, standard library only.
"use strict";

let input = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => {
  input += chunk;
});
process.stdin.on("end", () => {
  const records = JSON.parse(input);

  // One pass: a Map remembers the first record seen for each id,
  // so later duplicates (whatever data they carry) are dropped.
  const firstById = new Map();
  for (const record of records) {
    if (!firstById.has(record.id)) {
      firstById.set(record.id, record);
    }
  }

  // Compare ids as numbers, never as strings, so negative ids and
  // large safe integers order correctly. The ternary comparison
  // also avoids any subtraction overflow near the safe-integer limit.
  const cleaned = [...firstById.values()].sort((a, b) =>
    a.id < b.id ? -1 : a.id > b.id ? 1 : 0
  );

  process.stdout.write(JSON.stringify(cleaned));
});
"""


def validate(program):
    """The gate accepts 1..1000 characters of non-blank UTF-8 text."""
    if not 1 <= len(program) <= 1000 or not program.strip():
        raise ValueError("entry text outside the 1..1000 character gate")
    program.encode("utf-8")
    return program


def main():
    validate(PROGRAM)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(PROGRAM)


if __name__ == "__main__":
    main()
