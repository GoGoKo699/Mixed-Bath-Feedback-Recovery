# Operational consequences and limits of the fidelity hierarchy

Use the model in [Physical-bath feedback](physical-bath.md) and [Detector frontier](detector-frontier.md): one partial-SWAP collision with a maximally mixed bath, one environmental measurement and outcome-conditioned deterministic system recovery. The channel is the corrected **system** channel, with all outcomes averaged and no retained output flag unless explicitly stated. Let $`F(\mathcal N)=\langle\Phi_d|J(\mathcal N)|\Phi_d\rangle`$ with normalized Choi state $`J`$. Put $`s^2=1-c^2`$.

## Fidelity, an isotropic implementation, and distillability

For any trace-preserving $`d`$-level channel the Haar-average pure-state fidelity with identity is

```math
\overline F=(dF+1)/(d+1).
```

A separable state on the reference and system has overlap at most $`1/d`$ with $`\Phi_d`$ (by Cauchy--Schwarz for pure product states, then convexity). The Choi state of an entanglement-breaking (EB) channel is separable, and conversely a separable Choi state characterizes an EB channel [1]. Thus $`F\gt 1/d`$ certifies a non-EB corrected channel, and is equivalent to exceeding the Haar-average measure-and-prepare benchmark $`2/(d+1)`$ [2]. The latter is attainable by measuring and repreparing in a shared random orthonormal basis.

There is an explicit isotropic realization at the same optimal fidelity in every access class studied here, including the rank-limited class. Given any fixed protocol inducing $`\mathcal N`$, rotate the bath detector basis by a shared random unitary $`V`$, by $`V\otimes\bar V`$ if the purifier is also measured, and conjugate every system recovery operation by $`V`$. Since partial SWAP commutes with $`V\otimes V`$, the physical bath is invariant, and $`|\Phi_d\rangle_{EP}`$ is invariant under $`V\otimes\bar V`$, the rotated protocol induces $`\rho\mapsto V\mathcal N(V^\dagger\rho V)V^\dagger`$. This does **not** require a pre-collision operation on the unknown payload. Neither separability nor detector Schmidt rank changes under these local rotations. Classical randomization over $`V`$ and discarding its label twirls the Choi state to

```math
J_F=F\Phi_d+\frac{1-F}{d^2-1}(I-\Phi_d),\qquad \Phi_d=|\Phi_d\rangle\langle\Phi_d|.
```

The Choi overlap is unchanged. Haar averaging is exact; a finite weighted realization exists by finite-dimensional convexity (or an appropriate finite unitary design). The isotropic state is separable precisely for $`F\le1/d`$: necessity follows from the product-state overlap bound; sufficiency follows by twirling product states with overlaps $`0`$ and $`1/d`$ and mixing them. For $`F\gt 1/d`$, it violates the reduction criterion since $`J_{F,R}=I/d`$ and $`\langle\Phi_d|(I/d\otimes I-J_F)|\Phi_d\rangle=1/d-F\lt 0`$. By the distillation theorem for reduction-criterion-violating states [3], it has distillable entanglement. In fact every corrected Choi state with $`F\gt 1/d`$ is distillable, since the communicating reference and receiver can locally twirl it to this isotropic state.

Consequently, under **independent repeated realizations** of the same corrected channel with a fresh bath (and measurement/controller resources) on each use, the sender can prepare local maximally entangled pairs and transmit one half per use. With additional two-way classical communication between sender and receiver, they can distill entanglement at a positive asymptotic rate and teleport. This is a strictly positive two-way-assisted quantum transmission rate, not a formula for the unassisted quantum capacity, not a rate claim uniform as $`c\to0`$, and not a capacity comparison with arbitrary unsupplied resources.

## Bath-only advantage and strict access hierarchy

The bare channel is depolarizing with $`F_0=(1+(d^2-1)c^2)/d^2`$ and is EB precisely when $`c\le c_0=1/\sqrt{d+1}`$. Define

```math
c_U=\frac{1}{\sqrt d+1},\qquad c_*=\frac{\sqrt{1+4d}-1}{2d}.
```

The thresholds satisfy $`c_U\lt c_*\lt c_0`$ (evaluate the increasing polynomial $`dc^2+c-1`$ at $`c_U`$ and $`c_0`$). The optimal unitary-feedback fidelity is $`F_U=(1+(d-1)c)^2/d^2`$, which exceeds $`1/d`$ exactly for $`c\gt c_U`$. In contrast, the optimal arbitrary-CPTP bath-feedback fidelity satisfies $`F_B\gt 1/d`$ for every $`c\gt 0`$. In the dissipative regime $`0\le c\le c_*`$,

```math
F_B-1/d=\frac{(d-1)c^4}{d(1-dc^2)}\sim\frac{d-1}{d}c^4\quad(c\downarrow 0,\ d\text{ fixed}).
```

Thus physical-bath-only measurement and **dissipative** feedback construct a distillable Choi channel for any nonzero residual direct-transmission amplitude, even where the bare channel is EB. Throughout $`0\lt c\le c_U`$, every unitary-only protocol falls below or on the fixed maximally-entangled-overlap witness, whereas optimal CPTP feedback exceeds it. This is a fidelity separation; it does not generally establish that all unitary-feedback corrected channels are EB (see counterexample below).

For separate bath and purifier access, write $`R=\sqrt{d(1-c^2)+2c(c+1)}`$; the exact expression gives $`d\sqrt{F_{\rm sep}}=(d-2)c+R`$. For $`0\lt c\lt 1`$:

* $`R\gt 1+c`$ since the difference of their squares is $`(d-1)(1-c^2)\gt 0`$. Hence $`F_{\rm sep}\gt F_U`$.
* $`R\ge2c`$ and $`1\gt c`$. Expanding $`dF_{\rm sep}-[1+(d-1)c^2]`$ gives $`(2c/d)[1+(d-2)R-(2d-3)c]\gt 0`$.
* In the dissipative regime, $`1-dc^2\ge c`$, so $`F_B-1/d\le (d-1)c^3/d\lt (d-1)c^2/d`$. In the unitary regime $`F_B=F_U`$.

Therefore $`F_{\rm sep}\gt F_B`$ strictly for every interior $`c`$. For fixed $`d`$ the small-$`c`$ uplift is linear:

```math
F_{\rm sep}-1/d=\left(\frac{2(d-2)}{d\sqrt d}+\frac2{d^2}\right)c+O_d(c^2).
```

This differs from the quartic bath-only uplift. The full-purifier joint Bell measurement attains 1; the separable value is strictly smaller for $`c\lt 1`$ because $`R\lt d-(d-2)c`$ (the difference of squares is $`(1-c)(d-1)[d-(d-2)c]\gt 0`$).

At complete SWAP $`c=0`$, physical-bath measurement and classical feedback are necessarily measure-and-prepare because the outgoing system is independent of the payload and the detector only supplies a classical label. With the purifier supplied but separable effects, every refined Kraus matrix is rank one, and corrected composites remain rank one; the corrected channel is again EB. Yet the joint Bell measurement perfectly reverses the SWAP (teleportation). For Schmidt-number-$`r`$ measurement effects at full SWAP, the corrected Choi state has Schmidt number at most $`r`$: refine effects, and the resulting Kraus matrices, including any recovery Kraus composition, have rank at most $`r`$. The achievable $`F_r=r/d`$ certifies Schmidt number at least $`r`$, since a pure Schmidt-rank-$`q`$ state has squared overlap with $`\Phi_d`$ at most $`q/d`$, and the bound extends to mixtures. In particular, $`r\ge2`$ supplies a distillable Choi channel at full SWAP. This is a **measurement-effect Schmidt-rank** statement, not a bound on laboratory entanglement consumption or local gate count.

## The unitary-only witness is not an EB criterion in general

All unitary-only bath-feedback corrected channels are unital. Indeed, for rank-one bath effect $`w|v\rangle\langle v|`$, the sum of $`K_jK_j^\dagger`$ of its subchannel is $`(w/d)I`$. Conditional unitary conjugation preserves it, and weights sum to $`d`$. Arbitrary bath effects reduce to this statement by refinement or linearity.

For **qubits only**, a unital channel has a Choi state with both marginals $`I/2`$. Local unitary changes of basis diagonalize its real $`3\times3`$ Pauli correlation matrix (signed singular-value decomposition), making the state Bell diagonal. A Bell-diagonal two-qubit state is nonseparable precisely when its largest Bell probability exceeds $`1/2`$ (partial-transpose eigenvalues are the complementary $`1/2-p_j`$, and PPT suffices for $`2\times2`$ [4]). Each locally rotated Bell eigenvector is maximally entangled; its overlap is achieved with $`\Phi_2`$ by one final output unitary. Such a unitary can be absorbed into the allowed feedback. Hence the universal optimal $`F_U`$ upper bound implies that **all** unflagged unitary-only corrected qubit channels are EB for $`c\le1/(\sqrt2+1)`$; above this threshold a non-EB one is attainable. This reasoning does not apply in other dimensions.

An explicit counterexample in dimension four makes the caveat essential. Take $`d=4`$, $`c=33/100\lt 1/3=c_U`$. Measure the physical bath in its computational basis. After the usual per-outcome phase gauge, each branch $`j`$ has Kraus matrices $`D_j/\sqrt d`$, $`-is|k\rangle\langle j|/\sqrt d`$ for $`k\ne j`$, where $`D_j=cI+(1-c)|j\rangle\langle j|`$. Compose the phase gauge with a unitary $`W_j`$ that acts as a signed swap on each of two disjoint pairs: pair $`j`$ with $`0`$ if $`j\ne0`$, otherwise pair $`0`$ with $`1`$, and pair the two remaining labels. On a pair $`(a,b)`$ take $`W_j|a\rangle=|b\rangle`$ and $`W_j|b\rangle=-|a\rangle`$. This is a valid deterministic unitary-only recovery.

Set

```math
|\chi\rangle=\frac{|00\rangle}{\sqrt2}+\frac{|11\rangle+|22\rangle+|33\rangle}{\sqrt6}.
```

In the $`j`$-th transformed witness $`(I\otimes W_j^\dagger)|\chi\rangle`$, the two signed pair terms of the partial-transposed Choi contribution from $`D_j`$ are $`-2c/\sqrt{12}`$ and $`-2c^2/6`$; the other Kraus matrices contribute $`s^2\lambda_j`$, where $`\lambda_0=1/2`$ and all other $`\lambda_j=1/6`$. Summing and including both $`1/\sqrt d`$ normalization factors (matrix and Choi) gives

```math
\langle\chi|J^{T_R}|\chi\rangle=\frac1{16}\left(1-\frac{4c}{\sqrt3}-\frac{7c^2}{3}\right)<0.
```

At $`c=33/100`$ the bracket is $`7459/10000-33/(25\sqrt3)`$. Both terms are positive, and $`7459^2=55{,}636{,}681\lt 58{,}080{,}000=10^8(33/(25\sqrt3))^2`$, proving strict negativity; numerically the witness is $`-0.00101264720814`$. Thus this system channel is NPT, despite the universal bound $`F_U=(1+3c)^2/16=0.24750625\lt 1/4`$ holding for ALL unitary-only protocols. A direct matrix calculation of the example gives $`F=0.05569375`$ and minimum partial-transpose eigenvalue $`-0.00299042`$. No claim of distillability of this particular NPT state follows just from that negative expectation (the witness has Schmidt rank four). More generally, do not confuse the fixed-overlap witness with a complete separability test.

The qubit claim above concerns the unflagged channel. If the measurement register is retained at receiver output, a different channel is being assessed, with extra output dimension; conditional Choi states can be entangled even when the averaged unflagged channel is EB.

## Sources

1. M. Horodecki, P. W. Shor and M. B. Ruskai, *Entanglement Breaking Channels*, Rev. Math. Phys. 15, 629 (2003), [arXiv:quant-ph/0302031](https://arxiv.org/abs/quant-ph/0302031), Choi-separability and measure-and-prepare equivalences.
2. M. A. Nielsen, *A simple formula for the average gate fidelity of a quantum dynamical operation*, Phys. Lett. A 303, 249–252 (2002), [arXiv:quant-ph/0205035](https://arxiv.org/abs/quant-ph/0205035), identity-target Haar-average relation.
3. M. Horodecki and P. Horodecki, *Reduction criterion of separability and limits for a class of distillation protocols*, Phys. Rev. A 59, 4206 (1999), [DOI:10.1103/PhysRevA.59.4206](https://doi.org/10.1103/PhysRevA.59.4206), distillability from violation of the reduction criterion.

4. M. Horodecki, P. Horodecki and R. Horodecki, *Separability of Mixed States: Necessary and Sufficient Conditions*, Phys. Lett. A 223, 1–8 (1996), [arXiv:quant-ph/9605038](https://arxiv.org/abs/quant-ph/9605038), PPT sufficiency in two-by-two systems.
