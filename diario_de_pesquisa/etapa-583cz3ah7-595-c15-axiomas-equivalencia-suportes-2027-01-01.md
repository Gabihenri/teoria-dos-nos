# AH.7.595-C15 — axiomas da equivalência de suportes

**Data:** 01/01/2027

## Objetivo

Transformar o teste pareado de AH.594 em uma relação sobre o conjunto finito de segmentos enumerados no cubo fundamental. Dois segmentos são relacionados quando possuem a mesma direção inteira primitiva canônica e existe uma translação em \(\mathbb Z^4\) que leva um suporte levantado ao outro.

## Verificações

O verificador constrói a matriz finita da relação e testa:
- Reflexividade;
- Simetria;
- Transitividade;
- Correspondência entre a relação e as componentes/classes obtidas por união e busca.

As verificações usam os dados racionais exatos e o procedimento de representantes residuais de AH.594.

## Limites

A conclusão, mesmo se a CI for aprovada, vale para o conjunto finito de segmentos produzido pela enumeração de AH.583. As classes são classes de suportes de retas, não classes de intervalos nem arestas maximais. A prova global de que a enumeração cobre todas as arestas do arranjo no toro permanece fora do escopo.

## Próximo passo

AH.596: comparar os intervalos dentro de cada classe de suporte, formar uniões de intervalos e detectar componentes conexas e lacunas no parâmetro da reta.
