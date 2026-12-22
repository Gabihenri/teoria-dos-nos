# AH.7.687 — compatibilidade geométrica exata das âncoras do join com o arco espacial

**Data:** 22/12/2026  
**Branch:** main

## Motivação

A AH.685 certificou um mapa PL combinatório abstrato entre dois joins (P*C). A AH.684, por sua vez, verificou dois arcos poligonais espaciais com os mesmos extremos marcados. Esses fatos, isoladamente, não identificam o caminho abstrato (P) com as coordenadas dos arcos concretos.

Esta etapa estabelece uma ponte parcial e explícita: cada vértice do caminho abstrato recebe uma âncora espacial racional, e os extremos marcados devem coincidir.

## Dados geométricos usados

Arco fonte: subdivisão em seis vértices do segmento de
[
A=(-1/2,3/2,0),qquad B=(5/2,1,2).
]

Arco alvo: os seis vértices espaciais do patch R1 da AH.683:
[
egin{aligned}
&A=(-1/2,3/2,0), (0,2,1), (2,0,1),\
&(0,0,0), (2,2,-1), B=(5/2,1,2).
end{aligned}
]
Todas as coordenadas são racionais exatas.

## Implementação

Criados:
- `scripts/verify_join_ball_geometric_anchors.py`
- `scripts/tests/test_join_ball_geometric_anchors.py`

A função `audit_join_ball_geometric_anchors`:
1. exige que o mapa combinatório AH.685 seja válido;
2. verifica correspondência entre quantidades de vértices e coordenadas;
3. exige coordenadas racionais em (mathbb{Q}^3);
4. verifica igualdade dos dois extremos espaciais marcados;
5. verifica que os três vértices-âncora do ciclo são distintos.

Três testes cobrem compatibilidade positiva, extremo divergente e coordenada não racional.

## O que foi estabelecido

O caminho abstrato fonte e o caminho abstrato alvo estão agora associados, vértice a vértice, às listas de coordenadas racionais dos arcos da AH.684. Isso elimina uma ambiguidade de identificação dos vértices marcados e torna explícitos os dados geométricos de entrada.

## Limite essencial

**Isto ainda não é uma realização geométrica do join (P*C) como uma 3-bola embutida em (mathbb{R}^3).** O verificador não testa interseções entre tetraedros, não prova que os tetraedros cobrem uma região homeomorfa a uma bola, nem que o mapa simplicial se estende a um homeomorfismo entre duas bolas geometricamente embutidas. As coordenadas dos três vértices do ciclo são âncoras formais distintas, não uma construção certificada da superfície de fronteira.

Portanto, a isotopia ambiente do R1 concreto continua não demonstrada. A AH.687 é uma auditoria de compatibilidade das âncoras, não uma homologação de R1 nem de G2.

## CI

Pendente de execução e inspeção dos logs.
