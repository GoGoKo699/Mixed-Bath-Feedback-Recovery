# Thirty milestones

This map follows the single-collision problem from local definitions to the complete operational comparison. Milestones M01–M13 establish the shared background; M14–M30 develop and synthesize the access-dependent fidelity hierarchy. Every milestone states a question, its understanding target, dependencies and connection to the scientific result.

The sole educational anchor is Watrous, *The Theory of Quantum Information* (2018), as identified in the [learning bridge](README.md#anchor-map). Section numbers below refer to that book.


## Phase I — Background and preliminaries

### M01
**Quantum payload and reference.**

- **Question:** Why retain a reference that never participates in the collision?
- **Understanding target:** Recognize that recovery must preserve arbitrary unknown quantum coherence and entanglement, not only a known input.
- **Dependencies:** None.
- **Connection:** The reference defines the test of the identity channel.
- **Sources:** [Watrous, § 2.1](README.md#anchor-map); [Physical-bath proof](../research/physical-bath.md).

### M02
**Mixed bath and purification.**

- **Question:** How can a bath be maximally mixed while its purification is pure?
- **Understanding target:** Explain the relation between the physical bath E, its inaccessible or supplied purifier P, and the reduced state I/d.
- **Dependencies:** [M01](#m01).
- **Connection:** Access to P distinguishes physically identical reduced preparations.
- **Sources:** [Watrous, § 2.1](README.md#anchor-map); [Physical-bath proof](../research/physical-bath.md).

### M03
**Exchange interaction.**

- **Question:** What does a partial SWAP actually do?
- **Understanding target:** Relate c and s to the unitary interpolation from identity to full exchange; identify the register into which the original payload moves.
- **Dependencies:** [M01](#m01), [M02](#m02).
- **Connection:** This is the one calibrated interaction used throughout.
- **Sources:** [Watrous, § 2.2](README.md#anchor-map); [Physical-bath proof](../research/physical-bath.md).

### M04
**The reduced depolarizing channel.**

- **Question:** What happens when environmental outcomes are ignored?
- **Understanding target:** Derive the convex combination of the identity and completely depolarizing maps from the exchange with I/d.
- **Dependencies:** [M02](#m02), [M03](#m03).
- **Connection:** Reduced noise alone cannot specify what a detector observes.
- **Sources:** [Watrous, § 2.2,4.1](README.md#anchor-map); [Physical-bath proof](../research/physical-bath.md).

### M05
**Channel representations.**

- **Question:** What does a Kraus representation describe?
- **Understanding target:** Distinguish an unconditioned channel, a conditional CP map and a trace-preserving correction; understand the role of multiple Kraus operators.
- **Dependencies:** [M01](#m01), [M04](#m04).
- **Connection:** These representations express hidden bath degrees of freedom.
- **Sources:** [Watrous, § 2.2](README.md#anchor-map); [Physical-bath proof](../research/physical-bath.md).

### M06
**Measurements and instruments.**

- **Question:** What information does a POVM outcome supply?
- **Understanding target:** Explain effects, outcome probabilities, fine-graining and the absence of access to a discarded microscopic label.
- **Dependencies:** [M02](#m02), [M05](#m05).
- **Connection:** Refinement allows converse arguments without assuming projective measurements.
- **Sources:** [Watrous, § 2.3](README.md#anchor-map); [Physical-bath proof](../research/physical-bath.md).

### M07
**Feedback under a classical message.**

- **Question:** How does a classical measurement result become a correcting operation?
- **Understanding target:** Compose the conditional map with a chosen CPTP receiver and sum over outcomes without postselecting.
- **Dependencies:** [M05](#m05), [M06](#m06).
- **Connection:** The available message specifies a quantum instrument but is not a quantum link.
- **Sources:** [Watrous, § 2.2–2.3](README.md#anchor-map); [Physical-bath proof](../research/physical-bath.md).

### M08
**Normalized Choi overlap.**

- **Question:** Why does the fidelity include every conditional branch?
- **Understanding target:** Connect maximally entangled input, Choi state and probability-weighted squared Kraus traces; recognize the normalization.
- **Dependencies:** [M01](#m01), [M05](#m05), [M07](#m07).
- **Connection:** This is the common score used for every access class.
- **Sources:** [Watrous, § 2.2,3.2](README.md#anchor-map); [Physical-bath proof](../research/physical-bath.md).

### M09
**Classical fidelity witness.**

- **Question:** What can exceeding entanglement fidelity 1/d certify?
- **Understanding target:** Distinguish an entanglement-breaking overlap bound from a necessity test for separability and from a capacity result.
- **Dependencies:** [M01](#m01), [M08](#m08).
- **Connection:** The benchmark makes partial recovery operationally meaningful.
- **Sources:** [Watrous, § 3.2,6.1](README.md#anchor-map); [Resource consequences](../research/consequences.md).

### M10
**Singular values and polar correction.**

- **Question:** When can one unitary optimize recovery of a known Kraus branch?
- **Understanding target:** Connect singular values, trace norm and the polar correction for a single completely observed Kraus operator.
- **Dependencies:** [M05](#m05), [M08](#m08).
- **Connection:** This known feedback lemma becomes useful only when the detector exposes a pure branch.
- **Sources:** [Watrous, § 2.2,3.2](README.md#anchor-map); [Detector-frontier proof](../research/detector-frontier.md).

### M11
**Bipartite vectors as matrices.**

- **Question:** How does a two-register detector vector become a matrix?
- **Understanding target:** Identify vector normalization with Frobenius norm and its Schmidt rank with matrix rank.
- **Dependencies:** [M02](#m02), [M10](#m10).
- **Connection:** This converts the detector into an operator-frame optimization.
- **Sources:** [Watrous, § 2.1,6.1](README.md#anchor-map); [Detector-frontier proof](../research/detector-frontier.md).

### M12
**Separable and entangled detector effects.**

- **Question:** What does restricting POVM effect Schmidt number mean?
- **Understanding target:** Distinguish rank-one effects, rank of their associated matrices, separable decompositions and unrestricted measurements.
- **Dependencies:** [M06](#m06), [M11](#m11).
- **Connection:** These are physical-access restrictions, not cost in elementary gates. For two qubits, PPT becomes an exact separability test for each normalized effect.
- **Sources:** [Watrous, § 2.3,6.1–6.2](README.md#anchor-map); [Detector-frontier proof](../research/detector-frontier.md).

### M13
**Covariance and complete frames.**

- **Question:** How can a representative measurement branch generate all required outcomes?
- **Understanding target:** Understand covariance under simultaneous basis rotation and why frame completeness constrains the average squared trace.
- **Dependencies:** [M03](#m03), [M06](#m06), [M11](#m11), [M12](#m12).
- **Connection:** This assembles the prerequisites for the exact optimization.
- **Sources:** [Watrous, § 7.1–7.2](README.md#anchor-map); [Detector-frontier proof](../research/detector-frontier.md).

## Phase II — Narrative and innovation

### M14
**An unobserved channel versus a measured bath.**

- **Question:** Why isn't a random-unitary representation automatically a bath measurement?
- **Understanding target:** Explain why identifying a reduced depolarizing channel differs from accessing its physical purification.
- **Dependencies:** [M04](#m04), [M06](#m06), [M08](#m08), [M13](#m13).
- **Connection:** The physical E-only and full E:P models now diverge.
- **Sources:** [Watrous, § 2.2,4.1](README.md#anchor-map); [Physical-bath proof](../research/physical-bath.md).

### M15
**Fine physical-bath branches.**

- **Question:** What Kraus operators remain after a rank-one measurement of E?
- **Understanding target:** Construct the diagonal branch and hidden transfer terms; see why the mixed bath leaves more than one Kraus operator.
- **Dependencies:** [M05](#m05), [M06](#m06), [M14](#m14).
- **Connection:** These operators are the starting point of the CPTP converse.
- **Sources:** [Watrous, § 2.2–2.3](README.md#anchor-map); [Physical-bath proof](../research/physical-bath.md).

### M16
**Trace-preserving receiver constraints.**

- **Question:** What tradeoff does trace preservation impose on the matrix elements of a correcting channel?
- **Understanding target:** Use the bound on simultaneous diagonal amplitude preservation and transfer into the measured direction.
- **Dependencies:** [M07](#m07), [M08](#m08), [M15](#m15).
- **Connection:** The constraint reduces the arbitrary receiver to tractable variables.
- **Sources:** [Watrous, § 2.2](README.md#anchor-map); [Physical-bath proof](../research/physical-bath.md).

### M17
**Physical-bath upper bound.**

- **Question:** How do the triangle and Jensen/Cauchy inequalities turn an arbitrary POVM and CPTP receiver into one scalar objective?
- **Understanding target:** Follow the rank-one refinement, symmetry, and arithmetic-mean reduction without assuming the optimizer beforehand.
- **Dependencies:** [M10](#m10), [M13](#m13), [M16](#m16).
- **Connection:** The analytical bound covers all allowed branches.
- **Sources:** [Watrous, § 2.2,7.2](README.md#anchor-map); [Physical-bath proof](../research/physical-bath.md).

### M18
**Attaining the physical-bath optimum.**

- **Question:** How can a deterministic receiver saturate the scalar bound?
- **Understanding target:** Explain the phase correction, attenuation and population-transfer Kraus operators, together forming a TP recovery.
- **Dependencies:** [M15](#m15), [M16](#m16), [M17](#m17).
- **Connection:** The matching construction demonstrates that the converse is tight.
- **Sources:** [Watrous, § 2.2–2.3](README.md#anchor-map); [Physical-bath proof](../research/physical-bath.md).

### M19
**Sharp feedback transition.**

- **Question:** Why does optimal receiver type change as c varies?
- **Understanding target:** Recognize the boundary versus interior optimizer and identify which side needs a nonunitary conditional channel.
- **Dependencies:** [M17](#m17), [M18](#m18).
- **Connection:** The transition prices a specific kind of recovery control.
- **Sources:** [Watrous, § 3.2](README.md#anchor-map); [Physical-bath proof](../research/physical-bath.md).

### M20
**Unitary-only and witness comparison.**

- **Question:** Why can optimized dissipative feedback beat the entanglement witness when unitary feedback cannot?
- **Understanding target:** Interpret the exact unitary competitor, its equality regime and the one-way meaning of the witness.
- **Dependencies:** [M09](#m09), [M18](#m18), [M19](#m19).
- **Connection:** This is a matched all-trials comparison, not postselection.
- **Sources:** [Watrous, § 3.2,6.1](README.md#anchor-map); [Resource consequences](../research/consequences.md).

### M21
**Purifier-only feedback.**

- **Question:** Why does observing P rather than E lead to another conditional channel?
- **Understanding target:** Explain the prepared pure bath input, its transfer Kraus directions and why optimal purifier-only feedback has the unitary score.
- **Dependencies:** [M02](#m02), [M15](#m15), [M16](#m16).
- **Connection:** This separates information about bath preparation from information about bath output.
- **Sources:** [Watrous, § 2.1–2.3](README.md#anchor-map); [Physical-bath proof](../research/physical-bath.md).

### M22
**Joint detector-to-Kraus map.**

- **Question:** What happens when a pure detector effect is applied to E and P together?
- **Understanding target:** Relate X to the one conditional Kraus operator: a scalar identity term and an exchange term, with trace and rank fixed by the effect.
- **Dependencies:** [M10](#m10), [M11](#m11), [M12](#m12), [M21](#m21).
- **Connection:** The single-Kraus polar lemma now applies.
- **Sources:** [Watrous, § 2.2,6.1](README.md#anchor-map); [Detector-frontier proof](../research/detector-frontier.md).

### M23
**Exact separable measurement optimum.**

- **Question:** Why do conjugately unbiased product bases attain the optimum over all separable effects?
- **Understanding target:** Follow the rank-one trace-norm expression, concavity in the squared overlap, and the tight equal-overlap basis construction. Explain why noiseless refinement cannot be applied unchanged across the four-symbol noisy link.
- **Dependencies:** [M12](#m12), [M13](#m13), [M22](#m22).
- **Connection:** This quantifies two-register access without detector entanglement; contrast the [strict noisy-report construction](../research/noisy-separable-feedback.md).
- **Sources:** [Watrous, § 6.1,7.2](README.md#anchor-map); [Detector-frontier proof](../research/detector-frontier.md).

### M24
**Joint Bell measurement endpoint.**

- **Question:** How does an entangled Bell detector remove the remaining error?
- **Understanding target:** Recognize how each Bell outcome gives a scalar unitary and how ideal classical labels enable deterministic correction.
- **Dependencies:** [M12](#m12), [M22](#m22), [M23](#m23).
- **Connection:** This recovers the standard full-purification and full-SWAP teleportation endpoint.
- **Sources:** [Watrous, § 6.2–6.3](README.md#anchor-map); [Detector-frontier proof](../research/detector-frontier.md).

### M25
**Singular-value rank restriction.**

- **Question:** How does a bound on detector vector Schmidt rank constrain singular values of the conditional operator?
- **Understanding target:** Use the kernel of X to bound the smallest singular-value group and Cauchy–Schwarz to obtain the pointwise trace-norm bound.
- **Dependencies:** [M10](#m10), [M12](#m12), [M22](#m22).
- **Connection:** The proof prices intermediate ranks instead of only two endpoints.
- **Sources:** [Watrous, § 6.1](README.md#anchor-map); [Detector-frontier proof](../research/detector-frontier.md).

### M26
**Pointwise multi-rank attainment.**

- **Question:** Why do equal-modulus phasors build a tight rank-bounded branch for rank at least two?
- **Understanding target:** Connect the fixed trace and Frobenius constraints to diagonal entries with equal singular values on the active support.
- **Dependencies:** [M22](#m22), [M25](#m25).
- **Connection:** This supplies the branch construction underlying the frontier.
- **Sources:** [Watrous, § 6.1](README.md#anchor-map); [Detector-frontier proof](../research/detector-frontier.md).

### M27
**From one branch to a complete detector.**

- **Question:** Why is a favorable branch alone insufficient, and how does a finite frame fix this?
- **Understanding target:** Explain the equal-trace frame, diagonal and off-diagonal covariance averages, and exact POVM completeness. Check the cyclic average of the nonprojective four-effect noisy witness.
- **Dependencies:** [M13](#m13), [M25](#m25), [M26](#m26).
- **Connection:** The achieving detector counts every outcome rather than selecting successes.
- **Sources:** [Watrous, § 7.1–7.2](README.md#anchor-map); [Detector-frontier proof](../research/detector-frontier.md).

### M28
**Exact rank frontier and its exceptional endpoint.**

- **Question:** Why does rank one have a separate exact formula instead of merely substituting r=1?
- **Understanding target:** Distinguish the separable rank-one constraint from the multi-rank phasor construction, compare the resulting monotone fidelity scores and perfect-recovery requirement.
- **Dependencies:** [M23](#m23), [M24](#m24), [M25](#m25), [M27](#m27).
- **Connection:** This integrates the upper bound and achieving finite detector.
- **Sources:** [Watrous, § 6.1–6.2](README.md#anchor-map); [Detector-frontier proof](../research/detector-frontier.md).

### M29
**Dimension-dependent resource laws.**

- **Question:** How many detector Schmidt levels are needed for a finite fidelity gain in growing dimension?
- **Understanding target:** Interpret the exact threshold inequality, complete-SWAP rank/d endpoint, and fixed-r weak-transmission crossover without claiming uncharged hardware efficiency.
- **Dependencies:** [M19](#m19), [M20](#m20), [M28](#m28).
- **Connection:** The formulas identify what detector resource grows with d.
- **Sources:** [Watrous, § 3.2,6.1](README.md#anchor-map); [Resource consequences](../research/consequences.md).

### M30
**Integrated operational interpretation.**

- **Question:** Why can the same reduced channel have different optimally corrected fidelities?
- **Understanding target:** Reconstruct the physical-bath, purifier-only, separable, rank-constrained and unrestricted hierarchy; state what is exact and what is not a claim about diamond distance, finite-temperature baths or capacity.
- **Dependencies:** [M14](#m14), [M20](#m20), [M21](#m21), [M24](#m24), [M28](#m28), [M29](#m29).
- **Connection:** This unites the model, converse, construction and boundaries. Verify that four separable effects beat the qubit witness with a noisy report, without asserting global separable optimality.
- **Sources:** [Watrous, § 2.2,3.3,4.1,6.1–6.3,7.2](README.md#anchor-map); [Resource consequences](../research/consequences.md).
