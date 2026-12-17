# Etapa 583-CZ.3-AH.7.355 — colagem por permutação dos terminais

**Data:** 17/12/2026  
**Branch:** `main`.

## Objetivo
Generalizar a colagem por fronteira de AH.7.354 para um número arbitrário finito de fios rotulados. Em vez de fixar dois pares externos, a fronteira é uma bijeção entre extremidades finais e iniciais.

## Construção
Cada fio interno é um caminho aberto rotulado. Os arcos exteriores definem uma aplicação de cada fio para o fio cujo terminal inicial recebe a extremidade final correspondente. Essa aplicação é uma permutação finita. Seus ciclos são exatamente os componentes fechados após a colagem.

## Certificados
O verificador exige:
- caminhos internos com rótulos de fronteira únicos;
- incidência de cada cruzamento em exatamente dois fios;
- decoração sobre/baixo consistente;
- bijeção exterior entre todas as extremidades finais e iniciais.

Três exemplos demonstram que a mesma família de caminhos internos pode resultar em três, dois ou um componentes fechados, conforme a permutação exterior (identidade, transposição ou ciclo de comprimento três).

## Resultado matemático
Para uma permutação finita π induzida pela colagem, o número de componentes fechados é o número de ciclos disjuntos de π. O código calcula e certifica essa decomposição; a afirmação é uma propriedade elementar de permutações, não uma classificação topológica de nós.

## Limites
A colagem é geral para caminhos abertos rotulados e emparelhamento bijetivo dos terminais. Não modifica sistemas de rotações, não reconstrói faces de mapas planares, nem reconhece movimentos de Reidemeister arbitrários. Os caminhos e cruzamentos já são fornecidos como dados.

## Arquivos
- `scripts/verify_stage583cz3ah7_355_endpoint_permutation_gluing.py`
- `scripts/tests/test_stage583cz3ah7_355_endpoint_permutation_gluing.py`
- `.github/workflows/verify-stage583cz3ah7-355.yml`

**Estado:** CI pendente.
