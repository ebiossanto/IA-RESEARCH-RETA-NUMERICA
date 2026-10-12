# Changelog

## [2026-10-12] Organização inicial do repositório

### Reunião (C: e E:)
- Varredura das unidades `C:` e `E:` em busca dos estudos anteriores de "reta numérica".
- Reunidos **52 arquivos** na pasta `Área de Trabalho/Reta numerica` a partir de:
  - `C:\Users\Euzébio Soares\Desktop\Reta numerica\` (núcleo original)
  - `C:\Users\Euzébio Soares\Desktop\Default Project\` (verificação numérica da cobertura modular)
  - `C:\Users\Euzébio Soares\Desktop\Euzébio\` (registros de sessão)
  - `C:\Users\Euzébio Soares\Desktop\Desktop\` e `Desktop\Desktop\Outros\` (densidade, crítica do empacotamento quântico)
  - `E:\Users\Euzebio\Downloads\` (cobertura modular em Markdown, geometria dos compostos)
- Duplicatas byte-idênticas isoladas em `_duplicatas/` (comparação SHA-256).

### Organização
- 9 frentes criadas (emergência numérica, topologia, cobertura modular, densidade, lacunas, termodinâmica dos primos, EQE, formatação ABNT, registros de sessão).
- Template LaTeX BEJOM-ABNT extraído do zip para `08_formatacao-abnt/template-bejom-abnt/`.

### Padrões de repositório
- `README.md` (marcado **ESTUDO**, tags `reta numerica` e `matematica`), `LICENSE` (MIT), `.gitignore`, `CONTRIBUTING.md`, `CHANGELOG.md`, `CITATION.cff`.
- `docs/00_MAPA_DAS_FRENTES.md`, `docs/01_DESENVOLVIMENTO.md`, `docs/02_PROVENIENCIA.md`.

### GitHub
- Repositório criado: `ebiossanto/IA-RESEARCH-RETA-NUMERICA` (privado).
- Topics: `reta-numerica`, `matematica`, `estudo`, `teoria-dos-numeros`, `primos`, `topologia`, `empacotamento-quantico`, `cobertura-modular`.

## [2026-10-12] Limpeza local — repositório como fonte única

### Segunda varredura
- Varredura complementar encontrou cópias em `E:\Users\Euzebio\Desktop\projetos\`
  e `E:\Users\Euzebio\Documents\Default Project\` (perfil de usuário no E:).
- 12 cópias **byte-idênticas** (SHA-256) verificadas e excluídas do terminal.
- 21 **versões anteriores** (rascunhos, SHA distinto das finais) incorporadas às
  subpastas `versoes_anteriores/` / `versoes-anteriores/` das frentes 03, 04, 06 e 07.

### Exclusão local
- Todas as cópias locais do trabalho removidas de `C:` e `E:` (incluindo a pasta
  de trabalho `Reta numerica`, esvaziada — a pasta raiz libera ao fechar a sessão).
- Preservados (fora do escopo): fractal-control-theory, Spectrun, orbita, MAB-Bus,
  jogos matemática, Gödel/Foundation, E-BIOSS.

### Continuidade verificada
- Clone fresco do GitHub confirmou integridade; `verificacao_numerica.py` compila
  (`python -m py_compile`).
- Para continuar as pesquisas: `git clone https://github.com/ebiossanto/IA-RESEARCH-RETA-NUMERICA.git`
