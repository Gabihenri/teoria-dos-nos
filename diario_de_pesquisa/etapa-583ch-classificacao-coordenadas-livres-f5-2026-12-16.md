# Etapa 583-CH — classificação das coordenadas livres por deslocamento

**Data:** 16/12/2026  
**Estado:** implementação e CI iniciadas; classificação numérica ainda pendente de execução aprovada.

## 1. Motivação

A Etapa 583-CG determinou posto global 695.304 e nulidade 96.372 sobre \\(\\mathbb F_5\\). A nulidade é invariante, mas a escolha das colunas livres depende da ordem de pivoteamento. Portanto, não se deve interpretar uma lista particular de variáveis livres como subespaço geométrico canônico.

## 2. Objetivo

Reexecutar as duas ordens determinísticas de eliminação e registrar, para cada uma:
- quantidade de coordenadas livres por deslocamento do bloco de gauge;
- IDs globais das colunas livres, com hash do JSONL descompactado;
- posto, nulidade, ausência de contradições e pico de não nulos ativos.

O catálogo 583-CB fornece a associação de cada ID ao deslocamento. O sistema de equações 583-CC permanece a fonte única dos coeficientes.

## 3. Implementação

- Script: `scripts/borromean_stage583ch_classificar_colunas_livres_f5.py`.
- Workflow: `.github/workflows/verify-stage583ch.yml`.
- Artefato pretendido: `borromean-stage583ch-free-column-classification`.

O script valida os hashes dos dois artefatos de entrada, reexecuta as duas ordens e emite um JSON de contagens mais dois JSONL gzip com IDs livres.

## 4. Limites

As duas listas de colunas livres podem diferir, embora representem escolhas de coordenadas para o mesmo núcleo de dimensão 96.372. Esta etapa não constrói uma base explícita do núcleo, não calcula uma decomposição geométrica canônica e não estabelece conjugação não linear.

## 5. Histórico de CI e correção

A primeira execução, run `49713118797`, falhou antes da classificação porque o workflow apontava para nomes de arquivos ZIP, enquanto `actions/download-artifact` extrai diretamente os arquivos JSONL gzip e manifestos. Os logs confirmaram `FileNotFoundError` no caminho do ZIP.

O script foi ajustado para aceitar tanto ZIP quanto JSONL gzip extraído, e o workflow foi corrigido para apontar aos arquivos extraídos. Alterações publicadas nos commits `3d4c545fd5dbcc5ef21388add81cde424b535a81`, `c804a0037f103715d34946f30495e801c92e4e6e` e `16cb07adf75a7546ff4d3b750e3845dd5cacb6a0`.

A execução corrigida ainda não foi localizada no GitHub Actions. Portanto, esta etapa permanece **não homologada** e nenhuma contagem de colunas livres por deslocamento é reportada.
