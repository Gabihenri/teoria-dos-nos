# Etapa 583-CZ.3-I — perfil de carga das junções por componente

**Data:** 16/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** execução `49734748395`, job `153209021813` — sucesso  
**Artefato:** `16970005767` (`borromean-stage583cz3i-component-join-workload`)

## Objetivo

Decompor por componente conexa o trabalho candidato da junção definida na Etapa 583-CZ.3-H. A etapa mede carga computacional; não enumera ciclos simples de comprimento oito.

## Resultado auditado

A execução validou a entrada da Etapa 583-CC e produziu:

- 1.629.156 vértices-equação, 791.676 vértices-coluna e 2.984.225 arestas;
- 188.735.227 caminhos simples de comprimento três;
- 41.436.748 pares ordenados distintos de extremos;
- 747.421.394 junções candidatas distintas;
- 647.441 componentes incluindo isolados, das quais 40.709 não isoladas.

As quatro maiores componentes concentram 463.216.304 junções candidatas, isto é, 61,9753% do total. Seus perfis são:

| Vértices | Arestas | Pares de extremos | Junções candidatas |
|---:|---:|---:|---:|
| 102.743 | 240.668 | 6.689.209 | 151.431.985 |
| 109.231 | 240.468 | 5.765.372 | 119.263.072 |
| 76.763 | 183.524 | 4.972.944 | 116.035.868 |
| 50.783 | 126.380 | 3.095.303 | 76.485.379 |

## Método

Union-find atribui cada par de extremos e cada junção candidata à componente conexa correspondente. O predicado de junção é exatamente o da Etapa 583-CZ.3-H: dois pares distintos de extremos, com as duas arestas cruzadas presentes. A execução reconstrói os pares por coluna e reconta as junções por componente.

## Limites

A contagem não exige que os vértices internos dos dois caminhos sejam disjuntos. Portanto, 747.421.394 é carga candidata, não número de pares de caminhos válidos e não número de ciclos (C_8). A identidade e a inclusão-exclusão das Etapas 583-CZ.3-E/F continuam sendo resultados validados em grafos pequenos; ainda falta uma execução global escalável do filtro de disjunção interna.

O grafo é a incidência não rotulada do sistema. Estes dados, isoladamente, não constituem invariante de nó/enlace e não justificam conclusão topológica.

## Integridade e homologação

- ZIP SHA-256: `20ff1582f94757a11119c7ed86fb99a502c8c3e5a4d4d2b1ea7a5de91f012ec3`.
- CI: execução `49734748395`, job `153209021813`, todas as etapas concluídas com sucesso.
- Certificado agregado: `certificados/borromean_stage583cz3i_component_join_workload.json`.

**Conclusão:** Etapa 583-CZ.3-I homologada para o escopo restrito de decomposição da carga de junções por componente. Nenhuma contagem global de ciclos de comprimento oito foi reivindicada.
