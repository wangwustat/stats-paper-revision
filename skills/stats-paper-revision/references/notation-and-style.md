# Notation, terminology and style

Rules for symbols, terms and sentence-level style. Several of these rules produce
global changes, so read R-NOTA-06 before applying any of them.

The rules here are self-contained. When the `stat-writing` skill is installed, its
`references/35-prose.md` carries the fuller treatment of word choice, sentence
shape, cohesion and paragraph structure, including the clutter and nominalization
lookup tables.

## R-NOTA-01 Do not use a bare letter as a named object

**Rule.** When a quantity is an object that the text refers to by name, introduce a
named function for it. Do not let a single letter range over the positive integers
and then use that letter as though it were the object.

**Why.** In statistics writing, a letter that ranges over an index is an index, not
a name. Using it as a name makes the reader track a value instead of a concept.

**Counter-example.** "For each candidate we record a minimizing index $c$, called its predecessor." The index $c$ ranges over the candidates, and later sentences use it as though it were the predecessor. The fix introduced a named function for the predecessor, indexed by both the step and the candidate, and gave the running index a different letter.

**Origin.** Author instruction (2026-12-21), translated: "the symbol $c$ is not good;
introduce a notation for the minimizer. Using $c$ to range over positive integers is
not standard practice in statistics journals."

## R-NOTA-02 An argmin depends on all its arguments

**Rule.** Write an argmin with every argument it depends on, and state the
tie-breaking rule when the minimum may not be unique.

**Why.** An argmin that omits an argument is ambiguous, and an argmin written with
an equals sign is wrong whenever the minimizer is not unique.

**Counter-example.** "$c(j) = \arg\min_k \{V_{i-1}(k) + p(|x_j - x_k|)\}$" omits the step on which the array depends. The fix wrote $c_i(j)$ and defined it as the smallest minimizing index, so that the equals sign is valid.

**Origin.** Author instruction (2026-12-21), translated: "this argmin should depend
on both $i$ and $j$."

## R-NOTA-03 Prefer a formula to prose for a definition

**Rule.** When a quantity is defined by an optimization or a recursion, display the
formula rather than describing it in words.

**Why.** A displayed formula is unambiguous and can be checked against the
algorithm. A prose description of the same definition is slower to read and easier
to misread.

**Counter-example.** Two sentences that describe in words an index defined by a minimization. The author replaced them with a displayed definition.

**Origin.** Author instruction (2026-12-21), translated: "it is better to express it
with a formula; that is the convention in statistics writing."

## R-NOTA-04 State the tie-breaking rule

**Rule.** Whenever an argmin, a maximum or a selection can be non-unique, state the
rule that selects one value.

**Why.** A tie-breaking rule changes the recovered fit, so it belongs to
reproducibility rather than to style.

**Counter-example.** "with a fixed rule for ties". The rule was nowhere in the
manuscript or the supplement; the author supplied it (the smallest minimizing index)
and it was written in.

**Origin.** Author instruction (2026-12-21), translated: "with a fixed rule for
ties: take the smallest argmin."

## R-NOTA-05 Use the field's standard term

**Rule.** Choose the term the field uses for the object. When the current term is
not standard for that kind of object, propose alternatives with their trade-offs and
let the author choose.

**Why.** A non-standard term makes the reader wonder whether a new concept has been
introduced, and it marks the paper as written from outside the field.

**Example.** One word was used for the estimated parameter, for a candidate value on a grid, and for a noise magnitude. Three alternatives were proposed with their trade-offs, and the author chose parameter, grid point and noise scale.

**Origin.** Author instruction (2026-12-21), translated: "the word used for the parameter is not the word statistics uses for it; is there a better one?"

## R-NOTA-06 A terminology change is a global operation

**Rule.** When a term or a symbol changes, apply the change across the main text,
the figures and their captions, the tables, the supplement and the algorithm boxes.
Then scan for zero remaining occurrences of the old term.

**Why.** A term that changes in the body and not in the supplement makes the
supplement unreadable, and a stale label in a figure contradicts the caption.

**Example.** An index changed letter in the main text while the supplement still used the old letter in four places, and one paragraph already used the new letter for a different sequence. The fix renamed the other sequence and updated the supplement.

**Origin.** Author instruction (2026-12-21), translated: "the supplement still uses
$c$ without the subscript: change it over."

## R-NOTA-07 A symbol must not collide with an existing meaning

**Rule.** Before introducing or renaming a symbol, check every file for an existing
use of that letter. Rename the less important of the two uses.

**Why.** A collision inside one paragraph makes the formulas ambiguous, and a
collision across the main text and the supplement is invisible until someone reads
both.

**Example.** A symbol introduced for one sequence turned out to be in use three
paragraphs later for a different sequence. The less important of the two was
renamed.

**Origin.** Observed during a revision session (2026-12-18).

## R-NOTA-08 Use connectives that match the logic

**Rule.** Choose the connective that names the actual relation: contrast
(however, nevertheless, instead, conversely), addition (moreover, furthermore,
additionally), cause and effect (therefore, consequently, hence, accordingly), or
sequence (meanwhile, subsequently, finally, next). Delete a connective whose
relation is already clear, and replace one whose logic does not match.

**Why.** A connective is a promise about the relation between two sentences. A
wrong one reverses the meaning, and a missing one leaves the reader to infer.

**Counter-example.** "The two methods therefore trade off against each other." The word `therefore` pointed back to a sentence about computation three sentences earlier. The fix wrote "The two methods differ in what they charge for."

**Origin.** Author instruction (2026-12-18): the list of conjunctions and
conjunctive adverbs.

## R-NOTA-09 Keep one term per concept

**Rule.** Use the same word for the same object everywhere. Do not substitute
synonyms to avoid repetition.

**Why.** Synonym variation makes a reader ask whether a new category has been
introduced, and in a methods section that question costs real time.

**Counter-example.** The same estimator was called five different names across the paper. The fix locked two terms, one for the criterion and one for the estimator.

**Origin.** Author instruction (2026-12-18): use terms consistently, and do not
change terms from place to place.

## R-NOTA-10 Prefer a complete sentence to a colon

**Rule.** When a colon introduces an explanation, a list or a consequence, split the
sentence and write two complete sentences. Keep colons in captions and in
mathematical displays, where they are conventional.

**Why.** A colon lets a writer skip the connective, and the reader then infers the
relation. Two sentences force the relation to be stated.

**Counter-example.** A sentence whose colon introduces the mechanism. The rewrite
split it at the colon and wrote two complete sentences.

**Origin.** Author instruction (2026-12-21), translated: "avoid colons where you
can; it can always be rewritten as a complete sentence."
