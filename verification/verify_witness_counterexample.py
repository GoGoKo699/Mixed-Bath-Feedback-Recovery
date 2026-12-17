"""Verify the d=4 counterexample directly from the physical collision."""
import numpy as np

d, c = 4, 33 / 100
s = np.sqrt(1 - c*c)
I = np.eye(d, dtype=complex)
swap = np.eye(d*d).reshape(d, d, d, d).transpose(1, 0, 2, 3).reshape(d*d, d*d)
U = c*np.eye(d*d) - 1j*s*swap
U = U.reshape(d, d, d, d)
J = np.zeros((d*d, d*d), complex)
total = np.zeros((d,d), complex)
for j in range(d):
    a,b = (0,1) if j == 0 else (j,0)
    rest = [k for k in range(d) if k not in (a,b)]
    W = np.zeros((d,d), complex)
    for x,y in [(a,b), tuple(rest)]:
        W[y,x] = 1
        W[x,y] = -1
    phase = I.copy()
    phase[j,j] = c + 1j*s
    for k in range(d):
        K = W @ phase @ U[:,j,:,k] / np.sqrt(d)
        total += K.conj().T @ K
        v = K.T.reshape(-1)/np.sqrt(d)
        J += np.outer(v, v.conj())
assert np.allclose(total, I)
assert np.allclose(J.reshape(d,d,d,d).trace(axis1=0,axis2=2), I/d)
pt = J.reshape(d,d,d,d).transpose(2,1,0,3).reshape(d*d,d*d)
chi = np.diag([1/np.sqrt(2)] + [1/np.sqrt(6)]*3).reshape(-1)
phi = I.reshape(-1)/np.sqrt(d)
witness = (chi.conj() @ pt @ chi).real
exact = (1 - 4*c/np.sqrt(3) - 7*c*c/3)/16
fidelity = (phi.conj() @ J @ phi).real
assert np.isclose(witness, exact, atol=1e-14)
assert 7459**2 < 58080000
assert witness < 0 and (1+3*c)**2/16 < 1/4
assert np.isclose(fidelity, .05569375)
print(f"PASS: NPT witness {witness:.12g}; fidelity {fidelity:.10g}; min PT eigenvalue {np.linalg.eigvalsh(pt)[0]:.10g}")
