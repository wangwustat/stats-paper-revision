# Literature verification and results that need proofs

## R-LIT-01 Verify an attribution against the source

**Rule.** Before attributing a specific claim to a paper, read that paper's abstract
or the relevant theorem. Do not attribute from memory, and do not infer the content
from the title.

**Why.** Titles and abstracts are compressed, and a paper whose title sounds like a
method often studies a neighbouring problem. A wrong attribution is a factual error
in the manuscript.

**Counter-example.** The manuscript cited a paper as establishing a rate for one estimator. Its abstract showed that the paper studies a different estimator. The attribution was corrected, and the correction strengthened the sentence.

**Origin.** Author instruction during a revision session (2026-12-18), translated: "the premise of the
analysis is that you know what the literature does."

## R-LIT-02 Report what could not be verified and ask for the source

**Rule.** When a paper cannot be located or a claim cannot be confirmed, list it,
state exactly what needs confirming, and ask the author for the PDF or the relevant
passage. Do not guess, and do not leave the sentence unchanged without saying so.

**Why.** The author can usually obtain a paper in seconds. An unverified
attribution left in the manuscript is a latent error.

**Example.** A report listed eight papers with the specific question for each. The author supplied all eight PDFs and every attribution was settled.

**Origin.** Author instruction during a revision session (2026-12-18), translated: "if you need a paper you
cannot find, tell me and I will get it for you."

## R-LIT-03 Report verification in three tiers

**Rule.** Classify each verified attribution as fully supported, wording not the
source's but defensible, or needs correction. Recommend an action only for the
third tier, and let the author decide the second.

**Why.** The author's own paraphrase of a result is legitimate, and replacing it
with the source's terminology can lose the connection to the paper's argument.

**Example.** A manuscript used a term for a paper's result that appears nowhere in that paper. The report flagged it as the second tier, offered the source's own term, and left the choice to the author, who kept the paraphrase.

**Origin.** Author instruction during a revision session (2026-12-18), translated: "apply the changes
according to what you verified" — with one item left for the author to decide.

## R-LIT-04 Search for applications before deleting a feature

**Rule.** When a manuscript carries a feature it does not use, search the
literature for an application before recommending deletion. If applications exist,
recommend keeping the feature as a one-sentence remark with a citation.

**Why.** A feature with published applications shows that the method generalizes,
even when the paper does not exercise it. Deleting it removes a selling point at no
cost to the argument.

**Example.** A constraint on the fitted sequence was unused in the manuscript. A search found constrained dynamic programming used in two applied fields, where the fitted value can move in only one direction. The feature was kept as a two-sentence remark with two citations.

**Origin.** Author instruction (2026-12-21), translated: "the paper does not use it;
what I mean is whether the literature has a related application. If so, the
constraint is still useful."

## R-LIT-05 Move a claim that needs a proof into a numbered proposition

**Rule.** When a claim in the body needs a proof, state it as a numbered proposition
in the supplement with a proof, and in the body cite the proposition and say how to
use it.

**Why.** A proof in the body interrupts the exposition. A claim in the body that
asserts something without proof invites a reviewer question.

**Example.** A claim about how to choose the endpoints of a grid became a numbered proposition in the supplement, and the body now states the choice and cites the proposition.

**Origin.** Author instruction (2026-12-21), translated: "prove a proposition and put it in the appendix; in the body, just cite the proposition and say how to choose the endpoints."

## R-LIT-06 Check for orphaned references after deleting a hypothesis

**Rule.** After deleting a hypothesis, a condition or a defined term, search the
whole manuscript for phrases that referred to it.

**Why.** A dangling "the same restriction" is not caught by a compiler. It is caught
only by reading, and it is embarrassing in print.

**Counter-example.** Deleting a phrase from a theorem statement left "where the continuous minimum uses the same restriction" without an antecedent two lines later, and left two such references in the supplement's proof.

**Origin.** Observed during a revision session (2026-12-21).

## R-LIT-07 Hard-code references to the supplement

**Rule.** When the article is compiled before the supplement, write supplement
references as literal text ("Proposition S1.1 of the supplement", "Supplement,
Table S2") rather than as cross-references.

**Why.** The article cannot resolve a label defined in a later document, so a
cross-reference renders as an undefined reference.

**Example.** Write "Proposition S1.1 of the supplement" and "Supplement, Table S2" as
literal text, not as `\ref` and `\ref`.

**Origin.** Observed during a revision session (2026-12-21).

## R-LIT-08 Separate content notes from writing findings

**Rule.** Put questions about substance in a separate "content notes" section,
never in the severity scale. Keep the severity scale for writing findings only.

**Why.** A claim-strength question is the author's decision, not a writing defect,
and mixing the two makes the report harder to act on.

**Example.** "The Introduction says the rate matches the lower bound, while the body says the comparisons justify the orders" belongs under content notes. "A sufficient condition is written as a necessary one" belongs under must-fix.

**Origin.** Adapted from the sciwrite reporting convention and confirmed by the
author (2026-12-18).
