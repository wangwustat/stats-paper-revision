---
name: stats-paper-revision
description: This skill should be used when revising a statistics or biostatistics journal manuscript — assessing an Introduction or Methods section, auditing a section sentence by sentence, unifying terminology and notation, verifying literature attributions, or applying author-approved edits. It encodes a review-then-edit protocol, a sentence-level audit method, and an accumulated rule set for statistics writing.
agent_created: true
---

# Revising a Statistics Journal Manuscript

## Purpose

Revise one section of a statistics or biostatistics journal manuscript through a
review-then-edit loop: assess, report, wait for the author's decision, apply only
what was approved, verify, and report. The skill exists to make that loop
repeatable across papers and to carry forward the writing principles the author
states during revision.

The skill governs writing quality and argument structure. It does not perform
technical peer review, and it does not draft a manuscript from scratch.

## When to use

Load this skill when the request is to assess, audit, tighten, unify or revise a
section of a statistics manuscript, including requests such as "review my
Introduction", "is this paragraph clear", "check the notation", "unify the
terminology", "verify these citations", or "apply the changes I approved".

## Workflow

1. Read the target section together with its neighbouring sections and the
   manuscript's notation table. A section cannot be judged in isolation.
2. Build a reverse outline: write down the thesis of the section, the topic
   sentence of each paragraph, and the supporting points under each. A paragraph
   that cannot be mapped to the thesis needs revision or removal.
3. Audit the section sentence by sentence, applying
   `references/sentence-audit.md`.
4. Verify every literature attribution that carries a specific claim, applying
   `references/literature-and-proofs.md`.
5. Classify each finding as must-fix, should-fix, or optional.
6. Produce an assessment report in the format of `references/report-format.md`.
   Do not modify any file at this stage.
7. Wait for the author's decision. The author may approve, amend or reject each
   finding, and may also state new principles.
8. Apply only the approved edits. Record each applied edit against the finding
   it resolves.
9. Run `scripts/check_manuscript.py` on the edited files and compile the
   manuscript. Report any error introduced.
10. Report what changed, what was left unchanged and why, and what the author
    must supply.

## Modes

| Mode | Trigger | Action |
|---|---|---|
| assess | "review this section", "what is wrong with this" | Steps 1 to 6 only. Produce the report, touch no file. |
| apply | "apply", "go ahead", a list of approved findings | Steps 8 to 10 only, restricted to the approved items. |
| sentence-audit | "go sentence by sentence" | Step 3 on its own, reporting per sentence. |
| term-sweep | "unify the terminology", "scan for X" | Step 9's mechanical checks plus a global replacement plan. |
| verify | "check the citations", "is this attribution right" | Step 4 on its own. |

Default to `assess` when the request is ambiguous.

## Non-negotiables

These eight rules hold in every mode. Read `references/protocol.md` for the
rationale, the counter-examples and the provenance of each.

1. Assess before editing. Never modify a file before the author has seen the
   findings.
2. Classify every finding as must-fix, should-fix or optional, so that the
   author can approve in one line.
3. Do not over-flag. Report only what a careful editor would mark. A defensible
   sentence stays untouched.
4. Do not alter a position the author has settled. Do not weaken or strengthen a
   claim, do not add a contribution the author excluded, and do not import
   content from a parallel draft.
5. Do not invent. Never fabricate a citation, a result, a numerical value, a
   tie-breaking rule or the content of a paper. When a fact cannot be verified,
   say so and ask for the source.
6. Do not overwrite the author's parallel edits. When a file changes between
   reads, re-read it and report what moved.
7. Back up each file before editing it.
8. Compile after every batch of edits and report any error introduced.

## Reference index

| File | Load when |
|---|---|
| `references/protocol.md` | Starting any revision. Holds the eight protocol rules. |
| `references/sentence-audit.md` | Auditing a section sentence by sentence. |
| `references/introduction.md` | The target section is an Introduction. |
| `references/methods.md` | The target section is a Methods or computation section. |
| `references/notation-and-style.md` | Notation, terminology, connectives, or a global replacement. |
| `references/literature-and-proofs.md` | Verifying attributions, or stating a result that needs a proof. |
| `references/report-format.md` | Writing the assessment report. |
| `assets/report-template.md` | Copying a report skeleton for the author to annotate. |
| `scripts/check_manuscript.py` | Running the mechanical checks before and after edits. |

## Archiving new principles

The author states principles during revision, and those principles are the reason
this skill exists. When the author states one, archive it at the end of the
session:

1. Decide which reference file owns it.
2. Append a new rule block in that file, using the next free identifier in the
   `R-<THEME>-NN` sequence.
3. Write the block with four fields: **Rule**, **Why**, **Example** or
   **Counter-example**, and **Source**. The source records the date and the
   author's words, translated into English when the original was not.
4. Tell the author which identifier the new principle received.

Never silently drop a principle the author stated. If a new principle conflicts
with an existing one, flag the conflict and ask which takes precedence.
