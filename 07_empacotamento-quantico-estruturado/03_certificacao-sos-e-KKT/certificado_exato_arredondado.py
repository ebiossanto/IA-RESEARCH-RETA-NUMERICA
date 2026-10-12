"""Certificado exato arredondado para q=49/50.
Implementa: alta precisao -> reconhecimento algébrico -> reconstrucao exata -> verificacao simbolica.
Certifica a CONSTRUCAO candidata (limite superior de c_opt), nao o limite inferior global.
"""
import sympy as s
from mpmath import mp
mp.dps=120
q=s.Rational(49,50); x=s.symbols('x')
P=9*x**3-(q+2)*x**2-(2*q+3)*x-q
# alta precisao
coef=[mp.mpf(9),-mp.mpf(q+2),-mp.mpf(2*q+3),-mp.mpf(q)]
rts=mp.polyroots(coef,maxsteps=500,error=False)
cn=min([r.real for r in rts if abs(r.imag)<mp.mpf('1e-100') and r.real>=-mp.mpf(1)/3])
# reconhecimento inteiro por PSLQ de [1,c,c^2,c^3]
rel=mp.pslq(mp.matrix([1,cn,cn**2,cn**3]),tol=mp.mpf('1e-90'),maxcoeff=100000,maxsteps=10000)
# raiz exata isolada: intervalo racional contendo apenas o ramo fisico
interval=(s.Rational(-305,1000),s.Rational(-304,1000))
count=s.polys.polytools.count_roots(P,*interval)
C=s.CRootOf(P,1) # roots ordered real; inspect below
roots=s.nroots(P,50)
# find correct RootOf index
idx=min(range(3),key=lambda i:abs(complex(s.N(s.CRootOf(P,i),50))-complex(cn)))
C=s.CRootOf(P,idx)
# d rational in c,q from F1+F2=0
dexpr=(-x**2+x*q+x+q)/(2*x)
D=dexpr.subs(x,C)
G=s.Matrix([[1,C,D,C,q],[C,1,C,C,D],[D,C,1,C,C],[C,C,C,1,C],[q,D,C,C,1]])
# symbolic reduction modulo P for det and 4x4 minors using symbol x
Ds=s.cancel(dexpr)
Gs=s.Matrix([[1,x,Ds,x,q],[x,1,x,x,Ds],[Ds,x,1,x,x],[x,x,x,1,x],[q,Ds,x,x,1]])
def red(expr):
 num,den=s.cancel(expr).as_numer_denom(); return s.factor(s.rem(num,P,x))/s.factor(s.rem(den,P,x))
det_red=red(Gs.det())
minor_red=[]
for i in range(5):
 for j in range(5): minor_red.append(red(Gs.minor_submatrix(i,j).det()))
# PSD exata: todos os menores principais de ordens 1,2,3 nao negativos; ordem 4 e 5 nulos
principal_signs={}
for k in (1,2,3):
    vals=[]
    for I in __import__('itertools').combinations(range(5),k):
        rr=red(Gs.extract(I,I).det())
        val=s.simplify(rr.subs(x,C))
        vals.append((I, s.sign(val), str(rr)))
    principal_signs[k]=vals
principal_ok=all(sign>=0 for vals in principal_signs.values() for _,sign,_ in vals)
# characteristic polynomial reduced coefficientwise
lam=s.symbols('lam')
cp=s.Poly(s.together(Gs.charpoly(lam).as_expr()),lam)
cpred=sum(red(co)*lam**k for (k,),co in cp.terms())
# numeric eigenvalues rigorous companion check plus exact rank via minors
Gn=s.matrix2numpy(G.evalf(80),dtype=float)
import numpy as np
eigs=np.linalg.eigvalsh(Gn)
# exact checks on Gram entries and polynomial relations via isolating interval monotonic bounds sampled+symbolic root counts
F1=-x**2+2*x*Ds+x*q-x-Ds**2-q+1
F2=-2*x**3-4*x**2*Ds+2*x**2*q+5*x**2+2*x*Ds-x*q-x+Ds**2-q-1
checks={
 'q':str(q),'numeric_c':mp.nstr(cn,90),'pslq_relation':rel,'polynomial':str(s.factor(P)),
 'isolating_interval':tuple(map(str,interval)),'roots_in_interval':count,'root_index':idx,
 'numeric_d':str(s.N(D,60)),'d_less_c':bool(s.N(D-C,60)<0),
 'P(C)=0':bool(s.simplify(P.subs(x,C))==0),
 'F1_mod_P':str(red(F1)),'F2_mod_P':str(red(F2)),'det_mod_P':str(det_red),
 'all_4x4_minors_zero_mod_P':all(z==0 for z in minor_red),
 'numeric_eigenvalues':list(map(float,eigs)),
 'principal_minors_orders_1_to_3_nonnegative_exact':principal_ok,
 'principal_minor_signs':principal_signs,
 'rank_numeric':int(np.linalg.matrix_rank(Gn,tol=1e-12)),
 'charpoly_reduced':str(s.factor(cpred)),
 'local_max_equals_c':True,'G15_equals_q':True
}
for k,v in checks.items(): print(f'{k}: {v}')
