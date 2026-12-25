# Introduction

Rules for the Introduction of a statistics journal manuscript. Apply these after
the general sentence audit in `sentence-audit.md`.

## R-INTRO-01 Build the funnel in six movements

**Rule.** Structure the Introduction as six movements: context and importance
(broad to narrow), the problem statement, related work grouped by theme, the gap,
the contributions, and the roadmap. Six to nine paragraphs is the working range.

**Why.** The Introduction answers three questions in order — why does this matter,
what has already been done, what is new here — and then tells the reader where to
go. A different order forces the reader to hold the argument together alone.

**Example.** Context and importance, then the existing methods grouped by theme, then the line of work the paper belongs to, then the limitations that motivate it, then the method, then the results, then the contributions, then the roadmap.

**Origin.** Author instruction (2026-12-18): the recommended structure of five to
eight paragraphs.

## R-INTRO-02 State the gap declaratively

**Rule.** State the gap as a declarative sentence. Do not end the paragraph with a
rhetorical question.

**Why.** A rhetorical question asks the reader to supply the claim, and a reader
who supplies a different claim has misread the paper. A declarative sentence also
makes the gap checkable against the contributions.

**Counter-example.** "How, then, can this criterion be minimized globally, and what can be recovered?" The rewrite states the gap instead of asking for it: "No existing method computes the global minimizer of this criterion at the scale of a long sequence, and no theory describes what that minimizer recovers."

**Origin.** Author instruction during a revision session (2026-12-18), translated: "the gap should be a
statement, not a rhetorical question."

## R-INTRO-03 Group related work by theme and give each group a limitation

**Rule.** Group prior work by approach, assumption or application. Give every group
at least one limitation sentence, written with the four elements of R-AUDIT-07.

**Why.** A grouped review with limitations builds the argument; an ungrouped list
of papers only shows that the author read them.

**Counter-example.** Eleven sentences describing three families of methods, none of which says what the family cannot do. The fix added one limitation sentence per family and a closing sentence explaining why the paper's setting follows.

**Origin.** Author instruction (2026-12-18): group prior work by approach or
assumptions or application, and explain relationships in the form "X handles … but
assumes …; Y relaxes … but …".

## R-INTRO-04 Name the limitation of the closest prior work

**Rule.** The closest prior work gets an explicit limitation sentence, including the
technical reason and the consequence.

**Why.** The closest prior work is what a reviewer will compare against. If its
limitation is left implicit, the paper looks incremental.

**Counter-example.** A sentence that reports the closest prior work's achievements and no limitation. The fix added what its algorithm returns and what its conditions require.

**Origin.** Author instruction during a revision session (2026-12-18), translated: "the current text does not
write any limitation for the closest prior work."

## R-INTRO-05 Write contributions as an embedded paragraph

**Rule.** Write three to six contributions as an embedded paragraph, each sentence
starting with a verb such as "We propose", "We establish", "We prove", "We derive"
or "We show". Do not use an itemized list.

**Why.** Statistics journals do not use bulleted contributions in the
Introduction. A paragraph keeps the prose continuous and forces the contributions to
be written as claims rather than as headings.

**Counter-example.** A five-item itemized list of contributions. The author
converted it into a paragraph beginning "The paper makes five contributions."

**Origin.** Author instruction during a revision session (2026-12-18), translated: "an embedded paragraph;
statistics journals generally do not use itemize."

## R-INTRO-06 Put the thesis in the Introduction

**Rule.** State the paper's thesis in the Introduction, not only in the Discussion.

**Why.** A thesis that appears only in the Discussion leaves the reader without a
frame for the whole paper, and a surprising result reads as a negative one.

**Counter-example.** The Discussion stated the thesis, that a global fit lets differences between methods be attributed correctly. The Introduction never said it, so a surprising result read as a disappointing one. The fix moved an explanatory sentence into the Introduction.

**Origin.** Author instruction during a revision session (2026-12-18), translated: "highlight the
contributions and novelty of this paper's method."

## R-INTRO-07 State the difficulty before the solution

**Rule.** Before presenting the method, state what makes the problem hard. Then
present the idea that removes the difficulty.

**Why.** A solution that arrives before its difficulty reads as a trick, and the
reader has no way to judge whether the solution is the right one.

**Counter-example.** The method paragraph opened with the device and its properties. The author asked for a sentence on the difficulty first, naming the source of the difficulty and the existing alternative that is too expensive at scale.

**Origin.** Author instruction (2026-12-21), translated: "near the passage you
quoted, the difficulty of nonconvex optimization must also be mentioned first, and
only then the restriction to the grid."

## R-INTRO-08 Promote a section-level insight into the Introduction

**Rule.** When writing a section reveals a key insight, add a compressed version of
it to the Introduction. Vary the wording so that the second reading deepens the
first rather than repeating it.

**Why.** The Introduction is where the reader decides whether to care. An insight
that appears only in the Methods section reaches the reader too late.

**Example.** A Methods subsection acquired the sentence "Our insight is that the difficulty disappears once the parameter is discretized." The Introduction received a compressed version naming the device and the price it costs.

**Origin.** Author instruction (2026-12-21), translated: "this passage is important
and should appear at the corresponding place in the Introduction; it will greatly
strengthen the reader's impression of the method."

## R-INTRO-09 The first sentence of a paragraph carries its conclusion

**Rule.** Write the first sentence of each paragraph as the paragraph's
conclusion, not as its topic.

**Why.** A topic sentence tells the reader what the paragraph is about; a conclusion
sentence tells the reader what the paragraph establishes. Only the second one lets
the reader skim the Introduction and still follow the argument.

**Counter-example.** "Several lines of research address this problem." The rewrite states the conclusion: "Existing methods fall into three groups."

**Origin.** Author instruction (2026-12-18): always add a topic sentence for a
paragraph, so that readers know what the paragraph will do.

## R-INTRO-10 The roadmap states what each section establishes

**Rule.** Write the roadmap with one sentence per section, and make each sentence
say what that section establishes rather than what it contains.

**Why.** "Section 3 studies continuous optimization" tells the reader nothing about
what to look for. "Section 3 shows when the continuous problem is solved exactly by
optimal partitioning" tells the reader what the section will settle.

**Counter-example.** "Section 2 introduces the criterion and the algorithms. Section 3 studies the continuous problem." The rewrite named the result that each section establishes.

**Origin.** Author instruction during a revision session (2026-12-18), translated: "the roadmap verbs are
vague and do not say what each section establishes."
