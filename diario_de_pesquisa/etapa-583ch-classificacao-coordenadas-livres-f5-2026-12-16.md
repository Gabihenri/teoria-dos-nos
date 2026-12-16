# Etapa 583-CH — classificação das coordenadas livres por deslocamento

**Data:** 16/12/2026  
**Estado:** homologada pela CI 49713184250; artefato de classificação publicado e conferido.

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

## 5. Resultado homologado

A CI `49713184250` concluiu com sucesso. Os dois artefatos de entrada foram baixados, as duas reduções foram executadas e o artefato de classificação foi publicado (artifact ID `16959808430`).

As duas ordens resultaram em:
- 791.676 colunas globais;
- posto 695.304;
- 96.372 coordenadas livres;
- pico de 2.984.225 coeficientes ativos.

Contagens de coordenadas livres por deslocamento:

| Deslocamento | Ordem crescente | Ordem decrescente |
|---|---:|---:|
| (0,1), (0,2), (0,3) | 4.287 cada | 4.287 cada |
| (0,4) | 5.209 | 5.209 |
| (1,0), (2,0), (3,0) | 4.459 cada | 4.459 cada |
| (1,1), (1,2), (1,3), (2,1), (2,2), (2,3), (3,1), (3,2), (3,3) | 3.364 cada | 3.364 cada |
| (1,4), (2,4), (3,4) | 4.234 cada | 4.234 cada |
| (4,0) | 4.643 | 5.243 |
| (4,1), (4,2) | 4.118 cada | 4.118 cada |
| (4,3) | 4.718 | 4.118 |
| (4,4) | 4.350 | 4.350 |

As somas em ambas as colunas são 96.372. A distribuição coincide em 22 dos 24 deslocamentos; as diferenças ficam nos deslocamentos de borda (4,0) e (4,3), compensando-se exatamente.

## 6. Limite interpretativo

A lista de colunas livres é uma escolha de coordenadas induzida pela ordem de pivoteamento, não uma base canônica do núcleo. A igualdade da nulidade e das contagens em 22 deslocamentos não demonstra invariância geométrica das coordenadas selecionadas. A etapa seguinte compara os IDs das duas listas para quantificar a sensibilidade da escolha.
