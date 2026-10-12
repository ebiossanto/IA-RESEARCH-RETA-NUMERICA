# Documento de Desenvolvimento

**Projeto:** Reta Numérica — Estudos Matemáticos
**Versão:** 1.0.0 · **Data:** 2026-10-12
**Natureza:** 🔬 ESTUDO (nenhuma frente constitui resultado estabelecido)
**Autor:** Euzébio Soares dos Santos
**Stack:** Markdown/ODT/DOCX/PDF (documentação) · Python 3.12 + NumPy + Matplotlib (verificação numérica) · Julia + TSSOS/COSMO (relaxação SOS — não executado no ambiente atual) · GitHub + Opencode (gestão e colaboração IA)

---

## 1. Estado atual por frente

| Frente | Estado | Próxima ação |
|--------|--------|--------------|
| 01 Emergência Numérica | Conceitual, com auto-crítica | Integrar com 03/04 ou arquivar como motivação |
| 02 Topologia da reta | Conceitual | Formalizar "topografia" como medida `A(x)` (já em 03) |
| 03 Cobertura modular | Verificação numérica feita | Ampliar `x_max`, variar `h`, testar outras janelas |
| 04 Densidade/distribuição | Artigo com tabelas até 10⁹ | Revisar para formato ABNT (template em 08) |
| 05 Lacunas entre compostos | Exemplos | Computar `τ` em lacunas até `10⁶` e testar regularidades |
| 06 Termodinâmica dos primos | Modelo analógico | Definir métrica de "pressão" e testar numericamente |
| 07 EQE | Resultados exatos N≤5, r≤3 | **Frente prioritária** — ver §2 |

## 2. Frente prioritária: EQE (07)

### O que já está provado (no modelo)
- `Λ_{N,2,2} = π/3` e `Λ_{N,2,3} = π/2` para todo `N ≥ 3` (extensão periódica do trine/da base ortonormal).
- `Λ_{5,3,d} = Δ_d(4)` para `d = 2,3,4`, mas **sem máximo** com estados globalmente distintos (apenas supremo).
- Com separação global `η₀ > 0`: `Λ_{5,3,d}(η₀) < Δ_d(4)` estritamente — **primeira transição**
  (`η₀* = 0`), continuidade em valor com ruptura de atingibilidade.
- Equação cúbica exata do caso `d=2`: `9c³ − (q+2)c² − (2q+3)c − q = 0`, `q = cos(2η₀)`,
  raiz física `c*(0) = −1/3`.
- Certificação do caso `K₅−{aresta}` via relaxação momento-SOS (polinômio
  `450c³−149c²−248c−49`, raiz em `(-61/200, -38/125)`).

### O que está em aberto (roadmap)
1. **Lei do déficit:** determinar `G_d(η₀) = Δ_d(4) − Λ_{5,3,d}(η₀)` para `0 < η₀ ≪ 1`
   (expansão assintótica `G_d(η₀) ~ C_d η₀^{p_d}`?). Este é o objeto matemático central
   identulado nos documentos.
2. Casos `d=3,4` da lei de déficit (simulação numérica + prova).
3. Generalização para `N > 5` e `r > 3`: a transição `η₀*` depende de `(N,r,d)`?
4. Conexão com o empacotamento híbrido: `D_min(η₀) = √(1 + β[Δ_d(4) − G_d(η₀)]²)`.
5. Mitigação da maldição dimensional (ver `02_obstrucao-global/emp quantico critica.md`):
   LLL + homotopia numérica, decomposição por rigidez (Laman), poda de menores por GNN.
6. **Execução pendente:** `relaxacao_momentos_sos_K5menosAresta.jl` requer Julia + TSSOS +
   COSMO (não instalados no ambiente). Instalar e comparar `lower_bound` com a raiz de
   `450c³−149c²−248c−49`.

## 3. Metodologia de trabalho

1. **Ideação com IA** (Gemini/GPT/Opencode) → documento Markdown na frente.
2. **Auto-crítica obrigatória:** toda hipótese forte recebe contra-exemplo ou correção
   (ex.: lente corrigido; obstrução global refutada).
3. **Verificação numérica** quando há previsão quantitativa (frente 03).
4. **Certificação algébrica** quando há valor exato (frente 07, SOS/KKT).
5. **Escrita ABNT** (template BEJOM, frente 08) para versão de artigo/TCC.

## 4. Reprodutibilidade

```bash
# Frente 03 — verificação numérica da cobertura modular
cd 03_cobertura-modular
python scripts/verificacao_numerica.py
# Gera: resultados/verificacao_cobertura_modular.png e resultados_verificacao.csv
```

Dependências: `numpy`, `matplotlib`. Sem dependência de `sympy` (versão otimizada).

## 5. Riscos e limitações conhecidos

- Nenhuma frente tem revisão por pares; todos os "teoremas" são internos aos documentos.
- A ligação cobertura modular → densidade de primos é **hipótese**, não teorema.
- O modelo termodinâmico (06) é analógico; não substitui métodos analíticos para RH.
- Arquivos binários grandes (ODT de 3,1 MB) tornam o histórico do git pesado;
  considerar `git lfs` (instalado: git-lfs/3.7.1) se o repositório crescer.

## 6. Contato e continuidade

- GitHub: [@ebiossanto](https://github.com/ebiossanto)
- Repositório irmão publicado: `IA-Research-Quantum-Local-Packing` (frente 07).
- Para retomar o trabalho: comece por `docs/00_MAPA_DAS_FRENTES.md` → §2 deste documento.
