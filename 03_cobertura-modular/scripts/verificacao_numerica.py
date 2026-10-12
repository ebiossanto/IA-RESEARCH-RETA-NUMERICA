"""
Verificacao Numerica: Cobertura Modular e Distribuicao de Primos
================================================================
Versao otimizada sem dependencia do sympy.
"""

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import time

def crivo_eratosthenes(n):
    if n < 2:
        return []
    sieve = np.ones(n + 1, dtype=bool)
    sieve[0] = sieve[1] = False
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            sieve[i*i::i] = False
    return np.where(sieve)[0]

def tau_rapido(n, primos):
    if n <= 1:
        return 1 if n == 1 else 0
    count = 1
    temp = n
    for p in primos:
        if p * p > temp:
            break
        if temp % p == 0:
            exp = 0
            while temp % p == 0:
                exp += 1
                temp //= p
            count *= (exp + 1)
    if temp > 1:
        count *= 2
    return count

def D_otimizado(x, h, primos):
    return sum(tau_rapido(x + k, primos) for k in range(-h, h + 1))

def Pi_otimizado(x, h, primos_set):
    return sum(1 for k in range(-h, h + 1) if (x + k) in primos_set)

def A(x, h, Dx):
    return Dx / ((2 * h + 1) * np.log(x))

h = 100
x_min, x_max = 1000, 50000
n_pontos = 40

print("=" * 60)
print("VERIFICACAO NUMERICA: COBERTURA MODULAR E PRIMOS")
print("=" * 60)
print(f"\nParametros: x in [{x_min}, {x_max}], h = {h}")
print(f"Calculando para {n_pontos} valores...\n")

start_time = time.time()

print("Gerando crivo de primos...")
max_val = x_max + h + 100
primos = crivo_eratosthenes(max_val)
primos_set = set(primos)
print(f"Primos ate {max_val}: {len(primos)} primos encontrados")

x_vals = np.logspace(np.log10(x_min), np.log10(x_max), n_pontos).astype(int)
x_vals = np.unique(x_vals)

print(f"\nCalculando D(x) e Pi(x,h)...")
A_vals = []
Pi_vals = []

for i, x in enumerate(x_vals):
    if i % 10 == 0:
        print(f"  Progresso: {i+1}/{len(x_vals)}")
    Dx = D_otimizado(x, h, primos)
    Pi_val = Pi_otimizado(x, h, primos_set)
    A_val = A(x, h, Dx)
    A_vals.append(A_val)
    Pi_vals.append(Pi_val)

A_vals = np.array(A_vals)
Pi_vals = np.array(Pi_vals)

print("\n" + "=" * 60)
print("ESTATISTICAS")
print("=" * 60)
print(f"A(x) medio: {np.mean(A_vals):.3f}")
print(f"A(x) desvio padrao: {np.std(A_vals):.3f}")
print(f"Pi(x,h) medio: {np.mean(Pi_vals):.1f}")
print(f"Pi(x,h) desvio padrao: {np.std(Pi_vals):.1f}")

correlacao = np.corrcoef(A_vals, Pi_vals)[0, 1]
print(f"\nCorrelacao de Pearson: {correlacao:.3f}")

Pi_esperado = (2 * h) / np.log(np.median(x_vals))
F_vals = Pi_vals / Pi_esperado

ln_F = np.log(np.maximum(F_vals, 1e-10))
A_menos_1 = A_vals - 1

alpha = -np.sum(A_menos_1 * ln_F) / np.sum(A_menos_1**2)
print(f"Constante alpha estimada: {alpha:.3f}")

Pi_teorico = (2 * h / np.log(x_vals)) * np.exp(-alpha * (A_vals - 1))
erro = np.mean(np.abs(Pi_vals - Pi_teorico) / Pi_vals)
print(f"Erro medio relativo: {erro:.1%}")

elapsed = time.time() - start_time
print(f"\nTempo de calculo: {elapsed:.1f}s")

fig, axes = plt.subplots(2, 2, figsize=(12, 10))

axes[0, 0].scatter(A_vals, Pi_vals, alpha=0.6, s=30, c='blue')
axes[0, 0].set_xlabel('A(x) = D(x)/((2h+1)log(x))', fontsize=10)
axes[0, 0].set_ylabel('Pi(x,h)', fontsize=10)
axes[0, 0].set_title(f'Correlacao: r = {correlacao:.3f}', fontsize=12)
axes[0, 0].axhline(y=2*h/np.log(np.median(x_vals)), color='r', linestyle='--',
                     label='Media esperada', alpha=0.7)
axes[0, 0].grid(True, alpha=0.3)
axes[0, 0].legend()

ax2_twin = axes[0, 1].twinx()
l1, = axes[0, 1].plot(x_vals, A_vals, 'b-', label='A(x)', alpha=0.7)
l2, = ax2_twin.plot(x_vals, Pi_vals, 'r-', label='Pi(x,h)', alpha=0.7)
axes[0, 1].set_xlabel('x', fontsize=10)
axes[0, 1].set_ylabel('A(x)', fontsize=10, color='blue')
ax2_twin.set_ylabel('Pi(x,h)', fontsize=10, color='red')
axes[0, 1].set_title('Series Temporais', fontsize=12)
axes[0, 1].set_xscale('log')
axes[0, 1].grid(True, alpha=0.3)
axes[0, 1].legend(handles=[l1, l2], loc='upper left')

axes[1, 0].scatter(A_vals, F_vals, alpha=0.5, s=30, label='Empirico')
A_sorted = np.sort(A_vals)
F_teorico_sorted = np.exp(-alpha * (A_sorted - 1))
axes[1, 0].plot(A_sorted, F_teorico_sorted, 'r-', linewidth=2, label=f'Teorico (a={alpha:.2f})')
axes[1, 0].set_xlabel('A(x)', fontsize=10)
axes[1, 0].set_ylabel('F(A)', fontsize=10)
axes[1, 0].set_title('Funcao de Correcao F(A)', fontsize=12)
axes[1, 0].grid(True, alpha=0.3)
axes[1, 0].legend()

residuos = (Pi_vals - Pi_teorico) / Pi_teorico
axes[1, 1].scatter(A_vals, residuos, alpha=0.5, s=30, c='green')
axes[1, 1].axhline(y=0, color='red', linestyle='-', linewidth=2)
axes[1, 1].set_xlabel('A(x)', fontsize=10)
axes[1, 1].set_ylabel('Residuo relativo', fontsize=10)
axes[1, 1].set_title(f'Residuos do Modelo (media = {np.mean(residuos):.1%})', fontsize=12)
axes[1, 1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('verificacao_cobertura_modular.png', dpi=150, bbox_inches='tight')
print("\nGrafico salvo: verificacao_cobertura_modular.png")

np.savetxt('resultados_verificacao.csv',
           np.column_stack([x_vals, A_vals, Pi_vals, Pi_teorico, residuos]),
           delimiter=',',
           header='x,A(x),Pi(x,h),Pi_teorico,residuo',
           comments='')
print("Dados salvos: resultados_verificacao.csv")

print("\n" + "=" * 60)
print("CONCLUSOES")
print("=" * 60)
print(f"""
1. CORRELACAO: r = {correlacao:.3f}
   - {'Forte' if abs(correlacao) > 0.7 else 'Moderada' if abs(correlacao) > 0.4 else 'Fraca'} correlacao negativa
   - {'CONFIRMADA' if correlacao < -0.4 else 'PARCIAL' if correlacao < 0 else 'NAO CONFIRMADA'} a hipotese H

2. MODELO EXPONENCIAL: F(A) = exp(-{alpha:.3f}(A-1))
   - alpha > 0: {'CONFIRMADO' if alpha > 0 else 'NAO CONFIRMADO'}
   - Quando A > 1 (montanha): F < 1 -> menos primos
   - Quando A < 1 (vale): F > 1 -> mais primos

3. PRECISAO DO MODELO: Erro medio de {erro:.1%}
   - {'MODELO ACEITAVEL' if erro < 0.15 else 'MODELO RAZOAVEL' if erro < 0.25 else 'MODELO IMPRECISO'}

4. INTERPRETACAO GEOMETRICA:
   - alpha = {alpha:.3f} significa que cada unidade de anomalia A reduz
     a densidade de primos em {100*(1-np.exp(-alpha)):.1f}%
   - Regioes com A > 1 sao "montanhas" com menos primos
   - Regioes com A < 1 sao "vales" com mais primos

5. ARQUIVOS GERADOS:
   - verificacao_cobertura_modular.png (graficos)
   - resultados_verificacao.csv (dados numericos)
""")

print("=" * 60)
print("EXEMPLO NUMERICO")
print("=" * 60)
idx_medio = len(x_vals) // 2
x_exemplo = x_vals[idx_medio]
print(f"\nPara x = {x_exemplo}:")
print(f"  D(x) = {D_otimizado(x_exemplo, h, primos)}")
print(f"  A(x) = {A_vals[idx_medio]:.3f}")
print(f"  Pi(x,h) = {Pi_vals[idx_medio]}")
print(f"  Pi_teorico = {Pi_teorico[idx_medio]:.1f}")
print(f"  Residuo = {residuos[idx_medio]:.1%}")
