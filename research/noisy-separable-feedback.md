# Noisy separable environment feedback: exact threshold witness

Take the [single-collision model](physical-bath.md) for two levels and residual amplitude one half:
```math
U_{SE}=(I-i\sqrt3\,\mathrm{SWAP}_{SE})/2,
\qquad |\Phi\rangle_{EP}=(|00\rangle+|11\rangle)/\sqrt2.
```

The detector performs one four-effect POVM on outgoing EP with each effect separable across E:P. Its true outcome y is passed through a single use of
```math
W(z|y)=\frac13\delta_{zy}+\frac16.
```
With probability one third the report is unchanged, and with probability two thirds it is replaced by an independent uniform symbol. The replacement flag is hidden. The receiver sees only z and may apply an arbitrary CPTP correction on S. All trials count, with no bypass, extra reports, shared helper–receiver entanglement, access to the reference, or postselection.

**Result.** Four nonzero strictly positive PPT effects and unitary corrections attain
```math
\boxed{F_{\rm wit}=\frac{370020371}{872000000}
+\frac{19363617\sqrt3}{436000000}=0.501259068720882\ldots\gt\frac12.}
```
The exact separable optimum and LOCC implementation are not claimed.

## Witness and proof

Order EP as 00,01,10,11. Define the seed
```math
a=\frac13,\quad h=\frac{213-71i}{1000},\quad b=\frac{272}{1000},\qquad
M=\begin{pmatrix}a&h&h&0\\\bar h&a&b&\bar h\\\bar h&b&a&\bar h\\0&h&h&a\end{pmatrix}.
```
For the three cyclic indices k=0,1,2 set
```math
\theta_k=2\pi k/3,\quad V_k=e^{-i\theta_k Z/2},\quad
D_k=V_k\otimes\overline{V_k}=\mathrm{diag}(1,e^{-i\theta_k},e^{i\theta_k},1).
```
The effects **before** report noise are
```math
M_k=\frac{999}{1000}D_k M D_k^\dagger+\frac{I_4}{4000},\qquad M_3=\frac{I_4}{4000}.
```
Cyclic averaging kills every nonzero off-diagonal entry of M (the repeated-character 00,11 block has zero off-diagonal entries) and gives
```math
\sum_{k=0}^2 D_k M D_k^\dagger=I_4,\qquad\sum_{k=0}^3M_k=I_4.
```

In symmetric and antisymmetric subspaces of the outer and inner basis pairs, M has scalar blocks a,a-b and a block
```math
\begin{pmatrix}a&2h\\2\bar h&a+b\end{pmatrix},
\qquad a(a+b)-4|h|^2\gt0.
```
Partial transpose on P gives two 2x2 blocks with diagonal pairs (a+b,a),(a-b,a) and off-diagonal magnitudes $`2|\mathrm{Re}h|,2|\mathrm{Im}h|`$. Both determinants are strictly positive:
```math
a(a+b)-4(\mathrm{Re}h)^2\gt0,\qquad a(a-b)-4(\mathrm{Im}h)^2\gt0.
```
Thus $`M,M^{\Gamma_P}\succ0`$. The local conjugations and identity admixtures preserve PPT. The 2x2 [PPT criterion](https://arxiv.org/abs/quant-ph/9605038) gives separability; every true effect is full rank and no additional report outcomes are required.

For reports k=0,1,2 the receiver uses
```math
R_k=\frac{13I+7i(\cos\theta_k X+\sin\theta_k Y)}{\sqrt{218}},\qquad R_3=I.
```
In computational EP coordinates the direct collision Kraus operators are
```math
K_{ep}=\frac{\delta_{ep} I-i\sqrt3|p\rangle\langle e|}{2\sqrt2},
\qquad\sum_{ep}K_{ep}^\dagger K_{ep}=I.
```
The report-z effective effect is $`N_z=M_z/3+I_4/6`$. Tracing out the detector gives the conditional system map $`\rho\mapsto\sum_{\alpha,\beta}(N_z)_{\beta\alpha}K_\alpha\rho K_\beta^\dagger`$, with composite indices alpha,beta=ep. The normalized squared Kraus-trace fidelity is
```math
(v_z)_{ep}=\mathrm{Tr}(R_z K_{ep})/2,
\qquad F_e=\sum_z v_z^\dagger N_z v_z.
```
This includes every true and replacement outcome. For the seed unitary, write
```math
C=13/\sqrt{218},\quad S=7/\sqrt{218},\quad
A=\frac{(2-i\sqrt3)C}{4\sqrt2},\quad B=\frac{\sqrt3 S}{4\sqrt2}.
```
Then $`v_0=(A,B,B,A)^T`$, and
```math
v_0^\dagger M v_0=2a|A|^2+2(a+b)|B|^2+8\mathrm{Re}(\bar A h B).
```
Covariance gives $`v_k=D_k v_0`$, so the first three terms coincide, and the fourth uses identity feedback. Direct substitution yields the stated exact fidelity. Since $`\sqrt3\gt433/250`$ by squaring,
```math
F_e\gt\frac{6829624067}{13625000000}\gt\frac12.
```
The [SymPy verifier](../verification/verify_noisy_separable_feedback.py) checks all these relations exactly.

## Benchmarks

### Fixed local Z/X measurement

For true outcome 0,+ the Kraus operator is
```math
K=\frac{I-i\sqrt3(|0\rangle+|1\rangle)\langle0|}{4}.
```
The four outcomes are equivalent by conjugation. In the quaternion operator basis (orthonormal for the normalized Hilbert-Schmidt inner product), let
```math
Q=(I,iX,iY,iZ),\quad k_j=\mathrm{Tr}(Q_jK)/2,\quad
D=\mathrm{diag}(7,3,3,3)/16,\quad H=\bar k k^T/3+D/6.
```
The branch score for a unitary with real unit quaternion coefficients q is the quadratic form in the real symmetric part of H. Here
```math
192\mathrm{Re}H=\begin{pmatrix}
21&2\sqrt3&3&2\sqrt3\\2\sqrt3&9&0&3\\3&0&9&0\\2\sqrt3&3&0&9
\end{pmatrix}.
```
The eigenvalues include 6 and the three roots of
```math
x^3-42x^2+516x-1944=0,\qquad
F_{ZX}=x_{\max}/48=0.493125892865949\ldots.
```

To prove CPTP optimality for this fixed measurement, let q be the unit real top eigenvector with eigenvalue $`\lambda=x_{\max}/192`$ of the real symmetric part of H, and put
```math
U=\sum_j q_j Q_j,\quad A=\sum_j(Hq)_jQ_j,\quad T=U^\dagger A.
```
As $`Hq=\lambda q+i\beta`$ with real beta perpendicular to q, T is Hermitian and $`\mathrm{Tr}(T)/2=\lambda`$. Moreover
```math
\|T-\lambda I\|=\|\beta\|\le\|\mathrm{Im}H\|\le\|k\|^2/6=1/24.
```
The last inequality follows from bounding the imaginary skew part of a complex rank-one matrix by half its trace. The compression to $`I,(iX+iZ)/\sqrt2`$ gives
```math
\lambda\ge(33+\sqrt{177})/384,\qquad \lambda-1/24\gt7/96.
```
Thus right multiplication by T minus D/6 is strictly positive in the coefficient space with inner product $`\mathrm{Tr}(L^\dagger R)/2`$. Subtracting the rank-one part of H leaves a slack annihilating q. Since a rank-one subtraction from a positive-definite matrix can have at most one nonpositive eigenvalue, this slack is PSD. For any CPTP recovery with Kraus operators L,
```math
\sum_\ell\mathrm{Tr}(L_\ell^\dagger L_\ell T)/2=\mathrm{Tr}(T)/2=\lambda.
```
The positive slack bounds each branch by lambda, which the unitary U achieves.

### Revealed replacement

Refine separable effects into weighted product rays for a clean upper bound. A normalized product ray e,p induces
```math
K=\frac{tI-i\sqrt3|\bar p\rangle\langle e|}{2\sqrt2},\quad
t=\langle e|\bar p\rangle,\quad |\det K|=|t|^2/4.
```
Pure-branch optimal CPTP contribution is the polar/SVD result
```math
\|K\|_*^2/4=(\mathrm{Tr}(K^\dagger K)+2|\det K|)/4.
```
Completeness gives weighted sums of the trace and squared modulus of t equal to 2 (the latter by Bell-state expectation). The clean separable optimum is 3/4, attained by unbiased local bases, as in the [detector frontier](detector-frontier.md). Replacement is independent, with unconditional depolarizing Pauli weights (7,3,3,3)/16. The best unconditional recovery is identity, attaining 7/16 because the receiver's positive trace-one witness cannot exceed the largest weight. Thus the revealed-replacement upper bound (also attained in that genie-aided model) is
```math
F_{\rm genie}=\frac13\frac34+\frac23\frac7{16}=\frac{13}{24}.
```
The flag is not actually available.

### Unrestricted mixing

The minimal purification identifies the reduced Choi state $`J=\mathrm{diag}(7,3,3,3)/16`$ in a quaternion Choi basis. Every four-effect measurement realizes a decomposition
```math
J_z=\sqrt J F_z\sqrt J,\quad F_z\succeq0,\quad\sum_zF_z=I,
\qquad J_z^{\rm noisy}=J_z/3+J/6
```
(absorb the environment basis change and transpose into the effects). Relax each receiver overlap witness, positive trace one, to any density matrix and choose pure maximizing vectors $`u_z`$. Fixing these makes the POVM part minimum-error discrimination of four unnormalized pure vectors $`x_z=\sqrt J u_z`$.

An optimal POVM can be a rank-one orthogonal PVM: on the span of these vectors, the discrimination SDP dual matrix dominates all outer products of the vectors and is strictly positive since the vectors span the space; complementary slackness forces compressed optimal effects to have rank at most one. The resulting four-vector tight frame (allow zero vectors) extends to an orthonormal basis in dimension four by completing the analysis isometry to a unitary. Compression preserves the objective.

Hence the relaxed upper bound uses $`F_z=|w_z\rangle\langle w_z|`$ with orthonormal vectors. Write
```math
s_z=|\langle\Phi|w_z\rangle|^2,\qquad\sum_zs_z=1.
```
The noisy state's top eigenvalue follows by diagonalizing its two-dimensional Bell/perpendicular block:
```math
\lambda(s)=\frac{8+4s+\sqrt{16s^2+64s+1}}{96}.
```
The square-root is concave since the numerator of its second derivative is proportional to $`4\cdot16-64^2\lt0`$. Jensen bounds the sum by
```math
4\lambda(1/4)=\frac{6+\sqrt8}{16}.
```
Real normalized Hadamard columns with first coordinate one half attain this bound; each noisy state is real symmetric in the quaternion Choi basis, so its real top eigenvector represents a unitary correction witness. This attains the relaxation by legitimate CPTP corrections.

## Scientific relationship

The [physical detector model](../README.md) and clean separable frontier combine with the noisy effective-POVM map, all-trials score, and trace-one correction relaxation from sister [Noisy-Environment-Feedback](https://github.com/GoGoKo699/Noisy-Environment-Feedback); see its [transfer analysis](https://github.com/GoGoKo699/Noisy-Environment-Feedback/blob/main/science/mixed-bath-transfer.md). The new threshold witness needs both, and shows that the clean optimal mutually unbiased local projective detector need not be optimal with a hidden noisy report. The result is constructive, not a new general separable-optimality theorem. The common educational anchor retained from both is John Watrous, The Theory of Quantum Information (Cambridge, 2018), sections 2.1–2.3, 3.2–3.3, 4.1–4.2, 6.1 and 6.2.3. The PPT criterion is inherited; novelty beyond the exact new instance has not been exhaustively established.

[Return to overview](../README.md) · [Verification](../verification/README.md) · [Learning bridge](../learning/README.md).
