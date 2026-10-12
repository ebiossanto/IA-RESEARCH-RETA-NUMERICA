# Mapa das Frentes — Reta Numérica

Este documento é o mapa vivo de todas as frentes do trabalho. Cada frente tem status
explícito. **Tudo é ESTUDO.**

## Visão unificadora

A reta numérica é estudada aqui não como uma lista de primos e compostos, mas como um
**campo de densidade local de divisibilidade**. A pergunta central que atravessa todas
as frentes:

> Quando a densidade local de divisibilidade se acumula ("montanhas"), o que acontece com
> o aparecimento de primos ("vales")? A dinâmica dessa densidade tem estrutura própria?

## As nove frentes

### 01 — Teoria da Emergência Numérica 🟡
**Onde:** `01_teoria-da-emergencia-numerica/`
**Pergunta:** os primos "emergem" como descargas críticas de um sistema de tensão
divisória na reta?
**Conteúdo:** modelo formal e filosófico (DOCX) + paper "Primos como Descargas Críticas" (PDF).
**Status:** estudo conceitual; a hipótese forte ("primo = válvula de escape de compressão")
já foi **corrigida** em `02_topologia-da-reta-numerica/lente corrigido ideia original.pdf`
(primos isolados sem compressão prévia, ex.: 101, 103, 107, 109, 113).

### 02 — Topologia da Reta Numérica 🟡
**Onde:** `02_topologia-da-reta-numerica/`
**Pergunta:** como descrever a reta como topografia — montanhas e vales de divisibilidade?
**Conteúdo:** `reta como Topografia.odt` (ODF) + `lente corrigido ideia original.pdf`
(a correção da lente original: estudar *densidade local de divisibilidade*, não primo↔composto).
**Status:** estudo conceptual; base conceitual das frentes 03 e 05.

### 03 — Cobertura Modular e Campo Local de Divisibilidade 🟢
**Onde:** `03_cobertura-modular/`
**Pergunta:** linhas de múltiplos (ex.: múltiplos de 6) atravessando regiões montanhosas
de divisibilidade reduzem a probabilidade local de primos?
**Conteúdo:**
- `cobertura modular, menor.odt/.pdf/.md` — teoria: fração de sobreviventes
  `(1-1/2)(1-1/3)(1-1/5)(1-1/7) = 48/210 ≈ 22,9%` e decaimento com mais primos;
- `Geometria dos Compostos e Campo Local de Divisibilidade.md` — formulação rigorosa:
  `τ(n)`, campo `D(x) = Σ τ(x+k)`, anomalia `A(x) = D(x)/((2h+1)ln x)`;
- `scripts/verificacao_numerica.py` — verificação numérica (NumPy/Matplotlib),
  `x ∈ [10³, 5·10⁴]`, `h = 100`, modelo `F(A) = exp(-α(A-1))`;
- `resultados/verificacao_cobertura_modular.png` — gráficos da correlação.
**Status:** verificação numérica **realizada**; correlação negativa confirmada no regime
testado. A ligação direta com a densidade de primos permanece **hipótese aberta**.

### 04 — Densidade e Distribuição dos Primos 🟢
**Onde:** `04_densidade-e-distribuicao/`
**Conteúdo:**
- `Artigo_Numeros_Primos.md` — artigo completo: filtro restrito base decimal (múltiplos de
  2 a 9), tabela de pureza até 10⁹ (96,15% → 22,25%), regra dos finais 1/3/7/9,
  Fatoração por Roda (roda de 30, 8 raios coprimos), Viés de Chebyshev (corrida dos
  primos até 10³ e 10⁴), matriz de transição de primeira ordem (repulsão do mesmo final:
  25% → 18,5%), barreira de segunda ordem contra trincas de finais idênticos
  (≈0,15–0,23% vs 1,56% aleatório);
- `Densidade_dos_Primos_Reestruturado.docx` e `Densidade dos Primos.pdf` — versões do
  mesmo estudo de filtragem (coautoria com Gemini, set/2026);
- `evolução das ideias primos instruções2.pdf` (e variante `(1)`, versão diferente) —
  registro da evolução das ideias;
- `referencias/PrimeNextLastdigitPaper.pdf` — **referência externa**: Vrajlal Sapovadia,
  "Modular Repulsion in the Last Digits of Consecutive Primes" (repulsão modular em
  finais de primos consecutivos, primeiros 100.000 primos).
**Status:** artigo com tabelas computadas até 10⁹; resultados empíricos consistentes com
Lemke Oliver & Soundararajan (Stanford, 2016).

### 05 — Lacunas entre Compostos 🟡
**Onde:** `05_lacunas-entre-compostos/`
**Pergunta:** como se distribui a quantidade de divisores dos compostos dentro do vão entre
dois primos consecutivos?
**Conteúdo:** `Calculo lacuna entre numeros compostos.pdf` + `(1)` (versão distinta,
SHA-256 diferente) — exemplo didático no intervalo (89, 97), tabelas de `τ(n)` por lacuna.
**Status:** estudo com exemplos; sem teorema ainda.

### 06 — Teoria Termodinâmica dos Primos 🟡
**Onde:** `06_teoria-termodinamica-dos-primos/`
**Pergunta:** a Hipótese de Riemann pode ser lida como equilíbrio termodinâmico?
**Conteúdo:** `Teoria_Termodinamica_dos_Primos.md` — modelo do tubo em U: lado contínuo
(logaritmo integral) vs lado discreto (primos); centro de massa ancorado em `Re(s) = 1/2`;
primos como estados de excitação de um sistema cristalino.
**Status:** modelo analógico/visual; **não** é uma prova da RH.

### 07 — Empacotamento Quântico Estruturado (EQE) / Linha 1 🟢
**Onde:** `07_empacotamento-quantico-estruturado/`
**Objeto:** objetos híbridos `X_i = (x_i, |ψ_i⟩)` com distância híbrida
`D_ij² = (x_i-x_j)² + β·d_FS(ψ_i,ψ_j)²`, `d_FS` = distância de Fubini–Study.
**Subfrentes:**
- `01_teoria-e-modelo/` — modelo EQE (rede geométrica + ocupação quântica), resolução
  exata `N=4` (`δ₄* = √(1+π²/4) ≈ 1,8621` com estados repetidos), teste `N=5`
  (mesmo valor, estratégia alternante), dimensão de Hilbert e alcance de interação
  `r` (grafo potência `P_N^r`), teoria de empacotamento quântico local
  (`Λ_{N,r,d} = Δ_d(min(N,r+1))`, códigos projetivos, trine `Δ₂(3)=π/3`, tetraedro
  `Δ₂(4)=arccos(1/√3)`);
- `02_obstrucao-global/` — hipótese de obstrução global: **refutada** para `r=2,3`
  em valor (extensão periódica de período `r+1` preserva o código local); descoberta da
  **obstrução de atingibilidade** (supremo sim, máximo não) e da **função de déficit**
  `G_d(η₀) = Δ_d(4) − Λ_{5,3,d}(η₀)`, com `η₀* = 0` (transição singular);
  equação cúbica `9c³−(q+2)c²−(2q+3)c−q = 0`, `q = cos(2η₀)`;
  `emp quantico critica.md` — crítica externa (maldição dimensional de Bézout) e
  estratégias de mitigação (LLL, rigidez de Laman, homotopia numérica);
- `03_certificacao-sos-e-KKT/` — certificação exata do caso `K₅−{aresta}`: relaxação
  momento-SOS (Julia/TSSOS), dossiês SOS/KKT, lema de redução de Gram, certificado de
  arredondamento Cohn–de Laat–Leijenhorst; polinômio-alvo
  `450c³−149c²−248c−49 = 0` (raiz em `(-61/200, -38/125)`);
- `04_doc-continuidade/` — documentos de continuidade: o que falta provar, desenvolvimento
  rigoroso, passo a passo, tentativas de limite inferior exato.
**Status:** resultados **exatos** para `N=3,4,5` e `r=2,3`; frente mais avançada.
Publicada parcialmente em `ebiossanto/IA-Research-Quantum-Local-Packing`.

### 08 — Formatação ABNT ⚪
**Onde:** `08_formatacao-abnt/`
Template BEJOM ABNT (LaTeX) para preparar trabalhos/TCC: `BEJOMABNT.cls`, template
`NOVOTEMPLATEBEJOM-ABNT.tex/.pdf`, `bibliografia.bib`, logos e bundles de idioma.

### 09 — Registros de Sessão ⚪
**Onde:** `09_registros-de-sessao/`
Exportações JSON de sessões de estudo (Opencode): funções/máximos/mínimos na reta
numérica; revisão de questões sobre cobertura modular.

## Conexões entre frentes

```
01 Emergência ──corrigida-por──▶ 02 Topologia (lente corrigido)
                                        │
                        conceito de montanha/valle de divisibilidade
                                        ▼
                      03 Cobertura Modular ◀──formaliza── 05 Lacunas (τ por vão)
                                        │
                        A(x), densidade local, finais dos primos
                                        ▼
                      04 Densidade e Distribuição ◀──referencia── PrimeNextLastdigitPaper

06 Termodinâmica dos Primos — leitura analógica paralela da densidade (RH)

07 EQE — frente independente (geometria × Hilbert); compartilha o vocabulário
        de "empacotamento" e "separação" com 02/03, mas com formalismo próprio.
```

## Frentes arquivadas / refutadas (não apagadas)

- Hipótese "primo = válvula de escape de compressão" — **falsa** (ver 01/02).
- Hipótese de obstrução global em valor para `P_N^r` — **refutada** (ver 07/02).
- Busca de obstrução em `(N,r)=(5,3)` — **refutada em valor**; substituída pelo estudo
  da função de déficit `G_d(η₀)` (ver 07/02 e `docs/01_DESENVOLVIMENTO.md`).
