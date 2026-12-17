# Mixed-Bath Feedback Recovery

**Exact deterministic recovery limits for a maximally mixed bath in a single partial-SWAP collision.**

A mixed-unitary reduced channel need not expose its random-unitary record in the physical environment. This repository quantifies the difference between observing the outgoing bath, observing its preparation purifier, and performing measurements with controlled entanglement across the two registers. It also identifies when a genuinely dissipative receiver is strictly better than conditional unitaries.

## Model

A system and a maximally mixed bath each have dimension $`d\ge2`$. The system may carry unknown entanglement with an inaccessible reference. They interact once through

```math
U=cI-is\,\mathrm{SWAP},\qquad
0\le c\le1,\quad s=\sqrt{1-c^2}.
```

After the collision, a helper measures the specified accessible bath-side registers and communicates a classical outcome. The receiver applies a deterministic, outcome-dependent recovery channel on the system. No coherent bath-to-system link, second collision, bypass, postselection or access to the reference is permitted. The score is the entanglement fidelity of the corrected channel at maximally mixed input, counting every trial.

## Exact recovery frontiers

| Access and recovery | Optimal score | Achieving protocol |
|---|---|---|
| No record | Baseline | Identity receiver |
| Physical bath, unitary feedback | Unitary frontier | Projective measurement and phase correction |
| Physical bath, arbitrary CPTP feedback | Bath frontier | Projective measurement and amplitude damping |
| Purifier only | Unitary frontier | Projective measurement and polar correction |
| Both registers, separable effects | Rank-one frontier | Two unbiased local bases and polar correction |
| Both registers, Schmidt-number budget | Rank frontier | Constrained tight detector frame and polar correction |
| Joint unrestricted measurement | One | Bell measurement and polar correction |

### Physical bath: when dissipation helps

The unmonitored and unitary-feedback optima are

```math
F_0=\frac{1+(d^2-1)c^2}{d^2},
\qquad F_U=\frac{(1+(d-1)c)^2}{d^2}.
```

The physical-bath optimum with general deterministic feedback is

```math
F_B=\frac{1}{d^2}\max_{0\le y\le1}
\left[(1+c(d-1)y)^2+s^2(d-1)(1-y^2)\right].
```

The maximum is strictly greater than the unitary optimum for $`0\le c\lt c_*`$, where

```math
c_*=\frac{\sqrt{1+4d}-1}{2d}.
```

For positive residual transmission, the bath-only deterministic optimum passes the separable-Choi fidelity witness, even for couplings at which the unitary-only optimum cannot pass that witness. This witness is not a general classification of entanglement breaking in higher dimensions.

[Physical-bath theorem, converse and attaining recovery](research/physical-bath.md)

### Both registers: charge detector entanglement

Let $`r`$ be the maximum Schmidt number of each POVM effect across the bath–purifier partition. Refinement into vectors of Schmidt rank at most $`r`$ is allowed. The exact rank-one optimum is

```math
F_1=\left[(1-2/d)c+\sqrt{s^2/d+2c(c+1)/d^2}\right]^2.
```

For every integer $`2\le r\le d`$, write $`\beta=r/d`$. The entire remaining frontier is

```math
F_r=\left[(1-\beta)c+\sqrt{\beta^2c^2+\beta s^2}\right]^2.
```

This is attained by a finite complete detector frame with conditional polar unitaries, not by postselecting a single effect. The rank-one expression is exceptional. At full SWAP the fidelity is exactly $`r/d`$; for any nontrivial collision, perfect recovery requires the unrestricted rank budget. At fixed nontrivial coupling, a dimension-independent increase over the residual-transmission fidelity requires rank proportional to dimension.

[Schmidt-number frontier, constructive measurement and inverse resource law](research/detector-frontier.md)

### A concrete exact example

For two levels and residual amplitude one third, the sequence of optimal fidelities is:

| Access | Fidelity |
|---|---:|
| No record | 1/3 |
| Purifier only or unitary feedback on bath | 4/9 |
| Physical bath with deterministic dissipative recovery | 32/63 |
| Both registers, independent unbiased measurements | 2/3 |
| Joint Bell measurement | 1 |

[Operational consequences, entanglement witness and its limits](research/consequences.md)

### Hidden replacement: four separable effects suffice

In a qubit collision with residual amplitude one half, suppose the four-symbol detector report is unchanged with probability one third and otherwise replaced by an independent uniform symbol, with the replacement flag hidden. Four full-rank separable effects on bath and purifier, with unitary corrections and no discarded trials, attain **0.501259068720882…**, strictly above one half.

| Detector or benchmark | All-trial fidelity |
|---|---:|
| Fixed local Z/X detector, optimal CPTP correction | 0.493125892865949… |
| New separable four-effect construction | 0.501259068720882… |
| Separable, replacement flag revealed (upper bound) | 13/24 |
| Joint unrestricted detector, hidden replacement (exact optimum) | (6+√8)/16 |

The proof certifies separability via positivity under partial transpose, and the strict inequality by exact arithmetic. The separable optimum and LOCC implementation remain open.

[Noisy separable feedback: construction, proof and comparisons](research/noisy-separable-feedback.md) · Sister: [Noisy-Environment-Feedback](https://github.com/GoGoKo699/Noisy-Environment-Feedback)

## Research scope

The results are exact for the specified isotropic single-collision model, arbitrary system dimension with ideal classical communication (unless the specialized noisy-report model is stated), and the stated classes of detector effects and receiver operations. They do not establish optimal circuit cost, a bound in entangled ancilla pairs, an arbitrary-temperature spectrum theorem, a quantum-capacity formula, or general multipartite detector complexity. The polar correction and unrestricted environment-assisted random-unitary correction are established foundations; the physical mixed-bath optimization and constrained detector frontier are the model-specific results developed here.

- [Related work and precise contribution boundaries](references/RELATED_WORK.md) · [Bibliography](references/references.bib)
- [Reproducible numerical checks](verification/README.md)
- [Learning route](learning/README.md) · [30 milestones](learning/MILESTONES.md)
- [Machine-readable navigation](llms.txt)

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
