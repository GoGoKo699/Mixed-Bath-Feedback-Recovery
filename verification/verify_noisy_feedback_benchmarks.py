"""Independent exact tests for the hidden-replacement witness and comparators.

Requires SymPy. All tests are symbolic; approximate results are display only.
Dual and discrimination arguments rely on the analytic proof accompanying this test.
"""
import sympy as s

I = s.I
r = s.Rational
rt2, rt3 = s.sqrt(2), s.sqrt(3)
id2, id4 = s.eye(2), s.eye(4)
X = s.Matrix([[0, 1], [1, 0]])
Y = s.Matrix([[0, -I], [I, 0]])
Z = s.diag(1, -1)
Qs = [id2, I*X, I*Y, I*Z]
simp = lambda A: A.applyfunc(s.simplify)
norm2 = lambda A: s.simplify((A.conjugate().T*A).trace())
zero = lambda A: simp(A) == s.zeros(*A.shape)

# System S, detector E, purifier P. Kraus operators independently computed
# by direct contraction of the 8x8 collision with normalized Bell ket.
SWAP = s.Matrix(4, 4, lambda a,b: int(a == 2*(b % 2)+b//2))
U_SE = (id4-I*rt3*SWAP)/2
bell = s.Matrix([1,0,0,1])/rt2
A = simp(s.kronecker_product(U_SE,id2)*s.kronecker_product(id2,bell))
K = [A.extract([ep,ep+4],[0,1]) for ep in range(4)]
assert zero(A.conjugate().T*A-id2)
assert all(zero(k - (int(e==p)*id2-I*rt3*id2[:,p]*id2[:,e].T)/(2*rt2))
           for (e,p),k in zip([(0,0),(0,1),(1,0),(1,1)],K))

# Direct Choi representation in a real quaternion basis.
kq = [s.Matrix([s.trace(q.conjugate().T*k)/2 for q in Qs]) for k in K]
J = simp(sum([c*c.conjugate().T for c in kq],s.zeros(4)))
assert J == s.diag(7,3,3,3)/16
assert s.trace(J) == 1
print("Choi spectrum:", J.diagonal())

# Direct all-trial witness. Independent expression with Choi matrices
# (transpose relative to the POVM is explicit).
h,b = r(213,1000)-I*r(71,1000),r(272,1000)
a = r(1,3)
M = s.Matrix([[a,h,h,0],[s.conjugate(h),a,b,s.conjugate(h)],
              [s.conjugate(h),b,a,s.conjugate(h)],[0,h,h,a]])
def pt(T):
    return s.Matrix(4,4, lambda i,j: T[2*(i//2)+j%2,2*(j//2)+i%2])
D = [s.diag(1,(-1-I*rt3)/2,(-1+I*rt3)/2,1)**k for k in range(3)]
Ms = [simp(r(999,1000)*d*M*d.conjugate().T+id4/4000) for d in D]+[id4/4000]
assert zero(sum(Ms,s.zeros(4))-id4)
for mz in Ms:
    for mat in [mz,pt(mz)]:
        assert zero(mat-mat.conjugate().T)
        assert all(s.simplify(mat[:d,:d].det())>0 for d in range(1,5))
Rs = [(13*id2+7*I*(x*X+y*Y))/s.sqrt(218)
      for x,y in [(1,0),(-r(1,2),rt3/2),(-r(1,2),-rt3/2)]]+[id2]
assert all(zero(R.conjugate().T*R-id2) for R in Rs)
# Choi vector of corrected map for each EP ray; explicit reference system.
fc = 0
for mz,R in zip(Ms,Rs):
    N = mz/3+id4/6
    C = s.Matrix.hstack(*[s.kronecker_product(id2,R*k)*bell for k in K])
    jz = C*N.T*C.conjugate().T
    fc += (bell.conjugate().T*jz*bell)[0]
fc = s.simplify(fc)
assert fc == r(370020371,872000000)+19363617*rt3/436000000
assert r(433,250)**2<3 and fc.subs(rt3,r(433,250))>r(1,2)
print("PPT witness:",fc,fc.evalf(17))

# Fixed Z(E)/X(P) benchmark: compute all 4 real quaternion branch matrices.
# TP dual proof uses ||Im H||<=1/24, and the top eigenvalue of a
# 2x2 real compression is >7/96+1/24.
Ddiag = s.diag(7,3,3,3)/16
z = s.symbols("z")
poly = (z-6)*(z**3-42*z**2+516*z-1944)
for e in [0,1]:
    for phase in [1,-1]:
        v = s.kronecker_product(id2[:,e],s.Matrix([1,phase])/rt2)
        Kbranch = simp(sum([s.conjugate(v[j])*K[j] for j in range(4)],s.zeros(2)))
        k = s.Matrix([s.trace(Q*Kbranch)/2 for Q in Qs])
        H = simp(s.conjugate(k)*k.T/3+Ddiag/6)
        R = H.applyfunc(s.re)
        assert s.expand((192*R).charpoly(z).as_expr()-poly)==0
        assert norm2(k)==r(1,4)
        off = s.Matrix([R[1,0],0,R[3,0]])
        assert norm2(off)>0
        axis = s.Matrix([0,*list(off/s.sqrt(norm2(off)))])
        W=s.Matrix.hstack(id4[:,0],axis)
        comp=simp(W.T*R*W)
        assert s.expand(comp.charpoly(z).as_expr()-
                        (z-(33+s.sqrt(177))/384)*(z-(33-s.sqrt(177))/384)).simplify()==0
assert (33+s.sqrt(177))/384-r(1,24)>r(7,96)
p = z**3-42*z**2+516*z-1944
roots = s.polys.polytools.intervals(p,eps=r(1,10)**14)
hi = max(b for (a,b),m in roots)
lo = max(a for (a,b),m in roots)
assert lo>6
print("Fixed Z/X benchmark:",(lo/48).evalf(16),(hi/48).evalf(16))

# Revealed replacement: trace sum 2, determinant sum 1/2.
clean = (2+2*r(1,2))/4
genie = r(1,3)*clean+r(2,3)*r(7,16)
assert clean==r(3,4) and genie==r(13,24)
print("Revealed replacement:",genie)

# Unrestricted rank-one orthogonal POVM reduction: direct eigenvalue
# equation of noisy rank-one branch with parameter t=|<Phi|w>|^2.
t=s.symbols("t",nonnegative=True)
C = s.Matrix([[7*t,s.sqrt(21*t*(1-t))],
              [s.sqrt(21*t*(1-t)),3*(1-t)]])/48+s.diag(7,3)/96
expected=(8+4*t+s.sqrt(16*t**2+64*t+1))/96
assert s.simplify(C.charpoly(z).as_expr().subs(z,expected))==0
rad=s.sqrt(16*t**2+64*t+1)
assert s.simplify(s.diff(rad,t,2)+1008/(16*t**2+64*t+1)**s.Rational(3,2))==0
# Direct real Hadamard branches saturate t=1/4.
H4=s.Matrix([[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])/2
assert H4.T*H4==id4
rootJ=s.diag(s.sqrt(7),rt3,rt3,rt3)/4
Fopt=s.simplify(4*expected.subs(t,r(1,4)))
assert Fopt==(6+s.sqrt(8))/16
for w in [H4[:,j] for j in range(4)]:
    C=rootJ*w*w.T*rootJ/3+J/6
    assert C==C.T
    assert s.simplify((C-expected.subs(t,r(1,4))*id4).det())==0
print("Unrestricted optimum:",Fopt,Fopt.evalf(17))
print("All independent symbolic benchmark and witness checks passed.")
