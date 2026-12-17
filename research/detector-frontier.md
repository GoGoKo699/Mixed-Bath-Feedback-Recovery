# Exact detector-entanglement frontier for a partial-SWAP collision

## Model and result

Let the system $`d`$-level register $`S`$ collide once with $`d`$-level bath $`E`$, initially maximally mixed. Represent the bath preparation by a maximally entangled state of $`E`$ and a purifier $`P`$:

```math
|\Phi\rangle_{EP}=d^{-1/2}\sum_{j=0}^{d-1}|j,j\rangle,
\qquad U_{SE}=cI-is\,\mathrm{SWAP}_{SE},\qquad s=\sqrt{1-c^2},\quad 0\le c\le1.
```

Both $`E,P`$ are available to a detector *after* the collision. The detector sends only a classical outcome to the receiver, who may apply any outcome-dependent trace-preserving quantum channel on $`S`$. All trials count. There is no coherent transfer from the detector to $`S`$, no measurement jointly with $`S`$, and no access to the input's reference. The charged detector resource is the **Schmidt number of each POVM effect** across $`E:P`$: effects must admit decompositions into nonnegative rank-one terms with vector Schmidt rank at most $`r`$. This is a restriction on effects, not the ordinary matrix rank of an effect, and is not a claim about the elementary gate complexity of performing the measurement.

Let $`F_r(d,c)`$ denote the largest entanglement fidelity at the maximally mixed system input over this detector class and over arbitrary deterministic conditional recovery. For every $`d\ge2`$ the exact result is
```math
F_1(d,c)=\left[(1-2/d)c+
\sqrt{\frac{s^2}{d}+\frac{2c(c+1)}{d^2}}\right]^2,
```

and, for every integer $`2\le r\le d`$,

```math
\boxed{F_r(d,c)=\left[(1-r/d)c+
\sqrt{(r/d)^2c^2+(r/d)s^2}\right]^2.}
```

The two formulas differ genuinely at intermediate collision strength. For $`r=1`$ the restriction is precisely separable POVMs, and an independent pair of projective measurements in conjugately unbiased bases achieves the bound. For $`r\ge2`$ we exhibit a finite tight detector frame of Schmidt-rank-at-most-$`r`$ vectors. The construction uses only unitary feedback for each complete, refined detector outcome. The unrestricted score is $`F_d=1`$. The trace-norm/polar bound for the recovery of each single-Kraus branch is the classical-feedback result of Gregoratti and Werner (2003, Proposition 8); the new optimization is over the explicitly restricted detector.

## Reduction to an operator frame

Refining each effect into allowed rank-one terms can only increase the attainable fidelity, because the original recovery can ignore the refinement. It therefore suffices to consider effects
```math
M_j=w_j|z_{X_j}\rangle\langle z_{X_j}|,\qquad
|z_X\rangle=\sum_{e,p}\overline{X_{p e}} |e\rangle_E |p\rangle_P,
\quad \|X\|_F=1,\quad \mathrm{rank}X\le r.
```

The vector-to-matrix map is an antilinear Hilbert-space isometry and preserves Schmidt rank. In particular, the outcome has a single (not necessarily normalized) Kraus operator

```math
K_j=\sqrt{w_j/d}\,A_j,\qquad
A_j=c\mathrm{Tr}(X_j)I-isX_j.
```

This follows by expanding $`U_{SE}(|\psi\rangle_S\otimes|\Phi\rangle_{EP})`$ and taking the detector overlap. The completeness of the effects implies
```math
\sum_jw_j=d^2,\qquad
\sum_jw_j|\mathrm{Tr}X_j|^2=d.
```

The second identity is the expectation of completeness in $`|\Phi\rangle`$.

For a single Kraus operator $`A`$, the maximum of $`\sum_\ell|\mathrm{Tr}(L_\ell A)|^2`$ over recovery Kraus operators with $`\sum_\ell L_\ell^\dagger L_\ell=I`$ is $`\|A\|_*^2`$. For completeness, take singular-value decomposition $`A=V D W^\dagger`$. The operators $`W^\dagger L_\ell V`$ satisfy the same completeness, so the vector over $`\ell`$ of their $`i`$th diagonal entries has Euclidean norm at most one. The triangle inequality after weighting by the diagonal entries of $`D`$ gives the upper bound $`\mathrm{Tr}D`$ on the square root of the score. The unitary $`L=W V^\dagger`$ attains it. Thus the whole optimization is

```math
F_r=\sup\frac1{d^3}\sum_j w_j
\left\|c\mathrm{Tr}(X_j)I-isX_j\right\|_*^2.
```

There is no omitted normalization by the probability of a detector outcome.

## Pointwise upper bound and exact optimizer for rank at least two

A global phase on $`X`$ changes only the phase of $`A`$. Choose the phase so $`t=\mathrm{Tr}X\ge0`$ and put $`a=ct`$. Since $`t^2\le r`$ (Cauchy–Schwarz on the singular values), all allowed traces lie in the interval $`[0,\sqrt r]`$.

For $`A=aI-isX`$, its squared Frobenius norm is
```math
\|A\|_F^2=da^2+s^2.
```

The cross term vanishes because the trace of $`X`$ is real. If $`r\lt d`$, the min--max characterization of singular values gives $`\sigma_{r+1}(A)\le a`$: on the kernel of $`X`$, which has dimension at least $`d-r`$, $`A`$ acts as $`aI`$. Write $`u`$ for the sum of squares of the smallest $`d-r`$ singular values. Then $`u\le(d-r)a^2`$, and Cauchy–Schwarz yields

```math
\|A\|_*\le\sqrt{(d-r)u}+\sqrt{r(da^2+s^2-u)}.
```

The right-hand side is nondecreasing until $`u=(d-r)(da^2+s^2)/d`$, which is at least $`(d-r)a^2`$. It is therefore at most its value at $`u=(d-r)a^2`$. The same conclusion for $`r=d`$ follows directly by Cauchy–Schwarz. Consequently, for all $`r`$, inequality (1) is
```math
\|A\|_*\le(d-r)a+\sqrt{r^2a^2+rs^2}.

```

For every $`r\ge2`$, (1) is sharp *at every feasible trace*. Suppose $`s\gt 0`$. Set

```math
R=\sqrt{a^2+s^2/r},\qquad Z=ra-ist.
```

Choose $`r`$ complex numbers $`z_k`$ of equal absolute value $`R`$ whose sum is $`Z`$. This is possible because $`|Z|\le rR`$ is equivalent to $`t^2\le r`$. An explicit choice is as follows. Set $`m=|Z|/(rR)`$ and rotate all phasors by $`Z/|Z|`$ (use one if $`Z=0`$). For even $`r`$, use equal numbers of $`e^{i\theta}`$ and $`e^{-i\theta}`$ with $`\cos\theta=m`$. For odd $`r\ge3`$, use one phasor one and $`(r-1)/2`$ conjugate pairs with $`\cos\theta=(rm-1)/(r-1)`$. Multiply each by $`R`$ and the common rotation.

Take $`X`$ diagonal with its first $`r`$ entries $`(a-z_k)/(is)`$ and the remaining entries zero. It has trace $`t`$ and
```math
\|X\|_F^2=\frac{ra^2+rR^2-2a\mathrm{Re}Z}{s^2}=1.
```

Its rank is at most $`r`$. The singular values of $`A`$ are $`r`$ copies of $`R`$ and $`d-r`$ copies of $`a`$, giving equality in (1). At $`s=0`$ the answer is instead immediately $`F_r=1`$, since the system is unperturbed, and no special detector is required.

With $`x=t^2`$, let

```math
G_r(x)=\big[(d-r)c\sqrt{x}+\sqrt{r^2c^2 x+rs^2}\big]^2.
```

This function is concave on its domain: on expansion the only potentially nonlinear term has the form of a nonnegative multiple of $`\sqrt{Ax+Bx^2}`$ with $`A,B\ge0`$, whose second derivative for $`x\gt 0`$ and $`Ax+Bx^2\gt 0`$ is $`-A^2/[4(Ax+Bx^2)^{3/2}]`$; the concavity extends by continuity to the boundary. Completeness and Jensen's inequality imply bound (2):
```math
\frac{1}{d^3}\sum_j w_j G_r(|\mathrm{Tr}X_j|^2)
\le \frac1dG_r(1/d).

```

The right side is the claimed rank-$`r`$ formula.

## Explicit finite tight detector frame

For $`r\ge2`$, use the above diagonal construction with $`t=1/\sqrt d`$. A Haar conjugation orbit of any such $`X`$ gives a tight frame, because conjugation fixes the identity component and acts irreducibly on complex traceless matrices, and the squared Hilbert--Schmidt norm of the identity component is exactly $`t^2/d=1/d^2`$. A finite ensemble is enough. The following elementary finite construction avoids needing a continuous detector or an unspecified design.

Decompose $`X=(t/d)I+Y`$ where $`Y`$ is diagonal and traceless. Define two ensembles:

1. Uniformly conjugate $`X`$ by all permutation matrices. The traceless part has mean zero, lies in the traceless diagonal subspace of dimension $`d-1`$, and has covariance $`(\|Y\|_F^2/(d-1))`$ times that subspace's projector. This follows because its permutation-symmetric covariance has constant diagonal, constant off-diagonal entries and zero row sum.
2. First conjugate $`X`$ by the discrete Fourier matrix. Then its traceless part has zero diagonal. Uniformly conjugate this matrix by every permutation matrix and every diagonal matrix whose entries are independently uniform third roots of unity. The phase average kills all covariance between distinct ordered off-diagonal matrix elements: the character of $`(i,j)`$ is $`\omega_i\overline{\omega_j}`$, distinct for different $`i\ne j`$ under the independent third-root phases. The permutation average equalizes the variance on every off-diagonal matrix element. The traceless part thus has mean zero and covariance $`(\|Y\|_F^2/[d(d-1)])`$ times the off-diagonal subspace projector.

Mix these ensembles with weights $`1/(d+1)`$ and $`d/(d+1)`$, respectively, obtaining probabilities $`p_j`$ on matrices $`X_j`$. The proportions are their subspace dimensions divided by $`d^2-1`$. Every matrix is a unitary conjugate of $`X`$, so rank, trace and pointwise score are unchanged. Its scalar component is common, the traceless covariance is isotropic, and the cross term vanishes. Because $`\|Y\|_F^2=1-1/d^2`$, the average operator-space covariance is exactly $`I/d^2`$. Under the antilinear detector-vector isometry this gives

```math
\sum_j p_j |z_{X_j}\rangle\langle z_{X_j}|=I_{EP}/d^2.
```

Therefore $`M_j=d^2p_j|z_{X_j}\rangle\langle z_{X_j}|`$ gives a valid finite POVM of the required Schmidt number. Every branch attains (1) and has $`|\mathrm{Tr}X_j|^2=1/d`$, so the tight frame attains (2), using polar-unitary correction. The explicit enumeration uses at most $`d!+d!\,3^d`$ effects (duplicates can be combined); this is an existence/construction result, **not** an efficient detector compilation claim. Alternatively, a finite subensemble of at most $`d^4`$ members is guaranteed by Carathéodory's theorem in the affine space of trace-one Hermitian matrices of dimension $`d^4-1`$. Either route leaves physical gate count, measurement hardware, detector timing, and the size of the classical message unoptimized.

## Why rank one differs

A normalized rank-one $`X`$ has form $`|u\rangle\langle v|`$. After the phase choice $`\mathrm{Tr}X=t\in[0,1]`$, its nonzero support fits into a two-dimensional space where its matrix can be chosen as
```math
X=\begin{pmatrix}t&\sqrt{1-t^2}\\0&0\end{pmatrix}.
```

The trace norm of the $`2\times2`$ part of $`A`$ follows from the sum of its squared singular values plus twice the absolute determinant. Since the remaining $`d-2`$ singular values equal $`a`$, one obtains the exact expression

```math
\|A\|_*=(d-2)ct+\sqrt{s^2+2c(c+1)t^2}.
```

Its square is again concave in $`t^2`$ by the same expansion as above. Completeness bounds the entanglement fidelity by its value at $`t^2=1/d`$, divided by $`d`$. A product projective measurement in computational and Fourier bases (with complex conjugation as needed) has precisely this overlap for every outcome matrix and is complete. Its polar-corrected score is $`F_1`$ above. Thus the result is exact even over arbitrary separable detectors, not merely LOCC; the optimum uses independent local projective measurements.

For $`0\lt c\lt 1`$ and $`0\lt t\lt 1`$, the pointwise bound (1) with $`r=1`$ is strictly larger than the exact rank-one norm. Indeed
```math
(a+\sqrt{a^2+s^2})^2-(2a^2+s^2+2at)
=2a(\sqrt{a^2+s^2}-t)>0.
```

The inequality uses $`a^2+s^2-t^2=s^2(1-t^2)\gt 0`$. In particular, the exceptional separable formula cannot be obtained by merely substituting $`r=1`$ into the multi-rank expression.

## Detector resource consequences

At full SWAP ($`c=0`$), every Schmidt-number bound has the exact score $`F_r=r/d`$. This is a restricted-entanglement measurement version of teleporting back the quantum state which has left $`S`$. At no collision ($`c=1`$), all scores equal one.

For a nontrivial collision $`0\le c\lt 1`$, the rank-$`r\ge2`$ score increases strictly with $`\beta=r/d`$. Its square root is $`c(1-\beta)+\sqrt{c^2\beta^2+s^2\beta}`$. Its derivative is positive since $`(2c^2\beta+s^2)^2-4c^2(c^2\beta^2+s^2\beta)=s^4\gt 0`$. Together with the rank-one exception, perfect recovery under the detector restriction requires $`r=d`$.

For $`c\lt 1`$ fixed, demanding an entanglement fidelity at least $`q^2`$ with $`q\in(c,1]`$ requires, among $`r\ge2`$,

```math
\frac rd\ge\frac{(q-c)^2}{1+c^2-2cq}.
```

This follows by squaring the rank law after isolating the nonnegative square root; the denominator is strictly positive. Subject to the separate rank-one formula, this gives the exact minimum integer Schmidt-number budget. In particular, a dimension-independent improvement above $`c^2`$ requires measurement Schmidt rank proportional to $`d`$; bounded rank cannot supply it. At weak residual transmission $`c=\alpha/\sqrt d`$ and fixed integer $`r\ge1`$, the formulas give the sharp crossover
```math
\lim_{d\to\infty}dF_r(d,\alpha/\sqrt d)=(\alpha+\sqrt r)^2.
```

The coefficient at rank one uses the exceptional formula and agrees with the stated limit. The result concerns entanglement fidelity at maximally mixed input, not directly worst-case diamond error. It converts to Haar-average pure-state fidelity via $`(dF_r+1)/(d+1)`$.

## Boundary of the clean-report result

The refinement in the clean-measurement converse relies on the receiver obtaining the fine outcome. A fixed noisy report alphabet changes that resource. At qubit residual amplitude one half with four-symbol hidden replacement, the [separable-effect witness](noisy-separable-feedback.md) uses nonprojective full-rank PPT effects and exceeds both one half and the fixed clean-optimal local Z/X detector's noisy score. The exact separable noisy-report optimum is not established.

## Attribution and verification scope

- M. Gregoratti and R. F. Werner, *Quantum Lost and Found*, J. Mod. Opt. 50, 915–933 (2003), [arXiv:quant-ph/0209025](https://arxiv.org/abs/quant-ph/0209025), Proposition 8: the optimal polar correction for a completely refined Kraus record is inherited. The detector-rank optimization, probability-normalized bound, and achieving constrained frame are the contributions above.
- B. Trendelkamp-Schroer, J. Helm and W. T. Strunz, *Environment-Assisted Error Correction of Single-Qubit Phase Damping*, [arXiv:1110.4806](https://arxiv.org/abs/1110.4806), Section IV: mixed physical environments can invalidate a single-Kraus projection record. That work considers specific phase-damping unitary-feedback prescriptions, not this partial-SWAP detector-rank problem.
- A. Harwood, M. Brunelli and A. Serafini, *Unified collision model of coherent and measurement-based quantum feedback*, [Phys. Rev. A 108, 042413 (2023)](https://doi.org/10.1103/PhysRevA.108.042413): considers two controller collisions and indirect system control, whereas here there is one collision and a direct correcting channel conditioned only on detector data.

The accompanying verifier checks the exact achieving diagonal seeds, explicit finite POVM completeness, detector rank, trace and numerically reconstructed polar scores on a finite grid; random rank-bounded matrices test the pointwise inequalities. The proof above, rather than those checks, establishes the arbitrary-dimension statement. An arbitrary classical outcome record and arbitrary outcome-dependent system unitaries are treated as supplied capabilities; no claim is made about optimal implementation cost, physical energy constraints, or the more general arbitrary thermal bath spectrum.
