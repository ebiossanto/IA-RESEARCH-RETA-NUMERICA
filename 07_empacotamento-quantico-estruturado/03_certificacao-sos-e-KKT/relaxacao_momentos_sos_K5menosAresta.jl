# Relaxacao momento-SOS para c_opt(q), com dimensao 3 incorporada por coordenadas.
# Instancia padrao: q = 49/50. Requer Julia + TSSOS + DynamicPolynomials + COSMO ou SCS.
# A ordem k fornece limite INFERIOR certificado numericamente para c_opt(q).
# Se opt coincidir com a raiz cubica e data.flag == 0, tente arredondar o dual exatamente.

using DynamicPolynomials
using TSSOS
using JuMP
using COSMO
using Printf

const q = 49//50
const ordem_inicial = 2
const ordem_maxima = 4

# Gauge: n1=(0,0,1), n5=(u,0,v), u>=0, u^2+v^2=1.
# n2,n3,n4 sao vetores livres em R3. c e o gargalo.
@polyvar a[1:3,1:3] u v c
vars = [vec(a); u; v; c]

n1 = [0, 0, 1]
n2 = [a[1,1], a[1,2], a[1,3]]
n3 = [a[2,1], a[2,2], a[2,3]]
n4 = [a[3,1], a[3,2], a[3,3]]
n5 = [u, 0, v]
N = [n1,n2,n3,n4,n5]
dotpol(x,y) = sum(x[k]*y[k] for k=1:3)

# E(K5) sem a aresta (1,5)
E = [(i,j) for i=1:5 for j=i+1:5 if (i,j)!=(1,5)]

# Desigualdades g>=0. Incluimos redundancias de caixa para robustez/arquimedianidade.
inequalities = Any[]
push!(inequalities, 1-c)
push!(inequalities, 1+c)
push!(inequalities, u)
push!(inequalities, q-v)                 # n1.n5=v <= q
for (i,j) in E
    push!(inequalities, c-dotpol(N[i],N[j]))
end
for z in vars[1:end-1]
    push!(inequalities, 1-z^2)
end

# Igualdades h=0 devem ficar no fim de pop; numeq informa quantas sao.
equalities = Any[
    sum(n2[k]^2 for k=1:3)-1,
    sum(n3[k]^2 for k=1:3)-1,
    sum(n4[k]^2 for k=1:3)-1,
    u^2+v^2-1,
]

pop = [c; inequalities; equalities]
model = Model(optimizer_with_attributes(COSMO.Optimizer,
    "eps_abs" => 1e-9, "eps_rel" => 1e-9, "max_iter" => 500000))

println("q = ", q, ", variaveis = ", length(vars), ", desigualdades = ", length(inequalities), ", igualdades = ", length(equalities))

opt, sol, data = cs_tssos(pop, vars, ordem_inicial,
    numeq=length(equalities), TS="MD", eqTS="MD", MomentOne=true,
    Gram=true, solution=true, QUIET=false, model=model)

@printf("ordem %d: limite inferior SOS = %.16g; flag = %s\n", ordem_inicial, opt, string(data.flag))

for ord in ordem_inicial+1:ordem_maxima
    global opt, sol, data = cs_tssos(data, TS="block", solution=true)
    @printf("refinamento %d: limite inferior SOS = %.16g; flag = %s\n", ord, opt, string(data.flag))
end

# Raiz cubica candidata apenas para comparacao numerica.
# 450 c^3 -149 c^2 -248 c -49 = 0 na instancia q=49/50.
function cubica(x)
    450*x^3 - 149*x^2 - 248*x - 49
end
println("solucao aproximada extraida = ", sol)
println("residuo cubico no limite SOS = ", cubica(opt))

# data.GramMat e data.moment devem ser preservados para a etapa de arredondamento exato.
open("saida_relaxacao_sos.txt","w") do io
    println(io,"q=",q)
    println(io,"lower_bound=",opt)
    println(io,"flag=",data.flag)
    println(io,"solution=",sol)
    println(io,"cubic_residual=",cubica(opt))
end
