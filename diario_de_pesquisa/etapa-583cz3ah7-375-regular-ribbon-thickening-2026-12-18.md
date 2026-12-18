# Etapa 583-CZ.3-AH.7.375 — triangulação regular do espessamento ribbon

**Data:** 18/12/2026  
**Branch:** `research/ah7-375-regular-ribbon-thickening`.

## Objetivo

Construir uma representação simplicial regular da superfície espessada a partir da rotação ribbon, sem exigir que o grafo-espinha seja um CW regular.

## Construção

- Cada disco de vértice é representado por um polígono com dois cantos por dardo e um ponto médio próprio em cada setor entre intervalos de anexação. Isso também trata valência um sem usar um 2-gono degenerado.
- O disco é triangulado por uma estrela a partir de um vértice central.
- Cada banda é um retângulo anexado aos dois intervalos dos dardos emparelhados; a identificação oposta dos extremos representa a banda não torcida compatível com a superfície orientável.
- Cada retângulo tem os dois lados longos subdivididos por pontos médios novos e é triangulado em leque por um centro próprio. A subdivisão impede que um lado da banda seja identificado com uma aresta de setor do disco, preservando caminhos de fronteira distintos.
- As células simpliciais são armazenadas com vértices abstratos distintos, sem identificar os extremos de uma aresta dentro do mesmo simplex.

## Certificados

O verificador exige:
1. cada triângulo ter três vértices distintos;
2. cada aresta pertencer a um ou dois triângulos;
3. a fronteira ser união disjunta de ciclos (grau 2 em cada vértice de fronteira);
4. o complexo ser conexo;
5. (V-E+F=V_{ribbon}-E_{ribbon});
6. número de componentes de fronteira e gênero coincidirem com a permutação ribbon.

## Exemplos

- Disco: (chi=1), uma componente de fronteira, gênero zero.
- Anel: (chi=0), duas componentes de fronteira, gênero zero, apesar de o grafo-espinha conter um laço e os ciclos de fronteira ribbon terem comprimento um.

## Limites

A triangulação explícita resolve a regularidade da superfície construída no modelo de discos e bandas. O colapso/retração desta triangulação ao grafo ribbon é topologicamente natural, mas o mapa de colapso não está ainda codificado como aplicação simplicial ou colapso elementar certificado. Também não se construiu ainda a comparação PL explícita com os quocientes celulares de AH.7.370–373.

**Estado:** implementação corrigida e submetida; execução final GitHub Actions 50189033117 está enfileirada. As duas execuções anteriores identificaram, respectivamente, uma identificação incorreta dos extremos da banda e uma diagonal que colapsava sobre uma aresta do disco; a construção foi corrigida para usar um vértice central novo e quatro triângulos por banda. A homologação permanece pendente.
