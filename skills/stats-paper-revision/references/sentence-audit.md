# Sentence-level audit

The method the author asked for: read every sentence, ask whether it earns its
place, and mark the ones that do not. A sentence is a problem when its meaning is
vague or when it does not connect to what surrounds it.

The criteria below judge the argument. When the `stat-writing` skill is installed,
its `references/35-prose.md` carries the prose mechanics underneath them: word
choice, topic and stress position, cohesion between sentences, and paragraph
structure.

## The four criteria

Apply all four to each sentence. A sentence that fails any one of them is a
finding.

| Criterion | Question |
|---|---|
| Connection | Does it follow from the sentence before it, and does the next sentence follow from it? |
| Clarity and rigour | Is the claim precise, correctly scoped, and true as stated? |
| Necessity | If the sentence were deleted, would the argument lose something? |
| Scope | Is it unambiguous which method, penalty or result the claim concerns? |

## R-AUDIT-01 Every sentence must earn its place

**Rule.** Treat every sentence as guilty until it shows a use. A sentence that
only restates the previous one, or that could be deleted without loss, is a
finding.

**Why.** Manuscripts accumulate sentences during drafting. An Introduction that
carries no idle sentence reads as though the author knows exactly what is being
claimed.

**Counter-example.** A sentence that converts the definition of a penalty into a cost calculation over a worked example. It adds nothing to the definition, and its `however` implies a defect where the paper claims none. The author deleted it.

**Origin.** Author instruction during a revision session (2026-12-18), translated: "it seems to be only a
difference in how the penalty is defined; there is no superiority or inferiority
in this respect."

## R-AUDIT-02 Report per sentence, not per paragraph

**Rule.** When the author asks for a sentence-level audit, number every sentence
and give a verdict for each: keep, minor, problem, or needs verification.

**Why.** A paragraph-level verdict hides which sentence carries the problem. The
numbering also lets the author approve or reject individual sentences.

**Example.** "Sentences 52 to 53: a sufficient condition is written as a necessary
one (`requires` should be `is guaranteed when`)."

**Origin.** Author instruction during a revision session (2026-12-18), translated: "analyse sentence by
sentence, and mark the parts that have problems."

## R-AUDIT-03 Cite a method at first mention

**Rule.** When a named penalty, estimator or algorithm first appears, attach a
citation to that sentence.

**Why.** A reader cannot check a claim about a method whose source is not given,
and reviewers treat an uncited named method as a red flag.

**Counter-example.** A named penalty is introduced together with its definition and
no citation. The fix added the two papers that the Methods section already used for
the same penalty.

**Origin.** Author instruction (2026-12-18), translated: "first, the method appears without a citation."

## R-AUDIT-04 Give a run of citations a framing sentence

**Rule.** When several results appear in consecutive sentences, precede them with a
sentence that says what they jointly establish.

**Why.** A list of facts about the same object reads as a literature dump. A
framing sentence tells the reader why those facts are grouped.

**Counter-example.** Four consecutive sentences each reporting one paper's result about the same estimator, with no sentence saying what the group adds up to. The fix added a framing sentence stating what the four results jointly establish.

**Origin.** Author instruction (2026-12-18), translated: "second, I cannot see any connection between the first reference and the others."

## R-AUDIT-05 Make a claim's scope unambiguous

**Rule.** When a claim could concern more than one method or penalty, name the one
it concerns.

**Why.** In a paper that compares two penalties, an unscoped claim makes the reader
guess, and a wrong guess changes the meaning of the paragraph.

**Counter-example.** A sentence reports that later work related estimation error to
a property of the signal, without saying which of the paper's two estimators it
concerns. Verification showed that both cited papers study the same estimator, so
the fix named the papers separately and scoped the claim.

**Origin.** Author instruction (2026-12-18), translated: "is this claim about the first method or the second one?"

## R-AUDIT-06 A reason sentence must be deep enough to help

**Rule.** When a sentence gives a reason, the reason must be the mechanism, not a
restatement of the conclusion.

**Why.** A shallow reason sentence occupies space without informing the reader, and
it wastes the one place where the author can show why the method works.

**Counter-example.** A sentence names the consequence of a structural property
without naming the property. The fix stated the mechanism first, in the form that
makes it usable, and then the consequence.

**Origin.** Author instruction (2026-12-18), translated: "the reason given in the last sentence is neither clear nor deep, and it does not help."

## R-AUDIT-07 A limitation sentence needs four elements

**Rule.** Write a limitation as phenomenon, technical reason, consequence, and how
this paper resolves it. A limitation without a technical reason is a complaint; a
limitation without a consequence is trivia.

**Why.** The limitation sentence is what justifies the paper. A reader who is told
only the phenomenon cannot tell whether the problem is hard or merely annoying.

**Counter-example.** A sentence states that an estimator fails in a particular regime and stops there. The fix added the technical reason (the condition that fails in that regime) and the consequence (the resulting bound on recovery).

**Origin.** Author instruction (2026-12-18), translated: "especially how to write the limitations of existing methods and highlight the contributions and novelty of this paper's method."

## R-AUDIT-08 Noun phrases must be self-contained

**Rule.** Every noun phrase must name its referent on first use. Avoid bare
quantifiers and demonstratives when the reader has to guess what is being counted.

**Why.** An underspecified noun phrase forces the reader to stop and reconstruct
the referent, and the reconstruction is sometimes wrong.

**Counter-example.** A sentence reports that a quantity is multiplied by ten, without saying what is being counted or what the factor multiplies. The rewrite named the objects and the unit.

**Origin.** Author instruction during a revision session (2026-12-18), translated: "this sentence is too
terse — one what, ten what?"

## R-AUDIT-09 A topic sentence must not rest on a metaphor

**Rule.** A topic sentence must state the paragraph's conclusion in literal terms.
A short metaphor does not say where the thing is trapped, or relative to what.

**Why.** A metaphor topic sentence gives the reader a feeling instead of a claim,
and the paragraph then has to do the work the topic sentence should have done.

**Counter-example.** A six-word topic sentence built on a metaphor, such as "the algorithm gets stuck". The rewrite stated the claim literally: the algorithm returns a fit that selects nothing, while the global optimum selects several components.

**Origin.** Author instruction (2026-12-21), translated: "what does this sentence
mean? Especially the first sentence."

## R-AUDIT-10 Do not restate a definition in other words

**Rule.** Do not illustrate a definition by converting it into arithmetic or into
another phrasing. Move on to what the definition implies.

**Why.** A restatement costs a sentence and teaches nothing, and it makes the
paragraph feel padded.

**Counter-example.** Converting a penalty's definition into a cost calculation over
a worked example. Deleted.

**Origin.** Author instruction during a revision session (2026-12-18), translated: "it seems to be only a
difference in how the penalty is defined."

## R-AUDIT-11 Do not manufacture tension

**Rule.** Do not raise a difficulty that the paper resolves immediately, and do not
describe a solved problem as an open one.

**Why.** A false difficulty makes the next paragraph look like a trick, and a
reader who notices it stops trusting the argument.

**Counter-example.** Inserting a sentence about a harder problem between two paragraphs that discuss an easier one, when the paper's own next section solves the harder problem by the same method. The author deleted it.

**Origin.** Author instruction during a revision session (2026-12-18), translated: "what does adding this
mean? It seems incompatible with the context and provides no new information."

## R-AUDIT-12 A sentence must belong to its paragraph

**Rule.** Do not place a sentence about a topic that the paragraph has not
introduced. Move it to the paragraph that owns the topic.

**Why.** A paragraph has one idea. A sentence that belongs to a later topic breaks
the paragraph's coherence and confuses the reader about what is being claimed.

**Counter-example.** Discussing the computation of method B inside a paragraph
about method A, before method B has been named.

**Origin.** Author instruction during a revision session (2026-12-18), translated: "it seems incompatible
with the context."

## R-AUDIT-13 Put the conclusion in the Introduction and the mechanism in the body

**Rule.** The Introduction carries the conclusion and its evidence; the mechanism
belongs in the body. Do not name the competing algorithm, the iteration, or the
implementation in the Introduction when the conclusion is what the reader needs.

**Why.** An Introduction that carries mechanism becomes a second Methods section,
and it loses the reader before the contribution is stated.

**Counter-example.** A four-sentence explanation of a competing algorithm's
iteration inside the Introduction. The author compressed it to one sentence stating
the conclusion and dropped the mechanism.

**Origin.** Author instruction (2026-12-21), translated: "just say briefly that a local solution is not merely suboptimal; it can be so poor that it selects nothing at all. No need to name the competing algorithm here, and no need for detail."

## R-AUDIT-14 Prefer a complete sentence to a colon

**Rule.** When a colon introduces an explanation, a list or a consequence, split
the sentence at the colon and write two complete sentences.

**Why.** A colon lets a writer skip the connective, and the reader then has to
infer the logical relation. Two sentences force the relation to be stated.

**Counter-example.** A sentence whose colon introduces the mechanism. The rewrite split it at the colon and wrote two complete sentences.

**Origin.** Author instruction (2026-12-21), translated: "avoid colons where you
can; it can always be rewritten as a complete sentence."
