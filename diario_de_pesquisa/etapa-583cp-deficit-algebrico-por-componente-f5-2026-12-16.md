# Etapa 583-CP — déficit de posto algébrico por componente sobre F5

**Data:** 16/12/2026  
**Estado:** script e workflow publicados; CI pendente.

## 1. Objetivo

A Etapa 583-CM encontrou diferença global de 56.514 entre posto estrutural e posto algébrico. A Etapa 583-CO localizou a nulidade estrutural por componente. Agora calcularemos o posto algébrico exato de cada componente sobre F5.

## 2. Método

O script:
1. Reconstrói o grafo bipartido e identifica componentes conexas.
2. Calcula o emparelhamento máximo e aloca o posto estrutural a cada componente.
3. Executa duas eliminações gaussianas esparsas exatas em F5, com desempates crescente e decrescente.
4. A cada pivô, atribui a coluna pivô ao componente correspondente.
5. Compara os dois vetores de postos por componente e exige igualdade exata.
6. Calcula, para cada bloco, posto estrutural menos posto algébrico.

A eliminação global equivale à eliminação independente dos blocos porque não existem coeficientes entre componentes distintas. O código aproveita essa separação para atribuir cada pivô sem executar 40.709 reduções isoladas.

## 3. Critérios de homologação

- posto estrutural total 751.818;
- posto algébrico total 695.304;
- déficit algébrico total 56.514;
- vetores de posto por componente iguais nas duas ordens;
- nenhum resíduo não nulo ou linha contraditória.

## 4. Limites

O resultado será exato para a matriz linear exportada sobre F5. Não implica classificação de representações não lineares, conjugação ou invariância geométrica dos blocos.
