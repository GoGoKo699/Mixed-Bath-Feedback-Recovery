"""Exact symmetric four-symbol PPT witness for mixed-bath feedback.
No numerical optimizers or floating point determine pass/fail.
Requires SymPy. Ordering of EP basis: 00,01,10,11.
"""
import sympy as s

I, Q, rt3 = s.I, s.Rational, s.sqrt(3)
Id2, Id4 = s.eye(2), s.eye(4)
X = s.Matrix([[0, 1], [1, 0]])
Y = s.Matrix([[0, -I], [I, 0]])
h, c = Q(213, 1000) - I*Q(71, 1000), Q(272, 1000)
M = s.Matrix([[Q(1,3), h, h, 0],
              [s.conjugate(h), Q(1,3), c, s.conjugate(h)],
              [s.conjugate(h), c, Q(1,3), s.conjugate(h)],
              [0, h, h, Q(1,3)]])
def simplify_matrix(T):
    return T.applyfunc(s.simplify)
def PT(T):
    return s.Matrix(4, 4, lambda a,b: T[2*(a//2)+b%2, 2*(b//2)+a%2])
def leading_minors(T):
    return [s.simplify(T[:i,:i].det()) for i in range(1,5)]
assert M == M.conjugate().T
for name, T in [('M', M), ('partial transpose', PT(M))]:
    minors = leading_minors(T)
    assert all(m > 0 for m in minors)
    print(name, 'leading minors:', minors)
omega = (-1-I*rt3)/2
cs = [1, -Q(1,2), -Q(1,2)]
ss = [0, rt3/2, -rt3/2]
D = [s.diag(1, omega**j, s.conjugate(omega)**j, 1) for j in range(3)]
assert all(simplify_matrix(d*d.conjugate().T) == Id4 for d in D)
E = [simplify_matrix(Q(999,1000)*d*M*d.conjugate().T + Id4/4000) for d in D] + [Id4/4000]
# local unitary conjugation preserves positivity and PPT; direct completeness.
assert simplify_matrix(sum(E, s.zeros(4))) == Id4
R = [(13*Id2+7*I*(x*X+y*Y))/s.sqrt(218) for x,y in zip(cs,ss)] + [Id2]
assert all(simplify_matrix(r*r.conjugate().T) == Id2 for r in R)
# K_ep = <ep|U_{SE}(|.>_S |Phi+>_{EP})>
K = [(int(e==p)*Id2-I*rt3*Id2[:,p]*Id2[:,e].T)/(2*s.sqrt(2)) for e in range(2) for p in range(2)]
assert simplify_matrix(sum([k.conjugate().T*k for k in K], s.zeros(2))) == Id2
# Entanglement fidelity for noisy z is <v_z| (E_z/3+I_4/6) |v_z>.
v = [s.Matrix([s.trace(r*k)/2 for k in K]) for r in R]
F = s.simplify(sum([(w.conjugate().T*(e/3+Id4/6)*w)[0] for w,e in zip(v,E)]))
expected = 19363617*rt3/436000000+Q(370020371,872000000)
assert s.simplify(F - expected) == 0
assert Q(433,250)**2 < 3
lower = F.subs(rt3,Q(433,250))
assert lower == Q(6829624067,13625000000)
assert lower > Q(1,2)
print('F:', F)
print('rigorous lower bound:', lower, '>', Q(1,2))
print('F (display approximation):', F.evalf(16))
