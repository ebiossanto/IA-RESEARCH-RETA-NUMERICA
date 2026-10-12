"""Auditoria reprodutivel do problema de Gram K5 menos uma aresta.
Nao e uma prova global por si so. Produz: ramo cubico, certificado SDP universal,
e busca numerica multistart em coordenadas esfericas.
"""
import numpy as np
import sympy as sp
from scipy.optimize import differential_evolution


def cubic_branch(q):
    roots=np.roots([9.,-(q+2.),-(2*q+3.),-q])
    real=sorted(r.real for r in roots if abs(r.imag)<1e-9 and r.real>=-1/3-1e-9 and r.real<1)
    return real[0]

def sdp_lower(q):
    t=.5*(np.sqrt((q+7)/(q+1))-1)
    R=(2*(1+q)*t*t+3)/(12*t+6)
    return -R,t

def v(th,ph):
    return np.array([np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)])

def vectors(x):
    # n1 polo norte; n5 no plano xz; n2,n3,n4 livres
    out=[np.array([0.,0.,1.])]
    out += [v(x[2*k],x[2*k+1]) for k in range(3)]
    out += [v(x[6],0.)]
    return out

def local_products(V):
    return np.array([V[i]@V[j] for i in range(5) for j in range(i+1,5) if (i,j)!=(0,4)])

def numeric_search(eta,seed=1):
    q=np.cos(2*eta); h=2*eta
    # p-norma suave superior do max; refinamento global heuristico
    def obj(x):
        a=local_products(vectors(x)); tau=500.; m=a.max()
        soft=m+np.log(np.exp(tau*(a-m)).sum())/tau
        violation=max(0.,vectors(x)[0]@vectors(x)[4]-q)
        return soft+1e5*violation**2
    bounds=[(0,np.pi),(0,2*np.pi)]*3+[(h,np.pi)]
    r=differential_evolution(obj,bounds,seed=seed,popsize=30,maxiter=1800,tol=1e-10,polish=True)
    V=vectors(r.x); a=local_products(V); return a.max(),V[0]@V[4],a

if __name__=='__main__':
    c,d,q=sp.symbols('c d q')
    G=sp.Matrix([[1,c,d,c,q],[c,1,c,c,d],[d,c,1,c,c],[c,c,c,1,c],[q,d,c,c,1]])
    F1=-c**2+2*c*d+c*q-c-d**2-q+1
    F2=-2*c**3-4*c**2*d+2*c**2*q+5*c**2+2*c*d-c*q-c+d**2-q-1
    print('det=',sp.factor(G.det()))
    print('resultante=',sp.factor(sp.resultant(F1,F2,d)))
    print('gcd menores 4x4=',sp.factor(sp.gcd_list([G.minor_submatrix(i,j).det() for i in range(5) for j in range(5)])))
    for eta in [.02,.05,.1,.2,.4]:
        qv=np.cos(2*eta); cc=cubic_branch(qv); lo,t=sdp_lower(qv)
        num,a15,vals=numeric_search(eta,seed=7)
        print(f'eta={eta:.3f}  SDP_lower={lo:.9f}  cubic={cc:.9f}  numeric={num:.9f}  G15={a15:.9f}  t={t:.6f}')
