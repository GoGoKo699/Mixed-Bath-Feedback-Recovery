# Learning route

A quantum system can exchange its state with a bath. Measuring the bath may reveal a useful correction, but the physical bath is not necessarily the complete environment of its reduced channel. In this project the bath starts maximally mixed. Access to its purifier, and to entangled measurements of bath and purifier, changes the achievable recovery fidelity.

Start with the [30 milestones](MILESTONES.md). Use the [physical-bath proof](../research/physical-bath.md) for the conditional mixed branches, the [detector-frontier proof](../research/detector-frontier.md) for the purified measurement problem, and the [resource consequences](../research/consequences.md) for comparisons, limits and interpretation.

## Anchor map

John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018 ([author's chapter downloads](https://jhwatrous.github.io/books-and-courses.html#the-theory-of-quantum-information), [publisher's contents](https://assets.cambridge.org/97811071/80567/toc/9781107180567_toc.pdf)). This is the single educational anchor. The author provides a personal-use manuscript version; this repository does not redistribute it.

| Book sections | Role in this project |
|---|---|
| 2.1–2.3 | Registers, purification, Kraus and Choi descriptions of channels, and measurement effects. |
| 3.2–3.3 | Fidelity as a similarity measure; distinguishing this project's normalized Choi overlap from diamond distance. |
| 4.1–4.2 | Mixed-unitary and depolarizing maps; recognizing that a reduced channel description alone does not specify experimental access to a dilation. |
| 6.1–6.3 | Schmidt decompositions and separability; local versus joint detector operations and the Bell reference. |
| 7.1–7.2 | Symmetric averages and unitarily invariant measures; why conjugating one branch can make a complete operator frame. |

The book supplies the conceptual and mathematical foundations. The mixed physical-bath converse, the exact change of feedback type, and the detector Schmidt-number optimization are derived in this repository. The single-Kraus polar-feedback lemma comes from the primary feedback literature; see [related work](../references/RELATED_WORK.md).

## Translating the notation

- System S is the unknown d-level payload. A reference R remains untouched. The normalized maximally entangled state of R and S is used to test recovery.
- E is the d-level bath which collides with S. P purifies E initially and does not collide. P is available only in named detector-access models.
- The exchange acts as a partial SWAP: $`U=cI-is\mathrm{SWAP}`$ with $`s=\sqrt{1-c^2}`$ and $`0\le c\le1`$. Small c means most of the payload has moved out of S.
- A detector outcome labels a trace-nonincreasing completely positive map. The sum of the branch maps is a channel. The receiver applies a trace-preserving channel on S chosen from the outcome. There is no quantum transfer from E or P to the receiver.
- F denotes normalized Choi overlap with the ideal identity channel, **not** its square root. It counts the probability-weighted contributions of all outcomes.
- In the two-register detector calculation an effect vector is represented by a matrix X of Frobenius norm one. Its matrix rank is the vector's Schmidt rank. A general positive effect may be a mixture of such vectors; the admitted Schmidt number is a bound on the ranks in such a decomposition, not on the positive effect's ordinary rank.

## Worked example: one qubit at c = 1/3

Let the bath be maximally mixed and use the partial SWAP once. Ignore the detector and the fidelity is 1/3. Measuring the physical bath and limiting the receiver to unitary feedback raises the fidelity to 4/9. Allowing a deterministic nonunitary conditional channel raises it to 32/63, strictly above the qubit entanglement-breaking fidelity bound of 1/2.

That last step requires no discarded outcomes. At the optimal feedback parameter, the receiver has a coherent attenuation Kraus branch and a second Kraus branch that transfers population toward the measured bath direction. Together these branches form a trace-preserving operation; the second is not a postselected failure.

If both bath and purifier are independently measured in conjugately unbiased bases and the receiving system gets the outcome pair, the optimum becomes 2/3. Entangled Bell measurement then yields fidelity one. In the qubit example these are exactly the detector Schmidt-number-one and Schmidt-number-two endpoints.

The fixed reduction of the payload channel does not change across the cases, but the allowed measurement and feedback change. The order of these values comes from exact theorems rather than numerical fitting. See the [proofs](../research/physical-bath.md) and [detector comparison](../research/detector-frontier.md).

## Noisy-report worked example

At residual amplitude one half, the clean-optimal local Z/X measurement no longer reaches the qubit witness under a four-symbol hidden-replacement channel. The [new separable-feedback theorem](../research/noisy-separable-feedback.md) constructs a complete cyclically covariant four-effect POVM, checks the positive partial transpose in two-qubit blocks, and incorporates the hidden replacement in an effective effect before computing the normalized all-trial overlap. It proves a strict threshold witness rather than the exact separable optimum. Watrous §§ 2.2–2.3, 3.2, 6.1, 6.2.3 and 7.2 supply the same anchor for channels, measurement, fidelity, PPT/separability and averaging.

## Following the map

Milestones M01–M13 assemble the single-collision operational model and mathematical tools. M14–M30 connect the mixed-branch converse and attaining receiver to the exact purified detector-resource frontier, ending with one integrated reading of the contribution and its noisy-report boundary. This is a project understanding map, not a complete textbook course.
