"""Numerical sanity checks for the exact detector Schmidt-number frontier.

All claims of optimality rest on the analytic proof.  Tests use explicit
finite matrices, reconstructed Kraus operators, and deterministic seeds.
No external solver, random cloud service, or repository access is required.
"""
from itertools import permutations, product
import math
import numpy as np


def frontier(d, c, r):
    s2 = max(0.0, 1.0 - c * c)
    if r == 1:
        return ((1.0 - 2.0 / d) * c + np.sqrt(s2 / d + 2.0*c*(c+1.0)/d**2))**2
    beta = r / d
    return ((1.0 - beta) * c + np.sqrt(beta*beta*c*c + beta*s2))**2


def pointwise_bound(d, c, r, t):
    s2 = max(0.0, 1-c*c)
    if r == 1:
        return (d - 2)*c*t + np.sqrt(s2 + 2*c*(c+1)*t*t)
    return (d - r)*c*t + np.sqrt(r*r*c*c*t*t + r*s2)


def seed(d, c, r, t):
    """Build normalized X of trace t which saturates the pointwise bound."""
    if r == 1:
        x = np.zeros((d, d), dtype=complex)
        x[0, 0] = t
        x[0, 1] = np.sqrt(max(0.0, 1-t*t))
        return x
    if c == 1:
        # Any allowed detector does the job; use the same trace and rank.
        return seed(d, 0.0, r, t)
    s = np.sqrt(1-c*c)
    a = c*t
    radius = np.sqrt(a*a+s*s/r)
    target = r*a - 1j*s*t
    m = np.clip(abs(target)/(r*radius), 0, 1)
    rotation = target/abs(target) if abs(target) else 1.0
    if r % 2 == 0:
        theta = np.arccos(m)
        phasors = [np.exp(1j*theta)]*(r//2) + [np.exp(-1j*theta)]*(r//2)
    else:
        theta = np.arccos(np.clip((r*m-1)/(r-1), -1, 1))
        phasors = [1.0] + [np.exp(1j*theta)]*((r-1)//2) + [np.exp(-1j*theta)]*((r-1)//2)
    z = radius*rotation*np.asarray(phasors)
    diag = np.zeros(d, dtype=complex)
    diag[:r] = (a-z)/(1j*s)
    return np.diag(diag)


def fourier(d):
    j = np.arange(d)
    return np.exp((2j*np.pi/d)*j[:, None]*j[None, :])/np.sqrt(d)


def detector_frame(d, c, r):
    """Yield (probability, matrix). Each effect's weight is d**2*p."""
    if r == 1:
        f = fourier(d)
        for u in np.eye(d, dtype=complex).T:
            for v in f.T:
                yield 1/d**2, np.outer(u, v.conj())
        return
    x = seed(d, c, r, 1/np.sqrt(d))
    perms = list(permutations(range(d)))
    for p in perms:
        yield 1/((d+1)*math.factorial(d)), x[np.ix_(p,p)]
    f = fourier(d)
    x = f@x@f.conj().T
    omega = np.exp(2j*np.pi/3)
    prob = d/((d+1)*math.factorial(d)*3**d)
    for p in perms:
        y = x[np.ix_(p,p)]
        for k in product(range(3), repeat=d):
            phases = omega**np.asarray(k)
            yield prob, phases[:,None]*y*phases.conj()[None,:]


def detector_kraus(d, c, x):
    """Independently contract the physical collision and bath purification."""
    s = np.sqrt(1-c*c)
    swap = np.eye(d*d).reshape(d,d,d,d).transpose(0,1,3,2).reshape(d*d,d*d)
    u = c*np.eye(d*d)-1j*s*swap
    # The detector vector is conjugate-transposed matrix X, with E index first.
    z = x.conj().T.reshape(-1)
    phi = np.eye(d).reshape(-1)/np.sqrt(d)
    kraus = np.zeros((d,d),dtype=complex)
    for col in range(d):
        joint = np.kron(np.eye(d)[:,col],phi)
        evolved = (np.kron(u,np.eye(d))@joint).reshape(d, d*d)
        kraus[:,col] = evolved@z.conj()
    return kraus


def rank_of(x):
    return int(np.sum(np.linalg.svd(x, compute_uv=False) > 1e-8))


def check_seed_and_pointwise():
    rng = np.random.default_rng(20261217)
    seed_cases = random_cases = 0
    for d in range(2,13):
        for r in range(1,d+1):
            for c in (0.0,0.13,0.37,0.5,0.79,0.99,1.0):
                s = np.sqrt(1-c*c)
                for t in (0.0,1/np.sqrt(d),0.41*np.sqrt(r),np.sqrt(r)):
                    x = seed(d,c,r,t)
                    assert np.isclose(np.linalg.norm(x),1.0,atol=3e-8)
                    assert np.isclose(np.trace(x),t,atol=3e-8)
                    assert rank_of(x) <= r
                    a = c*np.trace(x)*np.eye(d)-1j*s*x
                    value = np.linalg.svd(a,compute_uv=False).sum()
                    upper = pointwise_bound(d,c,r,t)
                    assert np.isclose(value,upper,atol=3e-8), (d,c,r,t,value,upper)
                    seed_cases += 1
                for _ in range(5):
                    left = rng.normal(size=(d,r))+1j*rng.normal(size=(d,r))
                    right = rng.normal(size=(r,d))+1j*rng.normal(size=(r,d))
                    x = left@right
                    x /= np.linalg.norm(x)
                    trace = np.trace(x)
                    if trace:
                        x *= np.exp(-1j*np.angle(trace))
                    a = c*np.trace(x)*np.eye(d)-1j*s*x
                    value = np.linalg.svd(a,compute_uv=False).sum()
                    upper = pointwise_bound(d,c,r,abs(trace))
                    assert value <= upper+3e-10, (d,c,r,value,upper)
                    random_cases += 1
    return seed_cases, random_cases


def check_frames():
    frame_cases = effect_cases = collision_cases = 0
    for d in (2,3,4):
        for r in range(1,d+1):
            for c in (0.0,0.2,0.5,0.83,1.0):
                s = np.sqrt(1-c*c)
                frame = np.zeros((d*d,d*d),dtype=complex)
                p_sum = trace_mean = fidelity = 0.0
                for j,(p,x) in enumerate(detector_frame(d,c,r)):
                    z = x.conj().T.reshape(-1)
                    frame += p*np.outer(z,z.conj())
                    p_sum += p
                    trace_mean += p*abs(np.trace(x))**2
                    assert rank_of(x) <= r
                    assert np.isclose(np.linalg.norm(x),1.0,atol=1e-9)
                    assert np.isclose(abs(np.trace(x))**2,1/d,atol=1e-9)
                    a = c*np.trace(x)*np.eye(d)-1j*s*x
                    if j in (0,1,2):
                        physical = detector_kraus(d,c,x)
                        assert np.allclose(physical,a/np.sqrt(d),atol=1e-10)
                        collision_cases += 1
                    v,_,wh = np.linalg.svd(a)
                    recovery = wh.conj().T@v.conj().T
                    assert np.allclose(recovery.conj().T@recovery,np.eye(d))
                    fidelity += (p/d)*abs(np.trace(recovery@a))**2
                    effect_cases += 1
                assert np.allclose(frame,np.eye(d*d)/d**2,atol=1e-10), (d,c,r,np.linalg.norm(frame-np.eye(d*d)/d**2))
                assert abs(p_sum-1)<1e-10
                assert abs(trace_mean-1/d)<1e-10
                expected = frontier(d,c,r)
                assert abs(fidelity-expected)<1e-9, (d,c,r,fidelity,expected)
                frame_cases += 1
    return frame_cases,effect_cases,collision_cases


def check_limits_and_resource():
    cases=0
    for d in (2,3,4,10,64,1024):
        for r in range(1,d+1):
            assert np.isclose(frontier(d,0,r),r/d)
            assert np.isclose(frontier(d,1,r),1)
        for c in (0.0,0.08,0.4,0.81,0.999):
            values = np.array([frontier(d,c,r) for r in range(1,d+1)])
            assert np.all(np.diff(values)>0)
            assert np.isclose(values[-1],1)
            for r in range(2,d+1):
                q = np.sqrt(frontier(d,c,r))
                ratio = (q-c)**2/(1+c*c-2*c*q)
                assert np.isclose(ratio,r/d,atol=1e-7)
                cases += 1
    for r in (1,2,4,8):
        for alpha in (0,0.3,1,1.5,3):
            d=10**8
            score=d*frontier(d,alpha/np.sqrt(d),r)
            assert np.isclose(score,(alpha+np.sqrt(r))**2,rtol=3e-7)
            cases += 1
    return cases


if __name__ == '__main__':
    a,b=check_seed_and_pointwise()
    c,d,e=check_frames()
    f=check_limits_and_resource()
    print(f"PASS: {a} exact pointwise seeds, {b} randomized pointwise inequalities; "
          f"{c} complete finite frames ({d} effects, {e} independent physical collision contractions); "
          f"{f} monotonicity, inverse-budget and crossover cases.")
