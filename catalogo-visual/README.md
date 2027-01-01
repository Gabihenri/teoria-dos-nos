# Catálogo visual — Teoria dos Nós

**Estado:** catálogo inicial; inventário de arquivos binários e vetoriais ainda incompleto.  
**Objetivo:** preservar figuras como objetos de pesquisa versionados, reproduzíveis e reutilizáveis no site e em futuras publicações.

## 1. Escopo visual do projeto

Este catálogo abrange:
- diagramas de nós e enlaces;
- sequências de movimentos de Reidemeister;
- diagramas de tangles, portos, strands, crossings e componentes fechadas;
- grafos e estruturas combinatórias auxiliares;
- figuras de fontes bibliográficas, sempre com atribuição e indicação de licença;
- fluxogramas do método de reconstrução e auditoria.

## 2. Inventário inicial conhecido

| ID provisório | Material | Evidência disponível | Situação |
|---|---|---|---|
| TN-FIG-001 | Figura de G2, L=3, no PDF Carmi–Cohen, p. 46 | Referência textual no índice-mestre; leitura visual descrita como 2R3 → 2R1 → R2 | Fonte externa identificada; transcrição geométrica independente ainda pendente |
| TN-DIAG-002 | Fixture sintética de bigon planar/RII | Referências a testes e validadores no índice-mestre | Fixture de teste; não é transcrição de G2 |
| TN-GRAPH-003 | Estruturas de conectividade de tangles | Verificadores de conectividade/orientação documentados | Representação computacional; localizar e catalogar os arquivos-fonte específicos |
| TN-FLOW-004 | Fluxo de reconstrução e auditoria G2 | Sequência de etapas e verificadores registrada no índice-mestre | Diagrama a produzir; não confundir com evidência geométrica |

**Nota de integridade:** este inventário é inicial. Não afirma que todos os arquivos visuais existentes no repositório foram localizados. A busca textual por nomes de bibliotecas não retornou correspondências; isso não exclui imagens ou diagramas armazenados sob outros nomes.

## 3. Padrão de armazenamento

Estrutura recomendada:

```text
catalogo-visual/
  README.md
  manifest.csv
  fontes/
  editaveis/
  renderizados/
  dados/
  scripts/
```

- `fontes/`: imagens de referência com origem, permissão e citação.
- `editaveis/`: SVG, DOT, Mermaid, TikZ ou formatos vetoriais equivalentes.
- `renderizados/`: PNG para web e PDF/SVG para publicação.
- `dados/`: tabelas ou dados que alimentam as figuras.
- `scripts/`: geradores e verificadores.

Não duplicar arquivos já existentes sem necessidade; preferir referências relativas e registrar a localização canônica.

## 4. Ficha obrigatória de cada figura

Cada entrada de `manifest.csv` deverá conter:
- ID estável;
- título e descrição;
- categoria e projeto;
- estado epistemológico (fonte, reconstrução, esquema, fixture sintética, resultado demonstrado ou ilustração);
- caminho do arquivo editável;
- caminho do renderizado;
- script e dados de origem;
- dependências e versão;
- autoria, fonte, DOI/URL e licença;
- data, commit e publicações que reutilizam a figura;
- limitações e observações.

## 5. Ferramentas recomendadas

- **Python + Matplotlib:** gráficos e construções geométricas reprodutíveis.
- **Graphviz/DOT:** grafos combinatórios e relações entre componentes.
- **TikZ/PGF:** diagramas matemáticos vetoriais com controle tipográfico fino.
- **SVG:** formato vetorial editável e intercambiável.
- **Mermaid:** fluxos de processo e arquitetura; não usar como substituto de diagramas topológicos precisos.
- **Quarto:** relatórios e capítulos reprodutíveis, combinando texto, Python e figuras.

A adoção de ferramenta deve ser gradual e baseada em testes no repositório. Não adicionar dependências apenas por preferência estética.

## 6. Critérios de qualidade

1. Preservar fonte editável e renderizado.
2. Preferir SVG/PDF para linhas, grafos e diagramas; PNG em resolução adequada quando raster for inevitável.
3. Usar fontes incorporáveis e tamanhos legíveis em impressão.
4. Incluir legenda, símbolos, orientação e convenções.
5. Garantir contraste e não depender exclusivamente de cores.
6. Verificar direitos de reprodução de figuras de terceiros.
7. Separar explicitamente diagramas matemáticos reconstruídos de esquemas explicativos e fixtures sintéticas.

## 7. Integração futura com CI e publicação

A automação poderá:
- validar links e existência dos arquivos;
- executar scripts geradores;
- verificar que os renderizados estão atualizados;
- construir documentos Quarto;
- publicar artefatos no site.

A CI deve testar reprodutibilidade, não decidir validade matemática. Nenhuma figura de G2 será rotulada como reconstrução validada antes da transcrição geométrica independente e da auditoria correspondente.

## 8. Histórico

- 2026-12-17: catálogo inicial criado a partir da auditoria documental do README, índice-mestre, simulações e verificadores. Nenhum arquivo científico preexistente foi alterado nesta etapa.

## 6. Inventário editorial — Livro, Volume I (01/01/2027)

A auditoria editorial localizou os seguintes vetores associados aos capítulos introdutórios:

| ID | Arquivo | Conteúdo | Estado |
|---|---|---|---|
| TN-V-001 | diagramas/reidemeister-moves.svg | Movimentos Reidemeister I–III | Vetor existente; revisão matemática e de produção pendente |
| TN-V-002 | diagramas/unknot-reidemeister-I.svg | Nó trivial e torção RI | Vetor existente; revisão matemática e de produção pendente |
| TN-V-003 | diagramas/hopf-link.svg | Enlace de Hopf positivo | Vetor existente; revisar orientação e alt text, que mistura espanhol e português |
| TN-V-004 | diagramas/hopf-group-comparison.svg | Grupos fundamentais de Hopf e unlink | Vetor existente; revisão de conteúdo e legenda pendente |
| TN-V-005 | figuras/base-meridiana-esfera-puncturada.svg | Base meridiana na esfera puncturada | Figura técnica de pesquisa; inclusão no livro não decidida |

Não foram localizados arquivos de produção EPS, TIFF, PNG ou PDF para essas figuras. As fontes SVG devem ser preservadas; os formatos de produção serão derivados somente depois da revisão matemática e da confirmação das exigências da editora.

O inventário detalhado, com os diagramas adicionais necessários (trevo, fecho da trança, superfície de Seifert, Wirtinger, cirurgias de Dehn, CW e complexos de cadeia), está em docs/livro-volume-I/visual-inventory.md.
