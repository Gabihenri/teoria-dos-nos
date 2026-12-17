# Etapa 583-CZ.3-AH.7.434 — censo direcional completo por pares de arestas

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Motivação

A AH.7.433 identificou diferenças descritivas entre as quatro direções de perturbação, mas restringiu-se aos oito pares previamente selecionados por apresentarem algum resíduo escalar não nulo na AH.7.429. Essa seleção impede tratar as frequências observadas como representativas do conjunto de pares.

A AH.7.434 remove essa restrição e analisa todos os cenários válidos, incluindo pares com resíduos sempre nulos, e distingue as três classes geométricas relativas à árvore-base AH.421: árvore–árvore, corda–árvore e corda–corda.

## Método

1. Reutilizar os registros completos da AH.429: 578 cenários válidos e 34 excluídos por violação da positividade dos pesos.
2. Classificar os pares de arestas relativamente à árvore AH.421.
3. Para árvore–árvore, calcular extremos comuns e distância mínima na árvore.
4. Para corda–árvore, calcular o ciclo fundamental da corda, verificar se a aresta da árvore pertence ao ciclo e registrar posição/distância quando aplicável.
5. Para corda–corda, calcular comprimentos dos dois ciclos fundamentais, número de arestas comuns e vértices comuns.
6. Cruzar cada geometria com as quatro direções ordenadas (--, -+, +-, ++), mantendo resíduos nulos e não nulos.
7. Não interpretar frequências como probabilidades, nem atribuir causalidade ou invariância topológica.

## Arquivos

- Verificador: `scripts/verify_stage583cz3ah7_434_full_directional_census.py`
- Testes: `scripts/tests/test_stage583cz3ah7_434_full_directional_census.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-434.yml`

## Resultados e homologação

CI **50081855262** concluída com sucesso; cálculo e quatro testes aprovados. O cálculo integral levou aproximadamente 119 segundos no runner.

Censo:
- 612 candidatos; 578 válidos; 34 excluídos por perda da positividade dos pesos.
- 153 pares distintos: 21 árvore–árvore, 77 corda–árvore e 55 corda–corda.
- 578 cenários válidos distribuídos por direção: -- = 136; -+ = 144; +- = 145; ++ = 153.
- 563/578 cenários têm ambos os resíduos escalares nulos; 15/578 (2,60%) têm ao menos um resíduo não nulo.
- Resíduos não nulos por direção: -- = 2; -+ = 5; +- = 3; ++ = 5.

Localização geométrica:
- **Corda–corda:** nenhum resíduo não nulo em 220 cenários; todos os intervalos primário/secundário são [0,0].
- **Corda–árvore:** 9 cenários não nulos em 286; todos pertencem a ciclos fundamentais de comprimento 3 ou 4 cuja aresta de árvore está no ciclo. Casos fora do ciclo (e classes de comprimento 5) têm resíduos nulos.
- **Árvore–árvore:** 6 cenários não nulos em 72; quatro na distância mínima 0 e dois na distância mínima 1. A classe de distância 2 (12 cenários) tem resíduos nulos.
- Os três resíduos do custo primário permanecem localizados em classes corda–árvore: um na geometria ciclo 3/posição 0 e dois na geometria ciclo 4/posição 1. Os demais resíduos são apenas no escore secundário.
- Intervalos secundários nas classes com ocorrência: corda–árvore ciclo 4/posição 0: [−4,+4]; ciclo 4/posição 1: [−8,0]; ciclo 4/posição 2: [−6,+2]; árvore–árvore distância 0: [−4,+4]; distância 1: [−2,+2].

Leitura:
1. A AH.433 não revelou uma assimetria direcional espúria criada apenas pela seleção dos oito pares: o censo integral também concentra os 15 resíduos nas mesmas quatro direções, com contagens 2, 5, 3 e 5. Porém os denominadores por direção diferem (136, 144, 145, 153), e as diferenças são pequenas; não se conclui assimetria estrutural geral.
2. No grafo e na árvore-base analisados, nenhum par corda–corda altera os dois observáveis escalares. Isso é uma observação exata deste conjunto finito, não um teorema sobre cordas em geral.
3. A ocorrência de resíduos em árvore–árvore mostra que os fenômenos não se reduzem a cordas e ciclos fundamentais; a classe de distância 2, neste conjunto, não apresenta resíduos.
4. Os descritores são relativos à árvore AH.421; não são invariantes topológicos do nó/enlace. Os resíduos são diferenças discretas de dois observáveis e não capturam a assinatura lexicográfica completa (multiplicidades/identidade das árvores).

**Homologação:** CI 50081855262 — sucesso; 4 testes aprovados.

## Estado

AH.7.434 homologada. A próxima etapa deve identificar explicitamente os 8 pares que geram os 15 cenários não nulos, preservar as quatro direções e decompor separadamente os resíduos de custo primário e escore secundário, verificando a consistência com AH.429–433.

## Escopo lógico

O estudo é um censo exato de perturbações discretas de um grafo ponderado finito, condicionado à árvore-base AH.421. Os descritores geométricos dependem dessa árvore. Mesmo que surjam assimetrias, elas não serão automaticamente propriedades topológicas de nós/enlaces, efeitos causais ou leis gerais de grafos.
