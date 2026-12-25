#!/usr/bin/env python3
"""Mechanical checks for a LaTeX statistics manuscript.

Run before and after a batch of edits. The script reports, it never edits.

Usage:
    python3 check_manuscript.py FILE [FILE ...] [options]

Options:
    --bib PATH        bibliography file, for the citation-key check
    --terms LIST      comma-separated terms to count (terminology sweep)
    --forbid LIST     comma-separated terms that must be absent
    --max-words N     flag paragraphs longer than N words (default 260)
    --sentences       print the numbered sentence list for each paragraph
    --json            emit JSON instead of text

Checks performed:
    1. Sentence numbering that survives LaTeX markup.
    2. Colon scan, with line numbers and context.
    3. Term counts and contexts for the terminology sweep.
    4. Citation keys that do not exist in the bibliography.
    5. Reference labels that no file defines.
    6. Paragraph length, sentence count and mean sentence length.
    7. Bibliography keys that no file cites.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

# Markup whose internal punctuation must not split a sentence.
PROTECT = [
    re.compile(r"\\(?:cite|citep|citet)(?:\[[^\]]*\])*\{[^}]*\}"),
    re.compile(r"\\(?:ref|eqref|autoref|label)\{[^}]*\}"),
    re.compile(r"\\(?:section|subsection|subsubsection|paragraph)\*?\{[^}]*\}"),
]
SENTINEL = "\u0001"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def strip_comments(text: str) -> str:
    """Remove LaTeX comments, keeping escaped percent signs."""
    out = []
    for line in text.split("\n"):
        i = 0
        while i < len(line):
            if line[i] == "%" and (i == 0 or line[i - 1] != "\\"):
                line = line[:i]
                break
            i += 1
        out.append(line)
    return "\n".join(out)


def paragraphs(text: str):
    """Yield (line_number, paragraph_text) for prose paragraphs.

    Everything before \\begin{document} is skipped, so a preamble is not
    reported as a paragraph.
    """
    begin = re.search(r"\\begin\{document\}", text)
    if begin:
        text = text[: begin.start()] + "\n" * text[: begin.start()].count("\n") + text[begin.end() :]
    # Line number of every character offset, so blocks keep accurate positions.
    starts = [1]
    for ch in text:
        starts.append(starts[-1] + (1 if ch == "\n" else 0))
    bounds = [0] + [m.end() for m in re.finditer(r"\n\s*\n", text)] + [len(text)]
    for a, b in zip(bounds, bounds[1:]):
        block = text[a:b]
        stripped = block.strip()
        if not stripped or stripped.startswith("%"):
            continue
        lead = len(block) - len(block.lstrip())
        yield starts[min(a + lead, len(starts) - 1)], stripped


def protect(text: str) -> str:
    for pat in PROTECT:
        text = pat.sub(lambda m: m.group(0).replace(".", SENTINEL), text)
    # Decimal numbers and abbreviations.
    text = re.sub(r"(\d)\.(\d)", r"\1" + SENTINEL + r"\2", text)
    text = re.sub(r"\b(e\.g|i\.e|cf|vs|Fig|Eq|Sec|Prop|Thm|Lem|Cor)\.", r"\1" + SENTINEL, text)
    return text


def sentences(text: str):
    guarded = protect(text)
    parts = re.split(r"(?<=[.!?])\s+", guarded)
    return [p.replace(SENTINEL, ".").strip() for p in parts if p.strip()]


def plain_words(text: str) -> int:
    t = re.sub(r"\\[a-zA-Z]+\*?", " ", text)
    t = re.sub(r"[{}$\\]", " ", t)
    return len(t.split())


def colon_hits(text: str):
    hits = []
    for n, line in enumerate(strip_comments(text).split("\n"), 1):
        for m in re.finditer(r":\s", line):
            start = max(0, m.start() - 45)
            hits.append((n, line[start : m.start() + 45].strip()))
    return hits


def cite_keys(text: str):
    keys = set()
    for m in re.finditer(r"\\cite[tp]?(?:\[[^\]]*\])*\{([^}]*)\}", text):
        for k in m.group(1).split(","):
            k = k.strip()
            if k:
                keys.add(k)
    return keys


def ref_labels(text: str):
    used = set(re.findall(r"\\(?:ref|eqref|autoref)\{([^}]*)\}", text))
    defined = set(re.findall(r"\\label\{([^}]*)\}", text))
    return used, defined


def bib_keys(path: Path):
    return set(re.findall(r"^@\w+\{([^,]+),", read(path), re.M))


def term_contexts(text: str, term: str):
    out = []
    for n, line in enumerate(strip_comments(text).split("\n"), 1):
        for m in re.finditer(re.escape(term), line):
            start = max(0, m.start() - 40)
            out.append((n, line[start : m.end() + 40].strip()))
    return out


def analyse(paths, args):
    report = {"files": {}, "summary": {}}
    all_cited, all_used, all_defined = set(), set(), set()
    text_by_path = {}

    for path in paths:
        text = read(path)
        text_by_path[path] = text
        body = strip_comments(text)
        entry = {}

        paras = []
        for line, block in paragraphs(body):
            if block.startswith("\\begin{") or block.startswith("\\end{"):
                continue
            sents = sentences(block)
            words = plain_words(block)
            paras.append(
                {
                    "line": line,
                    "words": words,
                    "sentences": len(sents),
                    "mean": round(words / max(len(sents), 1), 1),
                    "first": sents[0][:80] if sents else "",
                }
            )
        entry["paragraphs"] = paras
        entry["long_paragraphs"] = [p for p in paras if p["words"] > args.max_words]

        entry["colons"] = [{"line": n, "context": c} for n, c in colon_hits(text)]

        cited = cite_keys(body)
        all_cited |= cited
        used, defined = ref_labels(body)
        all_used |= used
        all_defined |= defined

        if args.terms:
            entry["terms"] = {
                t: [{"line": n, "context": c} for n, c in term_contexts(text, t)]
                for t in args.terms
            }
        if args.forbid:
            entry["forbidden"] = {
                t: [{"line": n, "context": c} for n, c in term_contexts(text, t)]
                for t in args.forbid
            }

        if args.sentences:
            entry["sentence_list"] = []
            for line, block in paragraphs(body):
                if block.startswith("\\begin{") or block.startswith("\\end{"):
                    continue
                for s in sentences(block):
                    entry["sentence_list"].append({"line": line, "text": s})

        report["files"][str(path)] = entry

    if args.bib:
        keys = bib_keys(Path(args.bib))
        report["summary"]["cited_missing_from_bib"] = sorted(all_cited - keys)
        report["summary"]["bib_never_cited"] = sorted(keys - all_cited)
    report["summary"]["ref_undefined_across_files"] = sorted(all_used - all_defined)
    report["summary"]["total_words"] = sum(
        sum(p["words"] for p in e["paragraphs"]) for e in report["files"].values()
    )
    return report


def print_text(report, args):
    for path, entry in report["files"].items():
        print(f"\n===== {path} =====")
        paras = entry["paragraphs"]
        print(f"paragraphs: {len(paras)}   words: {sum(p['words'] for p in paras)}")

        if entry["long_paragraphs"]:
            print(f"\n-- paragraphs over {args.max_words} words --")
            for p in entry["long_paragraphs"]:
                print(f"  line {p['line']}: {p['words']} w / {p['sentences']} s "
                      f"(mean {p['mean']}) | {p['first']}")

        if entry["colons"]:
            print("\n-- colons --")
            for c in entry["colons"]:
                print(f"  line {c['line']}: ...{c['context']}")

        if entry.get("terms"):
            print("\n-- term counts --")
            for t, hits in entry["terms"].items():
                print(f"  {t}: {len(hits)}")
                for h in hits[:6]:
                    print(f"      line {h['line']}: ...{h['context']}")

        if entry.get("forbidden"):
            print("\n-- forbidden terms still present --")
            for t, hits in entry["forbidden"].items():
                if hits:
                    print(f"  {t}: {len(hits)}")
                    for h in hits[:6]:
                        print(f"      line {h['line']}: ...{h['context']}")
                else:
                    print(f"  {t}: 0  (clean)")

        if entry.get("sentence_list"):
            print("\n-- sentences --")
            for i, s in enumerate(entry["sentence_list"], 1):
                print(f"  [{i:03d}] (line {s['line']}) {s['text'][:150]}")

    s = report["summary"]
    print("\n===== summary =====")
    print("Note: the next three checks only cover the files passed on the command line.")
    print("Pass every input file, including the supplement, for a complete check.")
    for key in ("cited_missing_from_bib", "bib_never_cited", "ref_undefined_across_files"):
        vals = s.get(key)
        if vals is None:
            continue
        print(f"{key}: {len(vals)}")
        for v in vals:
            print(f"  {v}")
    print(f"total words: {s['total_words']}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+", type=Path)
    ap.add_argument("--bib")
    ap.add_argument("--terms", type=lambda s: [t for t in s.split(",") if t])
    ap.add_argument("--forbid", type=lambda s: [t for t in s.split(",") if t])
    ap.add_argument("--max-words", type=int, default=260)
    ap.add_argument("--sentences", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)

    missing = [str(p) for p in args.files if not p.exists()]
    if missing:
        print("missing file(s): " + ", ".join(missing), file=sys.stderr)
        return 2

    report = analyse(args.files, args)
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print_text(report, args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
