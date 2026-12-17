# Etapa 583-CZ.3-AH.7.373 — apresentação CW poligonal explícita do espessamento ribbon

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo

Converter a decomposição por discos e bandas da AH.7.372 em uma apresentação CW finita explícita: enumerar 0-células, 1-células, 2-células e as palavras de incidência das fronteiras das faces. Reconstruir a fronteira a partir dessas células e compará-la aos ciclos de `phi = sigma o alpha`.

## Construção combinatória

Para cada ciclo de rotação `(d_0,...,d_{k-1})), o disco de vértice é subdividido em um polígono com (2k) cantos e arestas alternadas:
- (A_{d_i}): intervalo de fixação da banda correspondente ao dart;
- (F_{d_i}): arco livre de fronteira após esse intervalo.

A fronteira do disco é registrada pela palavra
[
A_{d_0}F_{d_0}A_{d_1}F_{d_1}\cdots A_{d_{k-1}}F_{d_{k-1}}.
]

Para cada par de darts ((a,b)) de uma banda, introduzem-se duas arestas longas expostas (L_0,L_1). Os lados curtos do retângulo são identificados aos intervalos (A_a,A_b) com mapas de extremos reversores, como requerido pela colagem orientável. A palavra de fronteira da 2-célula da banda é
[
A_a^{-1}L_0A_b^{-1}L_1.
]

Assim, a apresentação contém:
- 0-células: cantos dos polígonos dos discos;
- 1-células: (A_d,F_d) para cada dart e duas arestas longas por banda;
- 2-células: um disco por ciclo de `sigma` e um retângulo por par de `alpha`.

A saída lista explicitamente as palavras de fronteira das 2-células e as identificações de lados curtos. As células de fixação (A_d) são compartilhadas pelas fronteiras da face do disco e da face da banda.

## Reconstrução independente da fronteira

A fronteira do quociente é formada pelas arestas livres (F_d) e pelas arestas longas (L_0,L_1). Cada canto tem grau 2 no grafo de fronteira; o verificador percorre seus ciclos sem usar os ciclos de `phi` para decidir a conectividade.

Para cada ciclo de `phi` com (k) darts, a subdivisão poligonal induzida pelos blocos contém (2k) arestas de fronteira: (k) arcos livres (F) e (k) lados longos (L). Portanto, compara-se a multiconjunto de comprimentos reconstruídos com (2|C|) para cada ciclo (C) de `phi`. O número de componentes deve coincidir.

**Nota de compatibilidade com AH.7.371:** o adaptador anterior usava um círculo CW abstrato com uma aresta por dart. A construção presente usa uma subdivisão mais fina, com duas arestas por dart. São subdivisões combinatoriamente diferentes do mesmo tipo topológico de círculo; não se deve identificar literalmente suas contagens de arestas.

## Contagem de Euler

Se (D) é o número de darts e (E) o número de bandas, a apresentação tem:
[
V_0=2D,qquad E_1=2D+2E,qquad F_2=V+E.
]
Logo,
[
chi=V_0-E_1+F_2
=2D-(2D+2E)+(V+E)=V-E.
]
Isso coincide com a característica de Euler do espessamento do grafo ribbon.

## Exemplos verificados

| Exemplo | (V_0) | (E_1) | (F_2) | (chi) | Fronteira |
|---|---:|---:|---:|---:|---|
| Disco | 4 | 6 | 3 | 1 | 1 ciclo de 4 arestas |
| Anel | 4 | 6 | 2 | 0 | 2 ciclos de 2 arestas |
| Toro | 8 | 12 | 3 | -1 | 1 ciclo de 8 arestas |

No exemplo do toro, a rotação é ((a,b,A,B)), com pares ((a,A)) e ((b,B)).

## Implementação

- `scripts/verify_stage583cz3ah7_373_polygonal_cw_presentation.py`
- `scripts/tests/test_stage583cz3ah7_373_polygonal_cw_presentation.py`
- `.github/workflows/verify-stage583cz3ah7-373.yml`

A suíte cobre contagens de células, palavras de incidência, mapas reversores dos lados curtos, reconstrução da fronteira, comparação com os ciclos de `phi`, fórmula de Euler e rejeição de entradas inválidas.

## Estado epistemológico e limites

**Construído:** uma apresentação CW finita por polígonos de disco e retângulos de banda, com células e palavras de colagem explícitas.

**Verificado computacionalmente:** nos três exemplos, a fronteira reconstruída forma um grafo 2-regular cujas componentes e comprimentos correspondem à subdivisão refinada dos ciclos de `phi`; a contagem CW de Euler coincide com (V-E).

**Justificativa topológica:** a apresentação é o quociente da união disjunta dos polígonos dos discos e retângulos das bandas pelas identificações dos lados curtos com os intervalos de fixação. Isso descreve a construção padrão do espessamento orientável de um grafo ribbon.

**Limites:** a apresentação CW não é necessariamente regular: uma aplicação de fronteira de face pode revisitar vértices ou arestas no quociente. Não implementa ainda colagem entre duas patches ribbon diferentes, nem a composição automática com todos os quocientes CW da AH.7.365. A CI verifica as regras finitas e exemplos; não substitui uma prova topológica geral de equivalência para todas as entradas.

**Próxima questão:** formalizar a composição de apresentações CW de patches com colagens reversoras de componentes de fronteira e verificar quando o quociente resultante continua sendo uma apresentação CW válida.

## CI

A homologação computacional depende das execuções do workflow AH.7.373. Não declarar homologação antes da aprovação das verificações e dos testes.


## Homologação computacional

- [Execução 50049312738](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50049312738) — sucesso.
- [Execução 50049352276](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50049352276) — sucesso, após o registro do diário.
- O verificador principal e a suíte de testes foram concluídos sem falhas nas duas execuções.
- Escopo homologado: apresentação CW poligonal e reconstrução da fronteira nos exemplos disco, anel e toro; não equivale a uma prova automatizada de regularidade CW nem cobre ainda colagem arbitrária entre patches.
