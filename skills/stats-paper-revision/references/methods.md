# Methods and computation sections

Rules for a Methods, computation or algorithm section. Apply these after the
general sentence audit in `sentence-audit.md`.

## R-METH-01 Answer four questions

**Rule.** A reader who finishes the section must know what is being estimated,
under what assumptions, how it is estimated, and how uncertainty is quantified.

**Why.** These four questions are what a reviewer checks first, and a section that
answers three of them leaves the reviewer to guess the fourth.

**Example.** A section with no inference at all is acceptable in a theory paper
provided it says once, at the top, where the statistical guarantees are given.

**Origin.** Author instruction (2026-12-18): a strong Methods section lets a reader
understand what is being estimated, under what assumptions, how it is estimated, and
how uncertainty is quantified.

## R-METH-02 Give intuition before notation

**Rule.** Open with a plain-language account of what the method does and what
problem it solves, before introducing the notation.

**Why.** Notation without intuition makes the reader decode symbols while trying to
follow the argument. Intuition first lets the notation land as a formalization of
something already understood.

**Example.** "A transition costs only through the two values it connects, so it suffices to keep the best partial fit ending at each candidate value." The sentence needs no notation and states the whole idea of the recursion.

**Origin.** Author instruction (2026-12-18): intuition before notation; start with a
plain-language overview before introducing full notation.

## R-METH-03 Cover the six required elements

**Rule.** The section must contain, in some order: the problem setup and estimand
in words, the assumptions, the notation, the model and procedure, the inference or
uncertainty, and the tuning and implementation details needed to reproduce.

**Why.** A missing element becomes a reviewer question, and a reviewer question
costs a revision round.

**Example.** A section that states the model, the recursion and the timings but never names the estimand in words. The fix named the estimand and noted which reported quantity is derived from it.

**Origin.** Author instruction (2026-12-18): the minimum elements checklist.

## R-METH-04 Follow the six-paragraph outline

**Rule.** A well-formed Methods section runs: high-level method summary, notation
and data structure, model and estimand, estimation procedure, uncertainty and
inference, practical notes.

**Why.** The outline is the order in which a reader can absorb the material. A
section that opens with implementation details makes the reader wait for the
problem statement.

**Example.** A subsection that opens with timings, then the algorithm, then the model,
is reordered to model, algorithm, then timings.

**Origin.** Author instruction (2026-12-18): the suggested paragraph outline.

## R-METH-05 One idea per paragraph

**Rule.** When a paragraph carries two or three distinct ideas, split it, or give
the extra ideas a run-in heading.

**Why.** A paragraph that mixes topics cannot have a topic sentence, and the reader
cannot tell which claim the supporting detail supports.

**Counter-example.** A single paragraph covering a hardware comparison, a numerical-precision choice and a memory scheme. The fix moved the last two under a new run-in heading.

**Origin.** Author instruction (2026-12-18): keep each paragraph focused on one
idea.

## R-METH-06 Define new notation immediately

**Rule.** Define each new symbol in the sentence that introduces it, and do not
reuse a symbol that already means something else in the paper.

**Why.** A symbol defined two paragraphs later forces the reader to hold a
placeholder, and a collided symbol silently changes the meaning of a formula.

**Counter-example.** Introducing `k` as an index in a paragraph that already uses `k_0, ..., k_m` for a different sequence of endpoints. The fix renamed the endpoints.

**Origin.** Author instruction (2026-12-18): define new notation immediately.

## R-METH-07 State what differs when comparing to existing methods

**Rule.** When the section compares to an existing method, state explicitly what
differs, not only what is shared.

**Why.** "We use the same criterion" leaves the reader unsure whether the
contribution is the criterion or the optimization.

**Example.** "This is not the algorithm of the earlier authors, who use a different majorizer." The sentence says exactly what is different.

**Origin.** Author instruction (2026-12-18): when comparing to existing methods,
state explicitly what differs.

## R-METH-08 Write the section opening as a section abstract

**Rule.** Open the section with two or three sentences that say what the section
does, state its key properties, and give the reader a reason to care. Keep it
short.

**Why.** The opening is the reader's only map of the section. A generic roadmap
("we first describe, then show") wastes it.

**Counter-example.** "We estimate the target jointly. We allow the general case but restrict the parameter. … We first describe the criterion and derive an algorithm. We then show how to accelerate the computation." The author asked for a rewrite that names the algorithm, its exactness, its error bound and the two accelerations, in three sentences.

**Origin.** Author instruction (2026-12-21), translated: "the opening sentences
should work like an abstract of the section; state the core, then the properties,
and give the reader a reason to be interested. Do not make it long."

## R-METH-09 Name the insight when a subsection contains one

**Rule.** When a subsection rests on a key observation, state the observation in a
sentence of the form "Our insight is that …".

**Why.** An insight stated as a claim is memorable and citable. An insight buried
in a derivation is invisible.

**Example.** "Our insight is that a nonconvex penalty is no harder than a convex one once the parameter is discrete."

**Origin.** Author instruction (2026-12-21), translated: "can this be replaced with
a sentence like `Our insight is …`?"

## R-METH-10 Give a two-phase procedure an algorithm box

**Rule.** When a procedure has two distinct phases, add a short algorithm box that
labels each phase, and mark the phase in the prose as well.

**Why.** A reader who must hold a loop and a reverse pass in working memory loses
the structure. The box makes the phases visible, and the labels in the prose let
the reader locate the current step.

**Counter-example.** A paragraph that described the forward recursion and then the
backtracking without labelling either. The fix added an algorithm box with "Forward
pass" and "Backward pass" headings, and changed "after the last step" to "after the
last forward step".

**Origin.** Author instruction (2026-12-21), translated: "this paragraph does not
mark which part is forward and which is backtracking; add a simple algorithm to help
the reader."
