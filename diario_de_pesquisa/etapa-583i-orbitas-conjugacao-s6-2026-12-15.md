# Etapa 583-I — redução por conjugação simultânea em S6

**Data:** 15/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** [execução 49648801343](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49648801343), concluída com sucesso.  
**Artefato:** `borromean-stage583i-s6-conjugacy-orbits` (ID 16930604248).

## Objetivo

Reduzir a família de 2.697.840 homomorfismos da Etapa 583-H por conjugação simultânea em (S_6), preservando exatamente a capacidade de detectar se uma palavra é enviada à identidade.

## Invariância

Se (ho:G\to S_6) é uma representação e (g\in S_6), a representação conjugada é
[
ho^g(x)=g\rho(x)g^{-1}.
]
Para qualquer palavra (w), vale
[
ho^g(w)=g\rho(w)g^{-1}.
]
Assim, (ho^g(w)=1) se, e somente se, (ho(w)=1). Logo, uma única representação por órbita de conjugação simultânea é suficiente para decidir se uma palavra é trivial em todas as representações da família.

## Algoritmo e completude

A enumeração por centralizadores da Etapa 583-H foi repetida. Para cada homomorfismo válido ainda não coberto, o algoritmo:
1. seleciona o triplo como representante de uma nova órbita;
2. calcula suas 720 conjugadas simultâneas;
3. insere todos os triplos conjugados em um conjunto de visitados;
4. ignora os triplos posteriores que já pertencem a uma órbita registrada.

A conjugação preserva os relatores, portanto todas as imagens inseridas continuam sendo homomorfismos válidos. Ao final, a cardinalidade do conjunto coberto coincide exatamente com a contagem total da Etapa 583-H.

## Resultado

| Quantidade | Resultado |
|---|---:|
| Homomorfismos válidos em (S_6) | 2.697.840 |
| Órbitas por conjugação simultânea | **5.698** |
| Representações cobertas pelas órbitas | 2.697.840 |
| Redução aproximada | 473,4 vezes |

Histograma dos tamanhos das órbitas:

| Tamanho | Número de órbitas |
|---:|---:|
| 1 | 1 |
| 15 | 14 |
| 40 | 26 |
| 45 | 49 |
| 80 | 78 |
| 90 | 336 |
| 120 | 212 |
| 144 | 31 |
| 180 | 672 |
| 240 | 390 |
| 360 | 1.074 |
| 720 | 2.815 |

A soma dos tamanhos ponderados pelo número de órbitas é exatamente 2.697.840. A CI também verificou que cada representante listado satisfaz os três relatores.

## Interpretação e limites

A redução é exata para testar trivialidade de palavras sob todos os homomorfismos da apresentação para (S_6). Ela não afirma que os 612 candidatos sobreviventes de (S_5) sejam ou não separados por (S_6); essa avaliação será feita na etapa seguinte.

A ausência de obstrução em todas as representações de (S_6) não provaria pertinência no fecho normal completo, nem existência de automorfismo ou realização geométrica.

## Reprodutibilidade

- Verificador C++: `scripts/borromean_stage583i_s6_conjugacy_orbits.cpp`.
- Workflow: `.github/workflows/borromean-stage583i-s6-conjugacy-orbits.yml`.
- Entrada matemática: enumeração completa da Etapa 583-H.
- CI: run `49648801343`, job `verify`, success.
- Certificado: `certificados/borromean_stage583i_s6_conjugacy_orbits.json`.

## Próximo passo

Avaliar as imagens dos três relatores dos 612 candidatos restantes somente nos 5.698 representantes de órbita. Para cada candidato separado, registrar a representação, o relator e a permutação não trivial como testemunho verificável.
