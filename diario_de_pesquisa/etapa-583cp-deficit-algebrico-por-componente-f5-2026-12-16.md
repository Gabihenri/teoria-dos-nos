# Etapa 583-CP — déficit de posto algébrico por componente sobre F5

**Data:** 16/12/2026  
**Estado:** homologada pela CI 49715217505; artefato conferido.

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

## 5. Execução homologada

A segunda execução da CI, `49715217505`, concluiu com sucesso. O artefato `16960184710` foi baixado e inspecionado. Tempo medido para as duas reduções: **56,49 s**.

Resultados globais reproduzidos:
- posto estrutural: **751.818**;
- posto algébrico exato em F5: **695.304**;
- déficit: **56.514**;
- linhas vazias: **602.382**;
- dependências não triviais detectadas: **331.470**;
- contradições: **0**.

As duas ordens de pivoteamento produziram vetores de postos por componente idênticos. A primeira registrou 1.939.205 eliminações e 4.765.167 atualizações escalares; a segunda, 2.357.404 eliminações e 5.581.637 atualizações.

## 6. Distribuição exata do déficit

| Déficit algébrico por componente | Componentes | Contribuição total |
|---:|---:|---:|
| 0 | 19.845 | 0 |
| 1 | 20.580 | 20.580 |
| 69 | 35 | 2.415 |
| 87 | 105 | 9.135 |
| 92 | 105 | 9.660 |
| 105 | 35 | 3.675 |
| 2.686 | 3 | 8.058 |
| 2.991 | 1 | 2.991 |
| **Total** | **40.709** | **56.514** |

Portanto, 20.864 componentes têm déficit algébrico positivo e 19.845 não apresentam perda adicional relativamente ao posto estrutural.

Os quatro maiores blocos concentram 11.049 dimensões, cerca de 19,55% do déficit:
- componente 82.664: déficit 2.991;
- componentes 139.251, 204.307 e 269.363: déficit 2.686 cada.

Os 45.465 restantes estão distribuídos em milhares de blocos menores, com perfis repetidos de déficit 1, 69, 87, 92 e 105.

## 7. Interpretação e limite

A diferença de 56.514 não está concentrada apenas nos quatro blocos gigantes: cerca de 80,45% aparece em componentes menores. O padrão inclui grandes famílias de blocos com déficits idênticos, o que sugere uma estrutura repetitiva a investigar.

O resultado é uma decomposição exata do posto da matriz exportada sobre F5. O déficit mede a diferença entre posto estrutural e posto algébrico; não é, por si só, uma obstrução geométrica, uma base canônica do núcleo ou evidência de conjugação não linear.

Certificado: `certificados/borromean_stage583cp_deficit_algebrico_por_componente_f5.json`.
