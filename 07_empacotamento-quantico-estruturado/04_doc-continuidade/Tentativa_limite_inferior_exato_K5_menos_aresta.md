# Tentativa de fechamento do limite inferior exato

## Problema `K_5-{15}` em dimensão três

**Objetivo:** provar, ou refutar, a igualdade

```text
c_opt(q) = c_*(q),
```

em que `c_*(q)` é o ramo admissível da cúbica

```text
P(c,q) = 9c^3-(q+2)c^2-(2q+3)c-q = 0,
```

com `c_*(1)=-1/3`.

**Conclusão honesta desta etapa:** não foi encontrado um certificado global exato que prove `c_opt(q)>=c_*(q)`. Foram obtidas reduções adicionais, uma formulação geométrica de menor dimensão, condições necessárias explícitas, um programa de certificação exato e uma identificação mais precisa do gargalo. A igualdade continua sendo conjectural.

---

# 1. Estado lógico inicial

O problema é

```text
c_opt(q)
  = min max_(ij in E(K_5)\{15}) n_i.n_j,
```

sujeito a

```text
n_i in S^2,
n_1.n_5 <= q.
```

Já estão rigorosamente estabelecidos:

```text
L(q) <= c_opt(q) <= c_*(q).
```

O limite superior vem de uma configuração explícita de posto três. O limite inferior `L(q)` vem da positividade da matriz de Gram, mas não usa plenamente a dimensão três.

Para provar a igualdade, basta estabelecer

```text
c_opt(q) >= c_*(q).
```

Equivalentemente, é necessário provar que o sistema

```text
n_i in S^2,
n_1.n_5 <= q,
n_i.n_j < c_*(q) para ij in E(K_5)\{15}
```

é vazio.

---

# 2. Redução geométrica por fixação dos extremos

## 2.1 Fixação por rotação

Fixe

```text
s = n_1.n_5 <= q.
```

Após uma rotação global, escreva

```text
n_1 = cos(alpha)e + sin(alpha)f,
n_5 = cos(alpha)e - sin(alpha)f,
```

onde `e,f` são ortonormais e

```text
s = cos(2alpha).
```

Complete com um vetor unitário `g` ortogonal a `e,f`.

Para cada ponto intermediário `x=n_i`, `i=2,3,4`, escreva

```text
x = u e + v f + w g,
u^2+v^2+w^2=1.
```

As duas restrições envolvendo os extremos são

```text
cos(alpha)u + sin(alpha)v <= c,
cos(alpha)u - sin(alpha)v <= c.
```

Elas equivalem a

```text
cos(alpha)u + sin(alpha)|v| <= c.
```

Logo, para extremos fixos, o problema se reduz a posicionar três pontos unitários em uma lente esférica definida por essa desigualdade, com produtos internos mútuos no máximo `c`.

## 2.2 Formulação equivalente reduzida

Defina

```text
a = cos(alpha) = sqrt((1+s)/2),
b = sin(alpha) = sqrt((1-s)/2).
```

Então a factibilidade é equivalente à existência de três triplas `(u_i,v_i,w_i)` tais que

```text
u_i^2+v_i^2+w_i^2=1,
a u_i + b |v_i| <= c,
u_i u_j + v_i v_j + w_i w_j <= c.
```

para `2<=i<j<=4`.

Essa redução é exata. Ela mostra que o núcleo geométrico é um problema de três pontos numa lente esférica bilateral.

### Utilidade

A redução elimina seis coordenadas redundantes e explicita onde uma eventual prova deve agir: não basta controlar a soma dos três pontos; é preciso controlar simultaneamente suas componentes no eixo bissector, no eixo antissimétrico e na direção transversal.

---

# 3. Por que o argumento pela soma é insuficiente

Defina

```text
Y = n_2+n_3+n_4.
```

Das três desigualdades mútuas,

```text
||Y||^2 <= 3+6c.
```

Das seis desigualdades entre extremos e pontos intermediários,

```text
(n_1+n_5).Y <= 6c.
```

Como

```text
||n_1+n_5||^2 = 2(1+s) <= 2(1+q),
```

Cauchy-Schwarz produz apenas uma desigualdade quadrática. A otimização correspondente recupera o limite PSD `L(q)`, que tem expansão

```text
L(cos(2eta)) = -1/3 + eta^2/12 + O(eta^4).
```

Já a candidata satisfaz

```text
c_*(eta) = -1/3 + (sqrt(6)/9)eta + O(eta^2).
```

Portanto, qualquer prova que use somente `Y` perde a informação responsável pelo termo linear. Essa rota não pode, sem informação adicional, produzir a cúbica.

---

# 4. Papel indispensável da dimensão três

Na formulação de Gram,

```text
G >= 0,
diag(G)=1,
rank(G)<=3.
```

A relaxação sem posto admite matrizes em dimensão quatro ou cinco. O limite `L(q)` é compatível com essa relaxação maior.

Para uma matriz `5x5`,

```text
rank(G)<=3
```

é equivalente à anulação de todos os menores `4x4`.

Não é equivalente a `det(G)=0`.

Na família estruturada, o máximo divisor comum dos 25 menores `4x4` é `1`. Assim, não existe um único fator polinomial comum que substitua o sistema determinantal inteiro.

### Consequência

Um certificado exato deve usar pelo menos uma das seguintes estruturas:

1. coordenadas explícitas em `R^3`;
2. todos os menores determinantes relevantes;
3. uma relaxação de momentos que codifique as equações de esfera em três coordenadas;
4. uma classificação global dos estratos KKT.

---

# 5. Análise do padrão candidato

A matriz candidata é

```text
G(c,d,q) =
[[1,c,d,c,q],
 [c,1,c,c,d],
 [d,c,1,c,c],
 [c,c,c,1,c],
 [q,d,c,c,1]].
```

No ramo físico,

```text
d = (-c^2+cq+c+q)/(2c),
```

com

```text
P(c,q)=0.
```

A matriz tem:

- sete arestas locais ativas no valor `c`;
- duas arestas locais inativas no valor `d<c`;
- aresta excepcional saturada em `q`;
- dois autovalores nulos;
- posto três.

Para `q=49/50`, a raiz candidata é a raiz isolada de

```text
450c^3-149c^2-248c-49=0
```

no intervalo

```text
-61/200 < c < -38/125.
```

A existência dessa configuração foi certificada exatamente. Isso prova somente

```text
c_opt(49/50) <= c_*.
```

---

# 6. O que seria um certificado SOS suficiente

Na parametrização tridimensional, fixe

```text
n_1=(0,0,1),
n_5=(u,0,v),
u>=0,
u^2+v^2=1.
```

Escreva `n_2,n_3,n_4` com três coordenadas livres e imponha suas equações de esfera.

Para `q=49/50`, um certificado suficiente seria uma identidade no corpo `Q(c_*)`:

```text
c-c_*
 = sigma_0
 + sigma_u u
 + sigma_15(q-v)
 + sum_(ij in E) sigma_ij(c-n_i.n_j)
 + sum_(k=2)^4 tau_k(||n_k||^2-1)
 + tau_5(u^2+v^2-1),
```

em que cada `sigma` é soma de quadrados.

No conjunto admissível, o lado direito é não negativo. Logo,

```text
c>=c_*.
```

Uma identidade desse tipo concluiria a prova para a instância.

## 6.1 Grau mínimo desconhecido

Não foi possível determinar, sem executar uma hierarquia SDP, a menor ordem em que tal certificado existe. A busca deve começar nas ordens 2 e 3 e aumentar progressivamente.

## 6.2 Corpo de coeficientes

Como `c_*` tem grau três sobre `Q`, o certificado provavelmente vive em

```text
Q(c_*).
```

Arredondar coeficientes diretamente para racionais pode falhar mesmo quando existe um certificado algébrico simples.

---

# 7. Relaxação momento-SOS preparada

Foi formulado o problema polinomial em doze variáveis:

- nove coordenadas de `n_2,n_3,n_4`;
- `u,v` para `n_5`;
- o gargalo `c`.

As quatro igualdades são

```text
||n_2||^2=1,
||n_3||^2=1,
||n_4||^2=1,
u^2+v^2=1.
```

As desigualdades principais são

```text
c-n_i.n_j >= 0,
q-v >= 0,
u >= 0,
-1 <= c <= 1.
```

Foram incluídas caixas redundantes para reforçar a compactação algébrica.

O script Julia preparado usa TSSOS e exploração de esparsidade. Ele deve produzir limites inferiores

```text
underline_c_2 <= underline_c_3 <= ... <= c_opt(q).
```

Se alguma ordem retornar

```text
underline_c_k = c_*
```

com planura, o dual poderá ser arredondado para uma identidade exata.

### Limitação operacional

O ambiente utilizado nesta tentativa não possuía Julia/TSSOS nem um solucionador SDP adequado. Uma tentativa de disponibilizar `cvxpy` também não foi concluída. Portanto, a relaxação não foi numericamente executada aqui.

---

# 8. Tentativa KKT

As condições KKT para o problema com variável `c` são

```text
sum lambda_ij = 1,
lambda_ij >= 0,
mu >= 0,
```

```text
sum_(j:ij in E) lambda_ij n_j
 + mu 1_(i in {1,5}) n_(6-i)
 + 2rho_i n_i = 0,
```

```text
lambda_ij(n_i.n_j-c)=0,
mu(n_1.n_5-q)=0.
```

A busca multistart recuperou, para todos os parâmetros testados, o padrão de sete contatos e o valor cúbico até erro numérico próximo de `10^-13` ou menor.

Isso estabelece:

> Entre os pontos regulares alcançados numericamente, o padrão estruturado é o melhor encontrado.

Não estabelece:

> Todos os pontos globais, inclusive estratos singulares, pertencem a esse padrão.

Para transformar KKT em prova seria necessário:

1. classificar os grafos ativos sob o grupo `S_3 x C_2`;
2. escrever o ideal KKT de cada órbita;
3. saturar pelos multiplicadores exigidos como positivos;
4. tratar separadamente falhas de LICQ;
5. isolar todas as soluções reais;
6. comparar exatamente seus valores algébricos.

Essa enumeração não foi completada.

---

# 9. Possível rota geométrica por grafos de contato

Para cinco pontos em `S^2`, configurações localmente rígidas costumam ser estudadas por seus grafos de contato. Contudo, neste problema a aresta `(1,5)` possui uma função diferente das demais: ela é uma restrição externa e não faz parte do objetivo.

O padrão candidato tem oito restrições saturadas se incluirmos a aresta excepcional:

- sete contatos locais;
- uma restrição global ativa.

Após remover as três rotações, cinco pontos na esfera possuem sete graus de liberdade. A presença de oito igualdades sugere uma configuração sobre-determinada com uma dependência algébrica, compatível com o aparecimento da cúbica.

Esse argumento é apenas contagem de graus de liberdade. Ele não prova que todo ótimo deve ser rígido ou ter sete contatos locais.

Para torná-lo rigoroso seria preciso provar um lema de estresse positivo ou de bloqueio infinitesimal adaptado à aresta excepcional.

---

# 10. Novo lema-alvo de redução

A forma mais precisa do resultado ainda faltante é:

## Lema-alvo

Fixe `q` em um intervalo à esquerda de `1`. Se cinco vetores unitários em `R^3` satisfazem

```text
n_1.n_5 <= q
```

e

```text
n_i.n_j <= c
```

nas nove arestas locais, então

```text
P(c,q) >= 0,
```

no ramo relevante `c>=-1/3`, onde

```text
P(c,q)=9c^3-(q+2)c^2-(2q+3)c-q.
```

Se, no intervalo considerado, `P(c,q)` muda de negativo para positivo exatamente em `c_*(q)`, segue

```text
c>=c_*(q).
```

### Observação

Esse enunciado transforma a prova em uma desigualdade polinomial universal. Ele é apropriado para busca SOS, mas ainda não foi demonstrado.

---

# 11. Testes que uma futura alegação de prova deve passar

Uma prova só deve ser aceita se incluir pelo menos um dos itens seguintes.

## 11.1 Certificado Positivstellensatz

- identidade exata;
- coeficientes em `Q` ou `Q(c_*)`;
- blocos de Gram PSD verificados exatamente;
- expansão coeficiente a coeficiente.

## 11.2 CAD ou eliminação de quantificadores

- fórmula semialgébrica explícita;
- intervalo isolante de `c_*`;
- saída verificável de inviabilidade;
- controle dos ramos algébricos.

## 11.3 Enumeração KKT completa

- lista de todas as órbitas de grafos ativos;
- tratamento de estratos regulares e singulares;
- isolamento real de todas as soluções;
- comparação algébrica dos valores.

## 11.4 Verificação intervalar global

- cobertura finita do domínio após quotientar rotações;
- limites intervalares rigorosos;
- descarte certificado de todas as caixas com `c<c_*`;
- tratamento especial das vizinhanças das soluções candidatas.

---

# 12. Veredicto matemático desta tentativa

Não foi obtida uma prova global de

```text
c_opt(q)>=c_*(q).
```

Seria incorreto declarar a lacuna encerrada.

O que foi alcançado é:

1. uma redução geométrica exata a três pontos numa lente esférica;
2. uma explicação rigorosa de por que o argumento pela soma não pode detectar o termo linear;
3. a identificação da restrição de posto como fonte indispensável da cúbica;
4. uma formulação Positivstellensatz explícita;
5. uma relaxação momento-SOS tridimensional pronta para execução;
6. um lema-alvo polinomial preciso;
7. uma lista completa das verificações exigidas de qualquer suposta prova futura.

A evidência continua favorecendo fortemente a igualdade, mas evidência não substitui certificado.

---

# 13. Próxima ação tecnicamente prioritária

A ação mais eficiente é executar a instância `q=49/50` em uma hierarquia momento-SOS de alta precisão e salvar o dual completo.

Sequência recomendada:

```text
ordem 2 -> ordem 3 -> ordem 4,
```

parando caso o limite inferior coincida com a raiz cúbica e a matriz de momentos apresente planura.

Depois:

1. reconhecer o núcleo da face ótima;
2. identificar `Q(c_*)`;
3. arredondar os blocos duais;
4. reconstruir a identidade SOS;
5. verificar tudo em aritmética exata.

Esse é o caminho mais curto atualmente conhecido entre a conjectura e um teorema verificável.

---

# 14. Arquivos associados

- `Desenvolvimento_rigoroso_empacotamento_quantico_local.md`
- `relaxacao_momentos_sos_K5menosAresta.jl`
- `certificado_exato_arredondado.py`
- `kkt_enumeracao.py`

Os três últimos arquivos desempenham papéis diferentes:

- a relaxação Julia busca o limite inferior;
- o verificador Python certifica a configuração primal;
- a enumeração KKT fornece evidência e candidatos a estratos ativos.

Nenhum deles, isoladamente, prova a igualdade global no estado atual.
