# stats-paper-revision

An agent skill for revising a statistics or biostatistics journal manuscript,
section by section, through a review-then-edit loop.

The skill encodes three things:

1. A **protocol** for the loop: assess, report, wait for the author's decision,
   apply only what was approved, verify, report.
2. A **sentence-level audit method**: four criteria per sentence, plus a catalogue
   of the patterns that make a sentence fail them.
3. An **accumulated rule set** of 60 writing rules, each carrying its own
   rationale, an example or counter-example, and the instruction that produced it.

The skill governs writing quality and argument structure. It does not perform
technical peer review, and it does not draft a manuscript from scratch.

## Repository structure

```
skills/
  stats-paper-revision/
    SKILL.md
    references/
      protocol.md                 8 rules
      sentence-audit.md          14 rules
      introduction.md            10 rules
      methods.md                 10 rules
      notation-and-style.md      10 rules
      literature-and-proofs.md    8 rules
      report-format.md           assessment report format
    scripts/
      check_manuscript.py        mechanical checks
    assets/
      report-template.md         report skeleton
install.sh
```

## Install

### Symlink install

```bash
./install.sh link
```

### Copy install

```bash
./install.sh copy
```

### Override destination

```bash
./install.sh link --dest ~/.codex/skills
```

The script installs every directory under `skills/` that contains a `SKILL.md`.
Restart the agent after installing so the skills are reloaded.

## Using the skill

Ask for a revision task in plain language, and point the agent at the section:

- "Review the Introduction of `main.tex` and tell me what is wrong with it."
- "Audit Section 2 sentence by sentence."
- "Unify the terminology across the manuscript."
- "Check whether these citations say what the text says they say."
- "Apply the findings I approved."

The skill defaults to assessment mode: it produces a report and modifies no file
until you have approved the findings.

## The mechanical checks

`scripts/check_manuscript.py` reports, and never edits. Run it before and after a
batch of edits.

```bash
python3 skills/stats-paper-revision/scripts/check_manuscript.py \
    main.tex sections/*.tex supplement.tex \
    --bib references.bib \
    --forbid "grid level,value function" \
    --terms "grid point,parameter" \
    --max-words 260
```

It reports sentence numbering that survives LaTeX markup, colons with context,
term counts with context, citation keys missing from the bibliography, reference
labels defined nowhere, paragraph length and mean sentence length, and
bibliography keys that no file cites.

## Extending the rule set

The rule set is meant to grow. When a revision session produces a new principle,
append a rule block to the reference file that owns it, using the next free
identifier in the `R-<THEME>-NN` sequence, and record four fields: **Rule**,
**Why**, **Example** or **Counter-example**, and **Origin**.

## Licence

No licence has been chosen yet. Until one is added, the default applies and all
rights are reserved.
