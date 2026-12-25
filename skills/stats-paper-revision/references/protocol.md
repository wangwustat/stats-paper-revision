# Revision protocol

Eight rules that hold in every mode. Each block records the rule, the reason it
exists, an example or counter-example, and where the rule came from.

## R-PROTO-01 Assess before editing

**Rule.** Produce the assessment report and stop. Modify no file until the author
has seen the findings and decided which ones to apply.

**Why.** The author owns the manuscript. An assessment that silently edits the
source removes the author's chance to reject a finding, and it hides the reasoning
behind the change.

**Counter-example.** Reading a section, deciding a sentence is wrong, and
rewriting it in place.

**Origin.** Author instruction during a revision session (2026-12-18), translated:
"analyse first, give me an improvement plan, and wait until I revise or confirm the
plan before making changes."

## R-PROTO-02 Classify every finding

**Rule.** Label each finding as must-fix, should-fix, or optional. Use must-fix
for errors of accuracy, missing definitions, or broken cross-references; use
should-fix for clarity, precision and flow; use optional for length and taste.

**Why.** The classification lets the author approve a whole batch in one line, and
it separates what would embarrass the paper from what would merely improve it.

**Example.** "Must-fix: a sufficient condition is written as a necessary one.
Should-fix: 'settled' overstates what the literature establishes. Optional: the
worked example repeats the argument of the previous paragraph."

**Origin.** Author instruction (2026-12-21): "change all the must-fix items, and
also the should-fix items."

## R-PROTO-03 Do not over-flag

**Rule.** Report only what a careful editor would mark. When a sentence is clear
and defensible, leave it alone even when a rule could be stretched to cover it.

**Why.** A report padded with defensible nitpicks buries the findings that mislead
readers, and it wastes the author's attention.

**Counter-example.** Flagging a limitation sentence about a method family as
inaccurate, on the grounds that some members of the family were designed to answer
exactly that objection. The sentence describes the family's starting point, not its
current state. The author rejected the flag.

**Origin.** Author instruction (2026-12-18), translated: "do not be overly
conservative; this sentence has no real problem."

## R-PROTO-04 Do not alter a settled position

**Rule.** Leave alone every position the author has decided. Do not weaken or
strengthen a claim, do not add a contribution the author excluded, and do not
import content from a parallel draft unless asked.

**Why.** Claim strength is a scientific decision, not a wording decision. Changing
it silently is worse than leaving the sentence clumsy.

**Example.** The author declined three separate proposals: weakening a claim about
a convergence rate, adding a software package as a contribution after the journal
had rejected the paper, and borrowing a motivating opening from a parallel draft.
All three proposals were dropped without further argument.

**Origin.** Author instruction (2026-12-18), translated: "do not weaken it", "do
not write it", "do not borrow it".

## R-PROTO-05 Do not invent

**Rule.** Never fabricate a citation, a result, a numerical value, a
tie-breaking rule, or the content of a paper. When a fact cannot be verified, say
so and ask the author for the source.

**Why.** A fabricated detail in a statistics paper survives into print and is
expensive to retract. An unanswered question costs one round trip.

**Example.** The manuscript said "with a fixed rule for ties". The rule was
nowhere in the article or the supplement, so the revision could not supply it. The
author supplied the rule and it was written in.

**Origin.** Author instruction (2026-12-18), translated: "if you need a paper you
cannot find, tell me and I will get it for you."

## R-PROTO-06 Do not overwrite parallel edits

**Rule.** Re-read a file immediately before editing it. When the author has edited
it since the last read, preserve those edits and report what moved.

**Why.** The author often edits between rounds. A blind replacement can destroy
work the author has just done.

**Example.** A batch replacement matched inside a line the author had commented
out. The line was reported and brought into line with the new notation rather than
restored.

**Origin.** Observed during a revision session (2026-12-18).

## R-PROTO-07 Back up before editing

**Rule.** Copy each file to a backup location before the first edit of a batch, and
name the backup in the report.

**Why.** A batch replacement can match the wrong occurrence. A backup turns a lost
hour into a one-line restore.

**Example.** A batch script wrote a doubled backslash into a displayed equation and
broke the build. The backup restored the file in one step.

**Origin.** Observed during a revision session (2026-12-18).

## R-PROTO-08 Compile after every batch

**Rule.** Compile the manuscript after each batch of edits and report any error
introduced. A revision that leaves the document unbuildable is not finished.

**Why.** A wording change can break a cross-reference, orphan a label, or put a
stray token into a formula. Only a build reveals it.

**Example.** Deleting a phrase from a theorem statement left "the same restriction"
without an antecedent two lines later. The build was clean, so the dangling
reference was found by reading, not by compiling — which is why the rule also
requires reading the edited region.

**Origin.** Observed during a revision session (2026-12-18).
