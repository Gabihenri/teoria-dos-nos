# Etapa 583-CZ.3-AH.7.363 — ciclos genuínos de fronteira de mapas ribbon

**Data:** 17/12/2026  
**Branch:** `main`.

## Definição combinatória
Um mapa ribbon orientável finito é codificado por:
- darts (D);
- involução sem pontos fixos (alpha:D\to D), que emparelha os darts de cada aresta;
- permutação (sigma:D\to D), cujos ciclos são as rotações cíclicas nos vértices.

A permutação
[
arphi=sigma\circ\alpha
]
tem ciclos que correspondem exatamente às componentes de fronteira da vizinhança ribbon do grafo. Aqui não se está contando faces complementares de um mapa já fechado: a vizinhança ribbon é uma superfície com fronteira e retrai-se no grafo.

Se (C) é o número de componentes do grafo, (V) o número de ciclos de (sigma), (E=|D|/2) e (b=c(arphi)), então
[
chi=V-E=2C-2g-b.
]
Logo
[
oxed{g=(2C-b-V+E)/2.}
]

## Três exemplos verificados
1. Um vértice com um laço: (V=1,E=1,b=2,chi=0,g=0). A vizinhança é um anel.
2. Bouquet de dois laços interlaçados, rotação ((a,b,c,d)), emparelhamentos ((a,c),(b,d)): (V=1,E=2,b=1,chi=-1,g=1). A vizinhança é um toro com um disco removido.
3. Bouquet de dois laços não interlaçados, emparelhamentos ((a,b),(c,d)): (V=1,E=2,b=3,chi=-1,g=0). A vizinhança é uma esfera com três discos removidos.

Esses exemplos mostram que a mesma contagem (V,E) pode corresponder a gêneros e números de fronteira diferentes, conforme os emparelhamentos e rotações.

## Relação com AH.7.362
AH.7.362 construiu ciclos de fronteira em nível de cellulação. AH.7.363 fornece a descrição ribbon intrínseca desses ciclos por (arphi=sigmaalpha). Esta etapa ainda não cola dois mapas ribbon: apenas extrai e classifica as fronteiras de cada patch, preparando uma operação de colagem compatível com as rotações.

## Limites
- Não há ainda algoritmo de colagem de mapas ribbon.
- Não há reconhecimento automático de diagramas de nós.
- Nenhum invariante de nó é calculado.
- A identidade de Euler é usada para classificar a superfície ribbon orientável associada.

## Arquivos
- `scripts/verify_stage583cz3ah7_363_ribbon_boundary_cycles.py`
- `scripts/tests/test_stage583cz3ah7_363_ribbon_boundary_cycles.py`
- `.github/workflows/verify-stage583cz3ah7-363.yml`

**Estado inicial:** CI pendente.
