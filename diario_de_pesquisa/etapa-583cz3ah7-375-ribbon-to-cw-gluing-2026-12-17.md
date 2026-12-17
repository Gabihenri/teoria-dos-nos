# Etapa 583-CZ.3-AH.7.375 — integração ribbon → CW → colagem de fronteiras

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo

Integrar a apresentação poligonal CW de AH.7.373 ao mecanismo de colagem de fronteiras de AH.7.374 sem reconstrução manual dos dados celulares.

## Adaptador

Arquivo `scripts/verify_stage583cz3ah7_375_ribbon_to_cw_gluing.py`.

A função `ribbon_to_cw_complex`:
1. chama `build_polygonal_cw` de AH.7.373;
2. recupera os extremos das arestas (A_d) e (F_d) a partir dos polígonos dos discos;
3. recupera os extremos das arestas longas (L) das bandas;
4. reconstrói os ciclos reais da fronteira a partir do grafo 2-regular (F\cup L);
5. orienta as arestas de fronteira segundo o ciclo extraído e ajusta os sinais das palavras de incidência das faces quando necessário;
6. verifica que todas as 1-células da apresentação de origem foram recuperadas.

A função `compose_ribbon_presentations` converte os dois mapas ribbon e passa os complexos diretamente para `glue_along_boundary_circles` de AH.7.374.

## Correção importante durante a integração

O primeiro teste integrado comparou a saída com a contagem de uma apresentação CW mínima de disco (4 vértices, 4 arestas, 2 faces). Isso era inadequado: a integração deve preservar a subdivisão completa produzida por AH.7.373, que contém células internas de fixação e faces de disco/banda.

Para dois discos ribbon quadrangulados dessa forma, a colagem identificou as quatro arestas de fronteira, preservando as células interiores. A contagem correta do quociente nesta subdivisão é:
[
V=4,\quad E=8,\quad F=6,\quad \chi=4-8+6=2.
]
A primeira execução da CI detectou a expectativa de contagem incorreta. A expectativa foi corrigida para refletir a apresentação integral, sem simplificação celular.

## Resultado matemático

A integração preserva a característica de Euler do quociente:
[
\chi(X\cup_{S^1}Y)=\chi(X)+\chi(Y),
]
pois as identificações são feitas em subcomplexos circulares. A saída é uma apresentação CW quociente; não se presume regularidade.

## Testes

- exportação de todas as 0-, 1- e 2-células;
- extração dos ciclos de fronteira e comparação com o número de componentes de AH.7.373;
- colagem de duas apresentações de disco ribbon;
- todos os quatro deslocamentos cíclicos quadrangulares;
- compatibilidade de subdivisão: disco e anel com números diferentes de arestas na fronteira não são colados automaticamente.

Arquivos:
- `scripts/verify_stage583cz3ah7_375_ribbon_to_cw_gluing.py`
- `scripts/tests/test_stage583cz3ah7_375_ribbon_to_cw_gluing.py`
- `.github/workflows/verify-stage583cz3ah7-375.yml`

## Estado epistemológico e limites

**Demonstrado:** a construção celular de colagem por homeomorfismo de subcomplexos é compatível com a estrutura CW quociente; a fórmula de Euler segue da característica zero do círculo.

**Verificado computacionalmente, condicionado à CI:** a extração de fronteira e a composição automatizada nos exemplos finitos cobertos.

**Não demonstrado nesta etapa:** uma equivalência categórica geral entre composição de mapas ribbon e todas as colagens CW possíveis; normalização automática de subdivisões diferentes; classificação geral de orientabilidade e gênero a partir do quociente. O adaptador atual exige componentes de fronteira com subdivisões iguais.

## CI

A primeira execução `50050037676` falhou por expectativa inadequada de contagem celular mínima; a discrepância foi diagnosticada e corrigida. A homologação desta etapa depende das novas execuções após a correção.


## Homologação computacional

- [Execução 50050117481](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50050117481) — sucesso após a correção da expectativa de contagem celular.
- [Execução 50050169676](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50050169676) — sucesso, incluindo a execução do diário atualizado.
- O verificador integrado e os testes da etapa passaram.
- A execução inicial 50050037676 e a execução intermediária 50050102922 falharam devido à expectativa de contagem mínima incorreta; o ajuste preservou a subdivisão CW integral e foi confirmado nas execuções posteriores.
