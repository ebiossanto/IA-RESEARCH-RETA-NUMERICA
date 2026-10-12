# Empacotamento quântico local com separação global

## Estado rigoroso da pesquisa, certificação do problema de Gram e roteiro de continuidade

**Autor do desenvolvimento-base:** Euzebio Soares Dos Santos  
**Documento de continuidade:** 20 de setembro de 2026  
**Caso central:** cinco estados puros de qubit, alcance local `r = 3`, separação global positiva e representação de Bloch em `R^3`

---

## 0. Finalidade e regra de leitura

Este documento consolida o desenvolvimento matemático que permaneceu correto após a revisão crítica dos trabalhos anteriores. Ele foi escrito para cumprir quatro objetivos:

1. registrar todas as definições e convenções necessárias para reconstruir o problema;
2. separar claramente teoremas provados, resultados condicionais, evidências numéricas e conjecturas;
3. fornecer cálculos algébricos e códigos reproduzíveis;
4. indicar, com precisão, o que ainda precisa ser demonstrado para transformar a lei cúbica candidata em um teorema global.

A principal regra lógica deste texto é:

> Uma identidade verificada dentro de uma família simétrica não é automaticamente um limite global sobre todas as configurações assimétricas.

Por isso, cada resultado recebe um dos seguintes rótulos:

- **PROVADO GLOBALMENTE:** vale para toda configuração admissível;
- **PROVADO NA FAMÍLIA ESTRUTURADA:** depende da forma específica da matriz de Gram;
- **CERTIFICADO EXATAMENTE EM UMA INSTÂNCIA:** verificado em um corpo algébrico para um valor fixo do parâmetro;
- **EVIDÊNCIA NUMÉRICA:** resultado computacional que orienta a prova, mas não a substitui;
- **CONJECTURA:** afirmação ainda dependente de certificado global.

---

# Parte I. Origem do problema e redução local

## 1. Estados puros, distância de Fubini–Study e esfera de Bloch

Um estado puro em dimensão complexa `d` é um ponto do espaço projetivo complexo

```text
CP^(d-1).
```

A distância de Fubini–Study entre os estados representados por vetores unitários `|psi>` e `|phi>` é

```text
d_FS(psi,phi) = arccos |<psi|phi>|.
```

Para qubits, `d = 2`, cada estado puro corresponde a um vetor unitário de Bloch

```text
n in S^2 subset R^3,
```

e vale

```text
|<psi_i|psi_j>|^2 = (1 + n_i . n_j)/2,
```

logo

```text
d_FS(psi_i,psi_j) = (1/2) arccos(n_i . n_j).
```

Assim, maximizar a menor distância de Fubini–Study equivale a minimizar o maior produto interno de Bloch entre os pares restringidos.

## 2. Separação local de alcance `r`

Considere uma sequência de estados

```text
psi_1, ..., psi_N.
```

No modelo local, somente pares com

```text
0 < |i-j| <= r
```

são submetidos à separação local. Defina

```text
Lambda_(N,r,d)
  = sup min d_FS(psi_i,psi_j),
```

em que o mínimo é tomado sobre os pares `|i-j| <= r`.

Qualquer bloco de `r+1` índices consecutivos forma um clique completo na potência `P_N^r` do caminho. Portanto, o limite local contém um problema de código projetivo de `r+1` pontos.

Defina

```text
Delta_d(m)
  = sup_(psi_1,...,psi_m) min_(i<j) d_FS(psi_i,psi_j).
```

## 3. Teorema de periodicidade local

### Teorema 3.1 — valor local em supremo

Para o modelo com restrição apenas em pares de distância de índice no máximo `r`,

```text
Lambda_(N,r,d) = Delta_d(min{N,r+1})
```

no sentido de supremo.

### Demonstração

**Limite superior.** Se `N >= r+1`, qualquer bloco consecutivo de `r+1` estados contém todos os pares submetidos à restrição. Logo, seu valor não excede `Delta_d(r+1)`. Se `N < r+1`, todos os `N` estados formam o clique relevante e o limite é `Delta_d(N)`.

**Limite inferior.** Tome um código ótimo, ou arbitrariamente próximo do ótimo, com `r+1` estados:

```text
phi_1, ..., phi_(r+1).
```

Repita-o periodicamente:

```text
phi_1, ..., phi_(r+1), phi_1, ..., phi_(r+1), ...
```

Duas cópias do mesmo estado aparecem separadas por `r+1` posições, portanto nunca são relacionadas pela restrição `|i-j| <= r`. Se for necessário que todos os estados sejam globalmente distintos, perturbe finitamente as cópias. Pela continuidade da distância de Fubini–Study, o valor ótimo local é aproximado arbitrariamente bem.

### Consequência

O modelo puramente local não produz perda global no valor do supremo. A repetição periódica é a rota de fuga estrutural.

---

# Parte II. Introdução da separação global

## 4. Problema local-global

Para impedir a repetição periódica, introduza uma separação global mínima `eta_0 > 0` entre todos os estados:

```text
d_FS(psi_i,psi_j) >= eta_0,  para todo i != j.
```

No primeiro caso não trivial,

```text
N = 5, r = 3, d = 2.
```

A única aresta não local é `(1,5)`. As nove arestas locais são as arestas de

```text
K_5 - {15}.
```

Defina

```text
Lambda_(5,3,2)(eta_0)
```

como o máximo da menor distância de Fubini–Study nas nove arestas locais, sujeito à separação global.

Na esfera de Bloch, coloque

```text
eta = eta_0,
q = cos(2 eta).
```

A restrição global entre o primeiro e o quinto estados é

```text
n_1 . n_5 <= q.
```

Defina

```text
c_opt(q)
  = min max_(ij in E) n_i . n_j,
```

em que

```text
E = E(K_5) \ {15},
```

os vetores pertencem a `S^2`, e `n_1 . n_5 <= q`.

A relação com o problema quântico é

```text
Lambda_(5,3,2)(eta)
  = (1/2) arccos(c_opt(cos(2 eta))).
```

## 5. Existência do máximo

### Teorema 5.1 — compactação

Para `eta > 0`, se o conjunto admissível for não vazio, o máximo que define `Lambda_(5,3,2)(eta)` existe.

### Demonstração

O produto `(CP^1)^5` é compacto. As desigualdades de separação global definem um subconjunto fechado. A função mínimo das nove distâncias locais é contínua. Logo, o máximo é atingido.

Essa passagem de supremo para máximo é essencial: se o valor local tetraédrico fosse mantido, haveria uma configuração que o atingiria exatamente.

---

# Parte III. Obstrução global provada

## 6. Limite tetraédrico para quatro pontos

Para quatro vetores unitários `n_1,...,n_4` em `R^3`,

```text
0 <= ||n_1+n_2+n_3+n_4||^2
   = 4 + 2 sum_(1<=i<j<=4) n_i.n_j.
```

Se todos os seis produtos internos fossem menores que `-1/3`, o lado direito seria negativo. Portanto,

```text
max_(1<=i<j<=4) n_i.n_j >= -1/3.
```

A igualdade força

```text
n_i.n_j = -1/3,  i != j,
```

e

```text
n_1+n_2+n_3+n_4 = 0.
```

Essa é a configuração tetraédrica regular.

## 7. Obstrução imediata para o quinto estado

### Teorema 7.1 — perda estrita global

Para todo `eta > 0` factível,

```text
c_opt(cos(2 eta)) > -1/3,
```

ou, equivalentemente,

```text
Lambda_(5,3,2)(eta) < arccos(1/sqrt(3)).
```

### Demonstração

Suponha que `c_opt = -1/3`. Os quatro primeiros vetores devem formar um tetraedro regular. Logo,

```text
n_2+n_3+n_4 = -n_1.
```

Para que as arestas `(2,5)`, `(3,5)` e `(4,5)` também tenham produto interno no máximo `-1/3`, teríamos

```text
(n_2+n_3+n_4).n_5 <= -1.
```

Portanto,

```text
-n_1.n_5 <= -1,
```

isto é,

```text
n_1.n_5 >= 1.
```

Como ambos são unitários, `n_5=n_1`. Mas a separação global positiva exige

```text
n_1.n_5 <= cos(2 eta) < 1.
```

Contradição.

### Status

**PROVADO GLOBALMENTE.**

## 8. Déficit de extensibilidade

Defina

```text
alpha_2 = arccos(1/sqrt(3)),
```

```text
G_2(eta)
  = alpha_2 - Lambda_(5,3,2)(eta).
```

Está provado que

```text
G_2(eta) > 0  para eta > 0,
```

e, por construção perturbativa,

```text
lim_(eta->0+) G_2(eta) = 0.
```

A função exata ainda depende da certificação global descrita adiante.

---

# Parte IV. Formulação por matriz de Gram

## 9. Problema semialgébrico exato

A matriz de Gram é

```text
G_ij = n_i.n_j.
```

Toda configuração admissível satisfaz

```text
G >= 0,
diag(G) = 1,
rank(G) <= 3,
G_15 <= q,
G_ij <= c  para ij em E(K_5)\{15}.
```

Assim,

```text
c_opt(q)
  = min c
```

sujeito às condições acima.

A restrição `rank(G) <= 3` é não convexa. Para uma matriz `5 x 5`, ela equivale à anulação de todos os menores `4 x 4`, não apenas de `det(G)`.

## 10. Cuidado com simetrização

O grafo `K_5-{15}` é invariante por:

- troca dos extremos `1 <-> 5`;
- permutações dos três vértices intermediários `{2,3,4}`.

Em um SDP convexo sem restrição de posto, a média orbital de soluções factíveis permanece factível. Entretanto, a média de matrizes de posto no máximo três pode ter posto quatro ou cinco. Portanto:

> A simetria do grafo não prova, por si só, que existe um ótimo tridimensional na família simétrica.

Essa foi a principal lacuna identificada nos desenvolvimentos anteriores.

---

# Parte V. Família estruturada e lei cúbica candidata

## 11. Matriz estruturada

A família candidata é

```text
G(c,d,q) =
[[1, c, d, c, q],
 [c, 1, c, c, d],
 [d, c, 1, c, c],
 [c, c, c, 1, c],
 [q, d, c, c, 1]].
```

Há sete arestas locais no gargalo `c` e duas arestas locais inativas no valor `d <= c`.

## 12. Fatoração do determinante

O cálculo simbólico fornece

```text
det G = -F_1 F_2,
```

com

```text
F_1 = -c^2 + 2cd + cq - c - d^2 - q + 1,
```

```text
F_2 = -2c^3 - 4c^2d + 2c^2q + 5c^2
      + 2cd - cq - c + d^2 - q - 1.
```

No ramo de posto três observado na família, dois autovalores se anulam. Isso conduz à imposição simultânea

```text
F_1 = 0,
F_2 = 0.
```

A simples condição `det G=0` não seria suficiente para justificar essa simultaneidade.

## 13. Eliminação da variável `d`

O resultante em `d` é

```text
Res_d(F_1,F_2)
 = 4(q-c)(c-1)^2
   [-9c^3+(q+2)c^2+(2q+3)c+q].
```

Excluindo os ramos degenerados `c=q` e `c=1`, resta

```text
9c^3-(q+2)c^2-(2q+3)c-q = 0.
```

Defina `c_*(q)` como a raiz real admissível que satisfaz

```text
c_*(1) = -1/3
```

e permanece no lado `c >= -1/3`.

## 14. Fórmula para `d`

Somando `F_1` e `F_2` e fatorando, obtém-se

```text
F_1+F_2
 = 2(c-1)(-c^2-2cd+cq+c+q).
```

No ramo `c != 1`,

```text
d = (-c^2+cq+c+q)/(2c).
```

## 15. Resultado rigoroso dentro da família

### Teorema 15.1 — extremal algébrico condicionado

Se uma solução ótima pertence à família `G(c,d,q)`, é positiva semidefinida, tem posto no máximo três, satisfaz `d <= c` e está no ramo contínuo do tetraedro, então

```text
c = c_*(q),
```

onde `c_*(q)` satisfaz a cúbica acima.

### Status

**PROVADO NA FAMÍLIA ESTRUTURADA.**

Não está provado, em geral, que toda solução ótima possa ser reduzida a essa família.

---

# Parte VI. Expansão assintótica da candidata

## 16. Expansão de `c_*`

Com

```text
q = cos(2 eta)
  = 1-2 eta^2+O(eta^4),
```

escreva

```text
c_*(eta)
  = -1/3 + a eta + b eta^2 + O(eta^3).
```

Substituindo na cúbica e comparando coeficientes,

```text
a = sqrt(6)/9,
b = 5/36.
```

Logo,

```text
c_*(eta)
 = -1/3 + (sqrt(6)/9) eta
   + (5/36) eta^2 + O(eta^3).
```

## 17. Déficit candidato

Como

```text
Lambda_cand(eta)
 = (1/2) arccos(c_*(eta)),
```

segue

```text
Lambda_cand(eta)
 = arccos(1/sqrt(3))
   - (sqrt(3)/12) eta
   - (3sqrt(2)/64) eta^2
   + O(eta^3).
```

Portanto,

```text
G_2^cand(eta)
 = (sqrt(3)/12) eta
   + (3sqrt(2)/64) eta^2
   + O(eta^3).
```

### Status

**PROVADO PARA A FAMÍLIA CANDIDATA.**

A igualdade `G_2=G_2^cand` continua sendo a conjectura global.

---

# Parte VII. Limite inferior global semidefinido

## 18. Certificado PSD de primeira ordem

Escolha

```text
z=(t,1,1,1,t),  t>=0.
```

Como `G >= 0`,

```text
z^T G z >= 0.
```

Usando `G_15 <= q` e `G_ij <= c` nas nove arestas locais,

```text
z^T G z
 <= 2(1+q)t^2 + 3 + (12t+6)c.
```

Logo,

```text
c >= -[2(1+q)t^2+3]/(12t+6).
```

A melhor escolha é

```text
t_*(q)
 = (1/2)(sqrt((q+7)/(q+1))-1).
```

Defina

```text
L(q)
 = -[2(1+q)t_*^2+3]/(12t_*+6).
```

### Teorema 18.1 — faixa global certificada

```text
L(q) <= c_opt(q) <= c_*(q).
```

O lado esquerdo é um certificado global. O lado direito é fornecido pela construção candidata realizável.

### Expansão

Para `q=cos(2 eta)`,

```text
L(cos(2 eta))
 = -1/3 + eta^2/12 + O(eta^4).
```

Como `c_*(eta)` se eleva linearmente, esse certificado PSD básico não fecha a lacuna. Isso prova que a dimensão três precisa entrar de modo essencial em qualquer certificação exata da cúbica.

### Status

**PROVADO GLOBALMENTE.**

---

# Parte VIII. Certificação exata de uma instância primal

## 19. Instância `q=49/50`

Fixe

```text
q = 49/50.
```

A cúbica torna-se

```text
450c^3-149c^2-248c-49 = 0.
```

O cálculo com alta precisão fornece

```text
c ~= -0.30463462472278627052852109880361814417...
```

O PSLQ aplicado a `(1,c,c^2,c^3)` recupera exatamente

```text
49+248c+149c^2-450c^3 = 0.
```

A raiz relevante é isolada por

```text
-61/200 < c < -38/125.
```

Defina

```text
d = (-c^2+cq+c+q)/(2c).
```

## 20. Verificações simbólicas concluídas

No corpo algébrico `Q(c)`, foi verificado que:

1. `P(c)=0` exatamente;
2. `F_1=F_2=0` módulo `P`;
3. `det G=0`;
4. todos os 25 menores `4 x 4` são nulos;
5. todos os menores principais de ordens 1, 2 e 3 são não negativos, e há menores de ordem 3 positivos;
6. portanto, `G` é PSD e tem posto exatamente 3;
7. `d<c`;
8. `G_15=q`;
9. sete arestas locais são exatamente iguais a `c`.

### Conclusão certificada

```text
c_opt(49/50) <= c,
```

com `c` definido exatamente pela raiz isolada acima.

### Limitação

Esse é um **certificado primal exato** da construção. Ele não fornece a desigualdade dual

```text
c_opt(49/50) >= c.
```

Portanto, não prova ainda a igualdade global.

---

# Parte IX. Evidência KKT e grafo de contato

## 21. Formulação KKT

Introduzindo `c` como variável, as desigualdades são

```text
g_ij = n_i.n_j-c <= 0,  ij em E,
```

```text
h = n_1.n_5-q <= 0.
```

Em um ponto regular, existem multiplicadores

```text
lambda_ij >= 0,
mu >= 0,
rho_i em R,
```

satisfazendo

```text
sum_(ij em E) lambda_ij = 1,
```

```text
sum_(j:ij em E) lambda_ij n_j
 + mu 1_(i em {1,5}) n_(6-i)
 + 2rho_i n_i = 0,
```

```text
lambda_ij(n_i.n_j-c)=0,
```

```text
mu(n_1.n_5-q)=0.
```

## 22. Busca multistart

Foi removida a liberdade de rotação fixando `n_1` no polo norte e `n_5` no plano `xz`. Em quatro valores de `eta`, sessenta inicializações independentes recuperaram o mesmo menor valor e o mesmo tipo de grafo de contato:

| `eta` | raiz cúbica | melhor KKT | diferença aproximada |
|---:|---:|---:|---:|
| 0,05 | -0,3193725919859295 | -0,3193725919859517 | 2,2e-14 |
| 0,10 | -0,3046850640157680 | -0,3046850640157743 | 6,3e-15 |
| 0,20 | -0,2729863969095922 | -0,2729863969097061 | 1,1e-13 |
| 0,40 | -0,1990600389558340 | -0,1990600389559268 | 9,3e-14 |

O grafo ativo vencedor tinha sete arestas e era equivalente, pelas simetrias do problema, ao padrão da matriz estruturada.

### Status

**EVIDÊNCIA NUMÉRICA FORTE.**

Uma busca multistart não exclui estratos KKT singulares, componentes reais isoladas ou padrões não alcançados numericamente.

---

# Parte X. Relaxação momento-SOS tridimensional

## 23. Por que usar coordenadas

Há três formas naturais de incorporar a dimensão três:

1. impor todos os menores `4 x 4` da matriz de Gram;
2. parametrizar os vetores diretamente em `R^3`;
3. criar um limite de três pontos adaptado ao grafo.

A segunda opção é a mais direta. Se

```text
G=N^T N,
N em R^(3x5),
```

então `G>=0` e `rank(G)<=3` são automáticos. Isso evita equações determinantes de grau quatro nas entradas de Gram.

## 24. Fixação de gauge

Fixe

```text
n_1=(0,0,1),
```

```text
n_5=(u,0,v),
```

com

```text
u>=0,
u^2+v^2=1.
```

Os vetores `n_2,n_3,n_4` são variáveis em `R^3`, cada um com norma um.

A desigualdade excepcional é simplesmente

```text
v <= q.
```

O objetivo é minimizar `c`, sujeito a

```text
c-n_i.n_j >= 0
```

nas nove arestas locais.

## 25. Problema polinomial

As variáveis são:

- nove coordenadas dos três vetores intermediários;
- `u,v` para o quinto vetor;
- `c`.

Total: doze variáveis reais.

As igualdades são:

```text
||n_2||^2-1=0,
||n_3||^2-1=0,
||n_4||^2-1=0,
u^2+v^2-1=0.
```

As desigualdades principais são:

```text
c-n_i.n_j >= 0  nas nove arestas,
q-v >= 0,
u >= 0,
1-c >= 0,
1+c >= 0.
```

Podem ser adicionadas restrições redundantes de caixa

```text
1-x_k^2 >= 0
```

para reforçar a propriedade arquimediana da relaxação.

## 26. Hierarquia momento-SOS

Para ordem `k`, constrói-se uma matriz de momentos `M_k(y)` positiva semidefinida. Para cada desigualdade `g>=0`, constrói-se uma matriz localizante apropriada. As igualdades geram restrições lineares sobre os momentos.

Cada ordem fornece um limite inferior

```text
underline_c_k <= c_opt(q).
```

A sequência é monotônica não decrescente. Se, em alguma ordem,

```text
underline_c_k = c_*(q)
```

e houver condição de planura da matriz de momentos, a relaxação resolve globalmente o problema dessa instância.

## 27. Script Julia preparado

O arquivo

```text
relaxacao_momentos_sos_K5menosAresta.jl
```

implementa a instância `q=49/50` usando TSSOS, DynamicPolynomials, JuMP e COSMO. Ele:

1. constrói as variáveis e o gauge;
2. adiciona as nove desigualdades locais;
3. adiciona as quatro equações de esfera;
4. executa ordem inicial 2;
5. tenta refinamentos de ordens superiores;
6. preserva matrizes de momentos e Gram para arredondamento;
7. compara o limite com a cúbica candidata.

### Estado de execução

O script foi preparado conforme a interface documentada, mas não foi executado no ambiente desta pesquisa porque Julia e os pacotes SDP não estavam instalados. Isso deve ser registrado como limitação operacional, não como resultado matemático.

---

# Parte XI. Como obter o certificado dual exato

## 28. Meta exata para `q=49/50`

Queremos provar

```text
c_opt(49/50) >= c_*,
```

onde `c_*` é a raiz isolada de

```text
450c^3-149c^2-248c-49=0.
```

Equivale a provar a inviabilidade de

```text
c < c_*
```

sob as equações e desigualdades do problema polinomial.

## 29. Forma Positivstellensatz desejada

Uma forma ideal de certificado é uma identidade

```text
c-c_*
 = sigma_0
 + sum_e sigma_e (c-n_i.n_j)
 + sigma_15 (q-n_1.n_5)
 + sigma_u u
 + sum_k tau_k (||n_k||^2-1),
```

em que:

- cada `sigma` é soma de quadrados no corpo `Q(c_*)`;
- os `tau_k` são polinômios livres;
- os graus respeitam a ordem da relaxação.

No conjunto admissível, o lado direito é não negativo, provando `c>=c_*`.

## 30. Procedimento de arredondamento exato

Após resolver numericamente o SDP com alta precisão:

1. **Localizar a face ótima.** Calcular os autovetores associados aos autovalores numericamente nulos das matrizes primal e dual.
2. **Reduzir o núcleo.** Colocar os vetores de núcleo em forma escalonada reduzida.
3. **Reconhecer o campo.** Usar PSLQ/LLL para identificar elementos de `Q(c_*)`.
4. **Construir transformação de base.** Separar exatamente o núcleo e a parte positiva definida.
5. **Arredondar as variáveis.** Projetar as aproximações sobre as restrições lineares exatas no campo algébrico.
6. **Verificar PSD.** Usar decomposição `LDL^T`, menores principais, ou aritmética intervalar rigorosa.
7. **Reconstruir a identidade SOS.** Expandir ambos os lados e verificar igualdade coeficiente a coeficiente.
8. **Verificar o valor objetivo.** Confirmar exatamente que o dual fornece `c_*`.

Somente após essas etapas a igualdade

```text
c_opt(49/50)=c_*
```

estará provada para a instância.

## 31. Extensão paramétrica

Uma prova para todo intervalo de `q` exige mais que certificados em pontos isolados. Há três possibilidades:

1. interpolar multiplicadores como funções racionais de `q` e `c_*(q)`;
2. provar positividade desses multiplicadores por sequências de Sturm;
3. subdividir o intervalo de `q` em células algébricas nas quais o mesmo padrão de certificado é válido.

É possível que o grafo de contato ótimo mude fora de um intervalo próximo de `q=1`. Portanto, qualquer teorema paramétrico deve declarar explicitamente seu domínio.

---

# Parte XII. Código reprodutível essencial

## 32. Verificação simbólica da cúbica

```python
import sympy as sp

c, d, q = sp.symbols("c d q")

G = sp.Matrix([
    [1,c,d,c,q],
    [c,1,c,c,d],
    [d,c,1,c,c],
    [c,c,c,1,c],
    [q,d,c,c,1],
])

F1 = -c**2 + 2*c*d + c*q - c - d**2 - q + 1
F2 = (-2*c**3 - 4*c**2*d + 2*c**2*q + 5*c**2
      + 2*c*d - c*q - c + d**2 - q - 1)

print(sp.factor(G.det()))
print(sp.factor(sp.resultant(F1, F2, d)))

minors4 = [
    sp.factor(G.minor_submatrix(i,j).det())
    for i in range(5) for j in range(5)
]
print("mdc dos menores 4x4:", sp.factor(sp.gcd_list(minors4)))
```

Resultado esperado:

```text
det G = -F1 F2,
```

```text
Res_d(F1,F2)
 = 4(q-c)(c-1)^2
   (-9c^3+(q+2)c^2+(2q+3)c+q),
```

```text
mdc dos menores 4x4 = 1.
```

O último resultado confirma que a condição de posto três não se reduz a um único fator comum de todos os menores.

## 33. Verificação da expansão

```python
import sympy as sp

eta = sp.symbols("eta", positive=True)
a, b, c3 = sp.symbols("a b c3")
q = sp.cos(2*eta)
c = -sp.Rational(1,3) + a*eta + b*eta**2 + c3*eta**3

P = 9*c**3 - (q+2)*c**2 - (2*q+3)*c - q
S = sp.series(P, eta, 0, 5).removeO().expand()

print(sp.factor(S.coeff(eta,2)))
print(sp.factor(S.coeff(eta,3)))
```

O ramo físico corresponde a

```text
a=sqrt(6)/9,
b=5/36.
```

## 34. Verificador exato da instância

O script `certificado_exato_arredondado.py` deve:

1. calcular `c` com alta precisão;
2. recuperar o polinômio por PSLQ;
3. isolar a raiz por intervalo racional;
4. definir `d` no campo algébrico;
5. reduzir determinantes e menores módulo do polinômio;
6. verificar os sinais dos menores principais;
7. imprimir todos os testes.

O princípio é que a aproximação numérica serve apenas para identificar o objeto. A conclusão final surge de cálculos exatos.

---

# Parte XIII. Tabela do estado lógico

| Afirmação | Estado |
|---|---|
| O modelo puramente local é extensível periodicamente em supremo | **Provado globalmente** |
| A separação global positiva torna o ótimo um máximo | **Provado globalmente** |
| `c_opt(q)>-1/3` para `q<1` factível | **Provado globalmente** |
| `G_2(eta)>0` para `eta>0` | **Provado globalmente** |
| `L(q)<=c_opt(q)` | **Provado globalmente** |
| A família estruturada produz a cúbica | **Provado na família** |
| A expansão linear `sqrt(3)/12` vale para o déficit candidato | **Provado na família** |
| Existe configuração algébrica exata para `q=49/50` | **Certificado exatamente** |
| O ótimo KKT numérico coincide com a cúbica nos valores testados | **Evidência numérica** |
| Todo ótimo global tem sete contatos | **Não provado** |
| Toda solução ótima reduz-se à matriz estruturada | **Não provado** |
| `c_opt(q)=c_*(q)` | **Conjectura** |
| `G_2(eta)=G_2^cand(eta)` | **Conjectura** |

---

# Parte XIV. Próximos passos em ordem recomendada

## 35. Etapa A — executar a relaxação em `q=49/50`

1. instalar Julia;
2. instalar TSSOS, DynamicPolynomials, JuMP e COSMO ou outro solver compatível;
3. executar ordens 2, 3 e 4;
4. registrar o limite inferior de cada ordem;
5. comparar com a raiz cúbica exata;
6. verificar a condição de planura das matrizes de momentos.

## 36. Etapa B — arredondar o certificado dual

Se a relaxação for numericamente exata:

1. salvar matrizes primal e dual com alta precisão;
2. identificar os núcleos;
3. reconhecer o campo `Q(c_*)`;
4. reduzir o SDP à face ótima;
5. arredondar os blocos PSD;
6. reconstruir a identidade Positivstellensatz;
7. desenvolver um verificador independente.

## 37. Etapa C — testar robustez

Repetir para valores racionais de `q`, por exemplo:

```text
q=99/100,
q=49/50,
q=19/20,
q=9/10.
```

Em cada caso:

- calcular a raiz cúbica admissível;
- executar a mesma ordem SOS;
- observar se o padrão do núcleo permanece;
- buscar uma fórmula paramétrica para os multiplicadores.

## 38. Etapa D — prova paramétrica ou delimitação do intervalo

Se o mesmo certificado persistir:

1. representar coeficientes no campo `Q(q,c)` com `P(c,q)=0`;
2. interpolar as entradas duais;
3. verificar a identidade simbolicamente;
4. provar PSD e sinais no intervalo por Sturm;
5. declarar o maior intervalo de `q` coberto.

Se o padrão mudar, identificar o ponto algébrico de transição e dividir a teoria em regimes.

---

# Parte XV. Critérios de rigor para versões futuras

## 39. O que pode ser chamado de teorema

Uma afirmação global só deve ser chamada de teorema se houver:

- demonstração analítica completa; ou
- certificado computacional exato acompanhado de verificador independente.

Os dados numéricos devem ser usados para descoberta e reconstrução, nunca como etapa final da prova.

## 40. O que deve permanecer como conjectura

Até a obtenção do dual exato, devem permanecer como conjecturas:

```text
c_opt(q)=c_*(q),
```

```text
G_2(eta)
 = (sqrt(3)/12)eta
   + (3sqrt(2)/64)eta^2
   + O(eta^3),
```

como afirmações sobre o ótimo global.

## 41. Reprodutibilidade mínima

Toda divulgação deve incluir:

1. definição exata do problema;
2. domínio do parâmetro `q`;
3. polinômio mínimo e intervalo isolante da raiz;
4. matrizes exatas do certificado;
5. código de verificação;
6. saída do verificador;
7. versão dos programas utilizados;
8. distinção explícita entre cálculo exploratório e prova.

---

# Parte XVI. Referências e recursos técnicos

1. Cohn, H.; de Laat, D.; Leijenhorst, N. *Optimality of spherical codes via exact semidefinite programming bounds*. arXiv:2403.16874, 2024.  
   https://arxiv.org/abs/2403.16874

2. Bachoc, C.; Vallentin, F. *Semidefinite programming, multivariate orthogonal polynomials, and codes in spherical caps*. European Journal of Combinatorics 30 (2009), 625–637.  
   https://doi.org/10.1016/j.ejc.2008.07.017

3. Naldi, S. *Solving rank-constrained semidefinite programs in exact arithmetic*.  
   https://arxiv.org/abs/1602.00431

4. Kaltofen, E. L.; Li, B.; Yang, Z.; Zhi, L. *Exact certification in global polynomial optimization via sums-of-squares of rational functions with rational coefficients*. Journal of Symbolic Computation 47 (2012), 1–15.

5. ClusteredLowRankSolver.jl, solver SDP de alta precisão e rotina de arredondamento exato.  
   https://github.com/nanleij/ClusteredLowRankSolver.jl

6. TSSOS, hierarquia momento-SOS estruturada para otimização polinomial.  
   https://github.com/wangjie212/TSSOS

7. SumOfSquares.jl, modelagem de problemas SOS em Julia.  
   https://github.com/jump-dev/SumOfSquares.jl

8. Cohn, H.; Jiao, Y.; Kumar, A.; Torquato, S. *Rigidity of spherical codes*. Geometry & Topology 15 (2011), 2235–2273.  
   https://arxiv.org/abs/1102.5060

---

# Conclusão geral

O desenvolvimento chegou a um objeto matemático preciso:

```text
c_opt(q)
 = min max_(ij em E(K_5)\{15}) n_i.n_j,
```

para cinco vetores unitários em `R^3` e `n_1.n_5<=q`.

A obstrução qualitativa está provada: qualquer separação global positiva causa perda estrita em relação ao tetraedro. Uma família estruturada de posto três produz uma lei cúbica exata e uma perda linear candidata. Há um limite inferior global semidefinido e uma configuração algébrica primal certificada exatamente em `q=49/50`. A busca KKT recupera repetidamente o mesmo grafo de sete contatos.

O gargalo restante é agora inteiramente explícito:

> construir e arredondar um certificado dual tridimensional que prove `c_opt(q)>=c_*(q)`.

A relaxação momento-SOS em coordenadas de `R^3` já foi formulada para essa finalidade. A próxima etapa da pesquisa deve concentrar-se na execução dessa relaxação, na detecção de planura e na reconstrução exata do certificado Positivstellensatz.
