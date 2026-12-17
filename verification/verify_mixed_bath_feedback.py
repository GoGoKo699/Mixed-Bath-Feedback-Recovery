"""Numerical consistency checks for exact partial-SWAP feedback formulas.
Proofs are analytic; these tests do not certify optimality or priority.
"""
import numpy as np

def bath(d,c):
    cp=(np.sqrt(1+4*d)-1)/(2*d)
    if c>=cp: return (1+(d-1)*c)**2/d**2,1.
    return 1/d+(d-1)*c**4/(d*(1-d*c*c)), c/(1-d*c*c)

def sep(d,c):
    s2=1-c*c
    return ((d-2)*c/np.sqrt(d)+np.sqrt(s2+2*c*(c+1)/d))**2/d

def f_kraus(ks, d):
    return sum(abs(np.trace(k))**2 for k in ks)/d**2

def matrix_unit(d,i,j):
    m=np.zeros((d,d),complex); m[i,j]=1
    return m

def branch(d,c,v):
    s=np.sqrt(1-c*c); eye=np.eye(d,dtype=complex)
    return [(c*np.conj(v[i])*eye-1j*s*np.outer(eye[:,i],v.conj()))/np.sqrt(d) for i in range(d)]

def recovery(d,c,j,y):
    s=np.sqrt(1-c*c); D=np.eye(d,dtype=complex)*y
    D[j,j]=1
    phase=np.eye(d,dtype=complex); phase[j,j]=c+1j*s
    return [D@phase]+[np.sqrt(max(0,1-y*y))*matrix_unit(d,j,i)@phase for i in range(d) if i!=j]

def f_bath_direct(d,c,y):
    I=np.eye(d,dtype=complex)
    corrected=[]
    for j in range(d):
        corrected.extend(l@k for l in recovery(d,c,j,y) for k in branch(d,c,I[:,j]))
    return f_kraus(corrected,d)

def g(d,c,x):
    return ((d-2)*c*np.sqrt(x)+np.sqrt(1-c*c+2*c*(c+1)*x))**2

def corrected_pure_branch(A):
    # Polar feedback of the (possibly unnormalized) single Kraus operator.
    U,_,Vh=np.linalg.svd(A)
    return Vh.conj().T@U.conj().T@A

def f_sep_direct(d,c):
    I=np.eye(d,dtype=complex)
    F=np.exp(2j*np.pi*np.outer(np.arange(d),np.arange(d))/d)/np.sqrt(d)
    s=np.sqrt(1-c*c)
    corrected=[]
    for v in I.T:
        for u in F.T:
            A=(c*np.vdot(v,u.conj())*I-1j*s*np.outer(u.conj(),v.conj()))/np.sqrt(d)
            corrected.append(corrected_pure_branch(A))
    return f_kraus(corrected,d)

def joint_direct(d,c):
    # Bell basis on E,P described by matrices M, normalized Frobenius norm.
    I=np.eye(d,dtype=complex)
    X=np.roll(I,1,axis=0); Z=np.diag(np.exp(2j*np.pi*np.arange(d)/d))
    s=np.sqrt(1-c*c)
    corrected=[]
    for a in range(d):
        for b in range(d):
            M=np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b)/np.sqrt(d)
            A=(c*np.trace(M.conj().T)*I-1j*s*M.conj().T)/np.sqrt(d)
            corrected.append(corrected_pure_branch(A))
    return f_kraus(corrected,d)

if __name__=="__main__":
    rng=np.random.default_rng(2241)
    deterministic=0; random_checks=0; maxerr=0
    for d in range(2,9):
        cp=(np.sqrt(1+4*d)-1)/(2*d)
        for c in sorted(set(np.linspace(0,1,11).tolist()+[cp,1/(np.sqrt(d)+1)])):
            F,y=bath(d,c)
            Funit=(1+(d-1)*c)**2/d**2
            for actual,target in [(f_bath_direct(d,c,y),F),(f_bath_direct(d,c,1),Funit),
                                  (f_sep_direct(d,c),sep(d,c)),(joint_direct(d,c),1.)]:
                err=abs(actual-target); maxerr=max(maxerr,err); assert err<3e-12,(d,c,actual,target)
                deterministic+=1
            assert F>=Funit-1e-12 and sep(d,c)>=F-1e-12
            assert F>1/d-1e-12
            for _ in range(10):
                v=rng.normal(size=d)+1j*rng.normal(size=d); v/=np.linalg.norm(v)
                u=rng.normal(size=d)+1j*rng.normal(size=d); u/=np.linalg.norm(u)
                a=np.vdot(v,u.conj())
                A=c*a*np.eye(d)-1j*np.sqrt(1-c*c)*np.outer(u.conj(),v.conj())
                actual=np.linalg.svd(A,compute_uv=False).sum()**2
                assert abs(actual-g(d,c,abs(a)**2))<3e-12
                random_checks+=1
    print(f"PASS: {deterministic} direct fidelity checks, {random_checks} random product-effect trace-norm checks; max direct error {maxerr:.3g}")
