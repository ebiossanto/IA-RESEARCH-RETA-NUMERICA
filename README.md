# Reta Numérica — Estudos Matemáticos

> **TAG:** `reta numerica` · `matematica`
>
> **MARCAÇÃO:** 🔬 **ESTUDO** — repositório de estudos de ideias. Nada aqui é um resultado estabelecido; são explorações, conjecturas, modelos heurísticos e verificações numéricas preliminares.

**Autor:** Euzébio Soares dos Santos — estudante, entusiasta e pesquisador
**Ferramentas de desenvolvimento:** Gemini MiMo V2.5 · GPT 5.6 Copilot · Opencode
**Início dos estudos:** setembro de 2026 · **Organização deste repositório:** 12 de outubro de 2026

---

## Sobre

Este repositório reúne, organiza e documenta todas as frentes de um trabalho de pesquisa amadora sobre a **reta numérica**: a estrutura dos primos, a topologia da reta, a cobertura modular, a densidade e a distribuição dos primos, as lacunas entre compostos, uma leitura termodinâmica da Hipótese de Riemann e o **Empacotamento Quântico Estruturado (EQE)** — um modelo híbrido de geometria + espaços de Hilbert.

A ideia unificadora é sempre a mesma: estudar a reta numérica **não apenas primo↔composto**, mas como um campo de densidade local de divisibilidade, com dinâmica própria.

## Frentes do trabalho

| # | Frente | Pasta | Status |
|---|--------|-------|--------|
| 01 | Teoria da Emergência Numérica (primos como descargas críticas) | [`01_teoria-da-emergencia-numerica/`](01_teoria-da-emergencia-numerica/) | 🟡 estudo filosófico/formal |
| 02 | Topologia da reta numérica ("reta como topografia") | [`02_topologia-da-reta-numerica/`](02_topologia-da-reta-numerica/) | 🟡 estudo conceptual |
| 03 | Cobertura modular e campo local de divisibilidade | [`03_cobertura-modular/`](03_cobertura-modular/) | 🟢 verificação numérica realizada |
| 04 | Densidade e distribuição dos primos (crivo, finais, memória) | [`04_densidade-e-distribuicao/`](04_densidade-e-distribuicao/) | 🟢 artigo com tabelas computadas |
| 05 | Lacunas entre números compostos (distribuição de divisores) | [`05_lacunas-entre-compostos/`](05_lacunas-entre-compostos/) | 🟡 estudo com exemplos |
| 06 | Teoria Termodinâmica dos Primos (Hipótese de Riemann) | [`06_teoria-termodinamica-dos-primos/`](06_teoria-termodinamica-dos-primos/) | 🟡 modelo analógico |
| 07 | Empacotamento Quântico Estruturado (EQE) / Linha 1 | [`07_empacotamento-quantico-estruturado/`](07_empacotamento-quantico-estruturado/) | 🟢 resultados exatos N=3,4,5 + obstruções |
| 08 | Formatação ABNT (template BEJOM) para trabalhos/TCC | [`08_formatacao-abnt/`](08_formatacao-abnt/) | ⚪ material de apoio |
| 09 | Registros de sessão (exportações de estudo) | [`09_registros-de-sessao/`](09_registros-de-sessao/) | ⚪ registros brutos |

O mapa completo das frentes, com conexões entre elas, está em [`docs/00_MAPA_DAS_FRENTES.md`](docs/00_MAPA_DAS_FRENTES.md).
O documento de desenvolvimento (estado da arte interno, próximos passos) está em [`docs/01_DESENVOLVIMENTO.md`](docs/01_DESENVOLVIMENTO.md).
A proveniência de cada arquivo (de onde foi reunido, em C: e E:) está em [`docs/02_PROVENIENCIA.md`](docs/02_PROVENIENCIA.md).

## Repositório relacionado

- [`ebiossanto/IA-Research-Quantum-Local-Packing`](https://github.com/ebiossanto/IA-Research-Quantum-Local-Packing) — versão publicada da frente 07 (método do resultante, valores exatos de empacotamento quântico local).

## Reproduzindo a verificação numérica (frente 03)

```bash
cd 03_cobertura-modular
python scripts/verificacao_numerica.py
```

Requer apenas `numpy` e `matplotlib`. Gera o gráfico de correlação e os dados numéricos da hipótese de cobertura modular.

## Estrutura

```
Reta numerica/
├── README.md                 ← este arquivo (marcado ESTUDO)
├── LICENSE                   ← MIT
├── .gitignore
├── CHANGELOG.md
├── CONTRIBUTING.md
├── CITATION.cff
├── docs/
│   ├── 00_MAPA_DAS_FRENTES.md
│   ├── 01_DESENVOLVIMENTO.md
│   └── 02_PROVENIENCIA.md
├── 01_teoria-da-emergencia-numerica/
├── 02_topologia-da-reta-numerica/
├── 03_cobertura-modular/
├── 04_densidade-e-distribuicao/
├── 05_lacunas-entre-compostos/
├── 06_teoria-termodinamica-dos-primos/
├── 07_empacotamento-quantico-estruturado/
├── 08_formatacao-abnt/
├── 09_registros-de-sessao/
└── _duplicatas/              ← cópias byte-idênticas de downloads (mantidas apenas para rastreabilidade)
```

## Nota de honestidade intelectual

Cada frente contém auto-críticas explícitas (o que foi refutado, o que não é original, o que ainda falta provar). Isso é intencional e faz parte do método: os documentos registram tanto os avanços quanto as hipóteses que **falharam**, para não repetir caminhos já testados.

## Licença

MIT — ver [`LICENSE`](LICENSE).

---

> *Convido todos a contemplarem como é bonito voar pelo escuro, usando matemática.*
