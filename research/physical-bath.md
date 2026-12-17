# Exact recovery frontiers for a monitored mixed exchange bath

## 1. Model and score

Let the system $`S`$ and physical bath $`B`$ each have dimension $`d\ge2`$. The reference $`R`$ is inaccessible to all operations. The bath is initially $`I_B/d`$, independent of the input $`S`$. A single calibrated isotropic exchange is

```math
U_{SB}=cI_{SB}-is\,\mathrm{SWAP}_{SB},\qquad
0\le c\le1,\quad s=\sqrt{1-c^2}.
```

The coupling is fixed and its phase convention is known. There is no second collision, no preparation label for the mixed bath, no coherent return of the bath to the system, and no protected bypass carrying the system input. The helper measures the available bath-side registers, sends the outcome as a classical label, and discards those registers. The system receiver may condition an arbitrary trace-preserving completely positive (CPTP) map on that label. Its fresh auxiliary registers may assist this recovery but do not bypass the collision. All measurement and receiver outcomes count; there is no heralded rejection. We score the final system, with the record discarded, by entanglement fidelity

```math
F=\langle\Phi_d|(\mathrm{id}_R\otimes\mathcal C)(|\Phi_d\rangle\langle\Phi_d|)|\Phi_d\rangle,
\qquad |\Phi_d\rangle=d^{-1/2}\sum_{j=0}^{d-1}|j\rangle_R|j\rangle_S.
```

Here $`\mathcal C`$ is the entire corrected trace-preserving channel. If outcome $`m`$ induces Kraus operators $`K_{mj}`$ on the system, and the associated receiver has Kraus operators $`L_{m\ell}`$, then

```math
F=\frac1{d^2}\sum_{m,j,\ell}|\operatorname{Tr}(L_{m\ell}K_{mj})|^2,
\qquad \sum_\ell L_{m\ell}^\dagger L_{m\ell}=I.
```

This normalized Choi overlap counts every branch with its physical weight. It is not a conditional fidelity, worst-case error, or quantum-capacity formula. The average pure-state fidelity, with normalized Haar averaging over the $`d`$-level input, is $`(dF+1)/(d+1)`$. Every separable normalized Choi state satisfies $`F\le1/d`$; this is an entanglement witness, not a necessary condition for entanglement. Equivalently, the average fidelity exceeds the measure-and-prepare benchmark $`2/(d+1)`$ exactly when that witness is passed.

The unmonitored system map is

```math
\mathcal T(\rho)=c^2\rho+s^2\operatorname{Tr}(\rho)I/d.
```

For any receiver map $`\mathcal R`$, its entanglement fidelity is $`c^2F(\mathcal R)+s^2/d^2`$, since the constant replacement part always gives Choi overlap $`1/d^2`$. Thus even allowing arbitrary unmonitored recovery the best result is

```math
F_0=\frac{1+(d^2-1)c^2}{d^2}.
```

The channel without monitoring is entanglement breaking exactly when $`c^2\le1/(d+1)`$, by the separability criterion for its isotropic Choi state. Although this reduced channel is mixed unitary, the physically accessible bath is not the purifying dilation on which every Kraus decomposition can be realized by measurement.

## 2. Physical bath only: sharp deterministic fidelity

**Theorem 1.** Let the helper measure only the outgoing physical bath, with an arbitrary POVM. No purification is accessible. Then the optimal deterministic entanglement fidelity is

```math
F_B=\frac1{d^2}\max_{0\le y\le1}\left[(1+c(d-1)y)^2+s^2(d-1)(1-y^2)\right].
```

Define the threshold

```math
c_*=\frac{\sqrt{1+4d}-1}{2d}.
```

The optimizing parameter and score are

```math
y_* = \begin{cases} c/(1-dc^2),&0\le c<c_*,\\1,&c_*\le c\le1,\end{cases}
\qquad
F_B=\begin{cases}
\displaystyle \frac1d+\frac{(d-1)c^4}{d(1-dc^2)},&0\le c<c_*,\\[4pt]
\displaystyle \frac{(1+(d-1)c)^2}{d^2},&c_*\le c\le1.
\end{cases}
```

An orthonormal-basis bath measurement and a known phase correction followed by a dissipative recovery attain the optimum with $`d`$ classical labels.

### Converse

Refine any bath effect into rank-one effects $`w|v\rangle\langle v|`$ with $`\langle v|v\rangle=1`$ and $`w\gt 0`$. The receiver can ignore the new label and simulate the original coarse receiver, so refinement cannot reduce the optimum. The physical bath's initial mixture remains inaccessible: rank-one refinement of the *effect* does not refine the hidden Kraus index coming from that mixture.

The interaction commutes with $`V\otimes V`$ for every unitary $`V`$, and $`I/d`$ is invariant. Consequently any normalized rank-one effect is equivalent, up to system conjugations that preserve the score, to $`|0\rangle\langle0|`$. For such an effect of weight $`w`$, the system Kraus matrices are

```math
K_j=\sqrt{w/d}\,(c\delta_{j0}I-is|j\rangle\langle0|),\qquad j=0,\ldots,d-1.
```

Indeed, with bath input $`|j\rangle`$, the partial matrix element of the SWAP at bath output $`|0\rangle`$ is $`|j\rangle\langle0|`$. A known diagonal phase on the system output brings $`K_0/\sqrt{w/d}`$ to $`D=\operatorname{diag}(1,c,\ldots,c)`$ without altering the other Kraus matrices except for irrelevant phases. We absorb that correction into the receiver. Factoring out $`w/d`$, the branch objective before the fidelity normalization is

```math
Q=\sum_\ell\left|(L_\ell)_{00}+c\sum_{j>0}(L_\ell)_{jj}\right|^2
+s^2\sum_{\ell,j>0}|(L_\ell)_{0j}|^2.
```

For $`j\gt 0`$, let $`b_j=\sum_\ell|(L_\ell)_{0j}|^2`$ and $`y_j=\sqrt{1-b_j}`$. Trace preservation implies $`0\le b_j\le1`$ and

```math
\left\|((L_\ell)_{jj})_\ell\right\|_2\le y_j\quad(j>0),\qquad
\left\|((L_\ell)_{00})_\ell\right\|_2\le1.
```

Apply the triangle inequality to the vectors of diagonal entries in the first term of $`Q`$. With $`y=(d-1)^{-1}\sum_{j\gt 0}y_j`$, the second bound below is Cauchy–Schwarz:

```math
\begin{aligned}
Q&\le (1+c\sum_{j>0}y_j)^2+s^2\sum_{j>0}(1-y_j^2)\\
 &\le (1+c(d-1)y)^2+s^2(d-1)(1-y^2).
\end{aligned}
```

Completeness of the rank-one POVM gives $`\sum_m w_m=d`$. Thus summing each normalized contribution $`w_m Q_m/d^3`$ gives the asserted upper bound, regardless of the number of labels or receiver Kraus operators. The reasoning also applies to measurements with continuously distributed outcomes by replacing the weighted sums by integrals.

### Attainment and optimizing the scalar

Measure the departing bath in an orthonormal basis. For a detected vector $`|v\rangle`$, choose an orthonormal completion $`\{|v\rangle,|j\rangle:j\perp v\}`$. First rotate the phase of the $`|v\rangle`$ component by the inverse phase of $`c-is`$, thereby realizing the preceding gauge. Then use the receiver channel with Kraus operators

```math
L_0=|v\rangle\langle v|+y(I-|v\rangle\langle v|),\qquad
L_j=\sqrt{1-y^2}|v\rangle\langle j|\quad(j\perp v).
```

They satisfy $`\sum_jL_j^\dagger L_j=I`$. The first diagonal term gives $`1+c(d-1)y`$, and each jump contributes $`s^2(1-y^2)`$. The inequalities in the converse are equalities. This is a deterministic generalized amplitude-damping operation towards the detected level. It admits a direct isometry with a fresh $`d`$-level receiver ancilla: keep $`|v\rangle|0\rangle_A`$ fixed and map each orthogonal $`|j\rangle|0\rangle_A`$ to $`y|j\rangle|0\rangle_A+\sqrt{1-y^2}|v\rangle|j\rangle_A`$, up to the receiver's labeling of the ancilla. Extend this isometry to a unitary and discard the ancilla. This uses ideal known controls and a finite fresh receiver ancilla; neither native gate complexity nor physical energy cost is optimized.

The scalar objective is

```math
1+s^2(d-1)+2c(d-1)y+(d-1)(dc^2-1)y^2.
```

Its maximum lies at $`y=1`$ when $`c+dc^2\ge1`$. Otherwise the quadratic is concave and its vertex is $`y=c/(1-dc^2)`$. Substitution gives the two displayed expressions for $`F_B`$, including the common boundary value.

## 3. Restricted unitary feedback and an entanglement witness

**Theorem 2.** If the receiver may apply only a unitary, including arbitrary classical randomization over unitaries, the exact bath-only optimum is

```math
F_U=\frac{(1+(d-1)c)^2}{d^2}.
```

To prove this, the preceding rank-one reduction still applies. For one unitary $`L`$ let $`a=|L_{00}|`$. Then $`\sum_{j\gt 0}|L_{0j}|^2=1-a^2`$ by row normalization, and $`|L_{jj}|\le1`$. Hence

```math
Q\le(a+c(d-1))^2+s^2(1-a^2).
```

This is nondecreasing for $`0\le a\le1`$, as its quadratic coefficient is $`c^2\ge0`$ and its linear coefficient is nonnegative. It attains its maximum at $`a=1`$ with $`L=I`$ after the known phase gauge. Convex mixtures cannot increase a linear entanglement-fidelity score. This proves the same optimum over random-unitary feedback.

For $`0\le c\lt c_*`$, the interior vertex in Theorem 1 is strictly better than $`y=1`$; thus dissipative feedback is necessary to attain $`F_B`$. At $`c=c_*`$ the optimal $`y=1`$ is again unitary. At complete SWAP ($`c=0`$), the unitary receiver cannot change its maximally mixed input, giving $`F_U=1/d^2`$, whereas the optimal dissipative receiver can prepare the detected level and gives $`F_B=1/d`$.

More quantitatively,

```math
F_B>1/d\quad\text{for every }c>0,\qquad
F_U\le1/d\quad\iff\quad c\le\frac1{\sqrt d+1}.
```

The first claim follows from the positive $`c^4`$ term of the interior formula and monotonicity of the upper branch. The second follows by taking square roots; its boundary is strictly below $`c_*`$. There is thus a finite coupling interval in which deterministic nonunitary feedback can pass the entanglement witness but no unitary-only feedback can pass the same witness. This does **not** show that every unitary-corrected Choi state in that interval is separable. If the output contract is additionally covariant under arbitrary simultaneous input/output basis rotations, one may average the optimal protocol over a shared random choice of basis. The resulting Choi state is isotropic at the same fidelity, so in this covariant subclass the witness is also the exact entanglement-breaking threshold. No shared quantum entanglement is needed for this averaging.

For fixed dimension the strong-exchange excess over the benchmark is $`F_B-1/d=(d-1)c^4/d+O_d(c^6)`$ as $`c\to0`$. When $`d\to\infty`$ with $`c=\alpha/\sqrt d`$ and fixed $`0\lt \alpha\lt 1`$, one instead has $`dF_B\to1`$ and $`dF_U\to\alpha^2`$. These are distinct limiting regimes. The exact transition $`c_*\sim d^{-1/2}`$ is in the remaining coherent amplitude, not the transfer probability $`s^2`$.

## 4. What if the purification is physically available?

The physical register denoted $`B`$ in this account is the register denoted $`E`$ in the [detector frontier](detector-frontier.md). That account treats the entire Schmidt-number-restricted measurement hierarchy; here we compare physical access to the bath and purifier, and prove the one-register recovery converse.

Make the bath mixture explicit by preparing $`|\Phi_d\rangle_{BP}`$. Only $`B`$ interacts with $`S`$, and the purifier $`P`$ undergoes no operation until output readout. Because the initial system and reference are independent of this bath-purifier pair, the original bath-only experiment is exactly recovered by ignoring $`P`$. Compare three additional interfaces: measure $`P`$ alone; measure $`B,P`$ using only separable POVM effects on $`B:P`$; and measure $`B,P`$ jointly. In every case only a classical label reaches the receiver and no receiver-helper quantum interaction or pre-shared entanglement is used beyond the supplied bath-purifier state.

**Theorem 3.** With purifier-only access, optimal recovery gives $`F_P=F_U`$. With separable effects on $`B:P`$, the exact optimal fidelity is

```math
F_{\mathrm{sep}}=\frac1d\left[(d-2)\frac{c}{\sqrt d}+\sqrt{s^2+\frac{2c(c+1)}d}\right]^2.
```

Independent local projective measurements in mutually unbiased bases attain the separable optimum (so the result holds also for LOCC and even local measurements without adaptive communication, with the full pair of labels sent to the receiver). A joint Bell measurement attains $`F_{\mathrm{joint}}=1`$.

### A. Purifier-only access

Rank-one effects $`w|u\rangle\langle u|`$ on $`P`$ prepare $`B`$ in the known pure state $`|\overline u\rangle`$ with probability $`w/d`$. Here conjugation is in the basis used to define $`|\Phi_d\rangle`$. Since $`P`$ is not acted on by the collision, the same conditional system map arises whether this measurement is viewed as taking place before or after the collision. By unitary covariance we can assume that the conditional bath input is $`|0\rangle`$. Now the normalized system Kraus matrices after tracing out $`B`$ can be gauged to $`D=\operatorname{diag}(1,c,\ldots,c)`$ and $`s|0\rangle\langle j|`$, $`j\gt 0`$. The jump matrices have the opposite orientation to those in the bath-only setting.

Write $`a=\|((L_\ell)_{00})_\ell\|_2`$. Trace preservation bounds $`a\le1`$, each other diagonal-entry vector by norm one, and $`\sum_{\ell,j\gt 0}|(L_\ell)_{j0}|^2=1-a^2`$. Taking the triangle inequality as before gives the branch objective bound

```math
Q\le(a+c(d-1))^2+s^2(1-a^2)\le (1+c(d-1))^2.
```

The identity receiver after the appropriate phase gauge attains equality. Each rank-one outcome has the same normalized score, so the total weighted average is $`F_P=F_U`$. Note that the receiver is allowed arbitrary CPTP recovery in this comparator; the optimality of a unitary is a conclusion.

### B. A pure conditional Kraus branch

For a normalized $`BP`$ vector $`|x\rangle=\sum_{ij}X_{ij}|i\rangle_B|j\rangle_P`$, the matrix $`X`$ has Frobenius norm one. A rank-one effect $`w|x\rangle\langle x|`$ induces just one Kraus matrix on $`S`$:

```math
K=\sqrt{w/d}\, A,\qquad A=c\,\operatorname{Tr}(X^\dagger)I-isX^\dagger.
```

This follows by direct contraction with the normalized bath-purifier vector. For an arbitrary matrix $`K`$, the best contribution over trace-preserving receivers is $`\|K\|_1^2/d^2`$, where $`\|\cdot\|_1`$ denotes the trace norm (sum of singular values). For clarity, if $`K=V D_K W^\dagger`$ is a singular value decomposition, each diagonal-entry vector $`((W^\dagger L_\ell V)_{jj})_\ell`$ has norm at most one by trace preservation. The triangle inequality gives

```math
\sum_\ell|\operatorname{Tr}(L_\ell K)|^2\le(\operatorname{Tr}D_K)^2.
```

The single unitary $`L=WV^\dagger`$ attains equality, with arbitrary unitary completion of the polar factors if $`K`$ is singular. This is the familiar pure-branch polar correction of Gregoratti–Werner, rather than a new result. In particular, full CPTP recovery cannot beat unitary correction *when the helper's effect has produced a pure Kraus branch*. Bath-only monitoring differs precisely because the inaccessible purification leaves multiple Kraus operators even for each rank-one measurement effect.

### C. Separable effects: concavity bound and attainment

Every separable positive effect can be refined as a sum of rank-one product effects. Such refinement may enlarge the allowed measurement class relative to a particular LOCC implementation, which is legitimate for an upper bound. The receiver can always ignore the refined label. Let a refined effect be $`w|v\rangle\langle v|\otimes|u\rangle\langle u|`$, where each vector is normalized. Then $`X=v u^T`$, and

```math
A=c\langle v|\overline u\rangle I-is|\overline u\rangle\langle v|.
```

Set $`x=|\langle v|\overline u\rangle|^2\in[0,1]`$. A global phase lets us take the overlap nonnegative. The matrix on the span of $`|\overline u\rangle,|v\rangle`$ has squared Frobenius norm $`2c^2x+s^2`$ (the cross term is imaginary) and determinant with modulus $`cx`$, using $`|c-is|=1`$. For a two-dimensional matrix $`M`$, $`\|M\|_1^2=\operatorname{Tr}(M^\dagger M)+2|\det M|`$. Counting also the $`d-2`$ equal singular values $`c\sqrt x`$ on the complement shows

```math
g(x):=\|A\|_1^2=\left[(d-2)c\sqrt x+\sqrt{s^2+2c(c+1)x}\right]^2.
```

The formula extends to $`x=0,1`$ by continuity (at $`x=1`$ choose any second direction in the two-dimensional block). In expanded form it is an affine function of $`x`$ plus the nonnegative coefficient $`2(d-2)c`$ times

```math
h(x)=\sqrt{s^2x+2c(c+1)x^2}.
```

For $`a,b\ge0`$, $`h(x)=\sqrt{ax+bx^2}`$ has $`h''(x)=-a^2/[4(ax+bx^2)^{3/2}]\le0`$ wherever the radicand is positive, with the endpoint cases covered by continuity or linearity. Thus $`g`$ is concave.

For the refined product POVM, trace completeness gives $`\sum_m w_m=d^2`$. Testing completeness against the normalized bath-purifier vector gives $`\sum_m w_m x_m=d`$. Therefore the optimal pure-branch correction and Jensen's inequality yield

```math
F\le\sum_m\frac{w_m}{d^3}g(x_m)\le\frac1d g(1/d).
```

This upper bound covers arbitrary separable effects, not just measurements in chosen local bases. A computational-basis projective measurement of $`B`$ and a Fourier-basis projective measurement of $`P`$ give $`d^2`$ outcomes of weight one and overlap squared $`1/d`$ for every outcome. With each outcome's polar correction this realizes equality.

### D. Joint Bell measurement

Let $`\{W_a\}_{a=0}^{d^2-1}`$ be a Weyl unitary error basis: $`W_0=I`$, $`\operatorname{Tr}(W_a^\dagger W_b)=d\delta_{ab}`$, and $`\operatorname{Tr} W_a=0`$ for $`a\ne0`$. The Bell measurement with vectors $`\operatorname{vec}(W_a)/\sqrt d`$ is an orthonormal projective measurement on $`B P`$. In the matrix expression above its Kraus matrices are

```math
K_0=(c-is/d)I,\qquad K_a=-isW_a^\dagger/d\quad(a\ne0).
```

Each nonzero Kraus matrix is a scalar times a known unitary, so applying the inverse known unitary yields a scalar multiple of the identity on every branch. Their squared scalar amplitudes sum to $`c^2+s^2=1`$. Thus the corrected channel is exactly the identity, attaining $`F_{\mathrm{joint}}=1`$. At full SWAP this is standard entanglement swapping/teleportation; the purification is exactly the resource that enables that familiar mechanism. The helper needs joint access to both output registers for this Bell measurement.

## 5. Strict hierarchy and a finite example

For $`0\lt c\lt 1`$, the complete ordering is

```math
F_0<F_P=F_U\le F_B<F_{\mathrm{sep}}<F_{\mathrm{joint}}=1,
```

where $`F_U\lt F_B`$ precisely below $`c_*`$. The first inequality follows by subtraction, $`F_U-F_0=2(d-1)c(1-c)/d^2`$. To see the strict separable improvement without relying on numerical comparisons, consider local measurements on $`B,P`$ in the same real orthonormal basis and polar feedback for every pair. Those refinements give $`x=1`$ on $`d`$ of the $`d^2`$ pairs and $`x=0`$ on the others. Their score is

```math
F_{\mathrm{aligned}}=\frac{(1+(d-1)c)^2+(d-1)s^2}{d^2}.
```

The bath-only expression cannot simultaneously maximize both of its nonnegative terms when $`c,s\gt 0`$: the first needs $`y=1`$ and the second $`y=0`$. Thus $`F_B\lt F_{\mathrm{aligned}}\le F_{\mathrm{sep}}`$. Finally, $`F_{\mathrm{sep}}\lt 1`$ because the mutually unbiased $`x=1/d`$ pure branch has unequal singular values for $`s\gt 0`$: for $`d\gt 2`$ the complement singular values have squared value $`c^2/d\lt 1/d`$, whereas the squared Frobenius norm is one. Cauchy–Schwarz then makes $`\|A\|_1^2\lt d`$. For $`d=2`$, the explicit expression $`F_{\mathrm{sep}}=(1+c)/2`$ is strictly less than one. At full SWAP, $`F_0=F_P=F_U=1/d^2`$, $`F_B=F_{\mathrm{sep}}=1/d`$, and $`F_{\mathrm{joint}}=1`$. At no coupling all six scores equal one.

For qubits, $`c_*=1/2`$. At $`c=1/3`$, the bare fidelity is $`F_0=1/3`$, the best conditioned unitary and purifier-only fidelities are $`F_P=F_U=4/9`$, the physical-bath-only optimum is $`F_B=32/63`$, the separable two-register optimum is $`F_{\mathrm{sep}}=2/3`$, and joint access gives one. In particular, the physical bath alone can yield overlap strictly above one half with a nonunitary receiver, even though unitary feedback cannot. The exact values distinguish fully deterministic recovery, the precision of its entanglement witness, and perfect correction.

## 6. Provenance and boundaries

The mixed-environment obstacle is not new. Gregoratti and Werner, [Quantum Lost and Found](https://arxiv.org/abs/quant-ph/0209025), Theorem 1 and Section VI, establish the pure-dilation freedom of channel decompositions and exhibit a mixed-environment qubit counterexample with different coupling. Their [discrete-time feedback work](https://arxiv.org/abs/quant-ph/0403092) treats optimal feedback with initially pure environment and refined Kraus summands. The trace-norm polar correction for pure branches in Section 4B above is inherited from that framework. Trendelkamp-Schroer, Helm and Strunz, [Environment-Assisted Error Correction of Single-Qubit Phase Damping](https://arxiv.org/abs/1110.4806), Section IV, examine mixed initial environments for phase damping and particular unitary-based correction protocols. Harwood, Brunelli and Serafini, [Unified collision model of coherent and measurement-based quantum feedback](https://doi.org/10.1103/PhysRevA.108.042413), Appendix D, study partial-SWAP control with a second coherent system–controller collision, rather than the one-collision classical-message receiver studied here. The new quantitative contribution is the exact arbitrary-dimensional fidelity hierarchy for one specified isotropic exchange, the dissipative-feedback threshold and the optimal comparison with separate/joint physical measurements, not a claim that the qualitative mixed-bath limitation or teleportation is new.

The result assumes an initially maximally mixed equal-dimensional bath, a precisely specified isotropic partial SWAP and calibrated correction phases. A finite-temperature bath with unequal eigenvalues need not have the full covariance used in the converses. The recovered entanglement witness for a single unencoded collision is neither a worst-case diamond-error bound nor a storage lifetime or channel-capacity theorem. The joint Bell endpoint assumes access to the actual purifying register; it is not implementable merely from a classical preparation label of an arbitrary mixed bath. The separable model allows arbitrary separable positive effects, while the attaining protocol needs only fixed local bases and $`d^2`$ classical outcome pairs. No lower bound on implementation gates, time, cooling effort or communication cost is claimed; these are ideal operational resource comparisons. Many-collision collective protocols, realistic finite-temperature models and noisy records remain distinct questions.
