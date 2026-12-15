# Etapa 356 — Busca exaustiva de preimagens curtas do cociclo de A5 — 15/12/2026

## Objetivo

A Etapa 353 escolheu uma preimagem por comutador, mas a sua norma tem comprimento livre 26. Em vez de ampliar novamente o universo de diagramas de Van Kampen, esta etapa enumera todas as preimagens de `tau^-1` em K até comprimento 4 e compara as normas resultantes.

## Método

A enumeração usa o alfabeto dos nove geradores de Schreier e seus inversos, eliminando adjacências inversas. Para cada palavra reduzida `w` de comprimento até 4, calcula-se sua imagem na representação equivariante `K -> A5`. Se a imagem é `tau^-1`, calcula-se literalmente `N_sigma(w)=w sigma(w) sigma^2(w)` na apresentação livre dos geradores de Schreier.

Também se calcula o vetor de expoentes da norma. Esse vetor nulo é condição necessária para a norma ser trivial em K, mas não é suficiente.

## Resultado da enumeração

| Comprimento de w | Palavras reduzidas | Preimagens de tau^-1 |
|---:|---:|---:|
| 0 | 1 | 0 |
| 1 | 18 | 0 |
| 2 | 306 | 5 |
| 3 | 5.202 | 89 |
| 4 | 88.434 | 1.451 |

Total: 93.961 palavras reduzidas examinadas. Total preimages = 1,545. Entre as preimagens, 14 têm norma com vetor de expoentes nulo. Nenhuma tem norma livremente trivial.

A menor norma encontrada entre todas as preimagens tem comprimento 8, mas seu vetor de expoentes não é nulo. Entre as 14 preimagens com norma de vetor de expoentes nulo, a menor norma tem comprimento 24. A norma do comutador da Etapa 353 tem comprimento 26, portanto a busca encontra uma candidata ligeiramente mais curta, mas ainda não a identidade.

## Limites

A enumeração é exaustiva apenas para preimagens de comprimento no máximo 4. Não prova que não existam preimagens-cociclo mais longas. O vetor de expoentes nulo não prova trivialidade no grupo K. A questão do levantamento permanece aberta.

## Reprodução

- Script: `scripts/borromean_stage356_short_A5_preimage_norm_search.py`
- Certificado: `certificados/borromean_stage356_short_A5_preimage_norm_search.json`
- Entradas: certificados das Etapas 342 e 353.
- Execução integrada ao workflow Python.

**Classificação:** busca exaustiva finita de preimagens curtas, sem cociclo levantado encontrado.
