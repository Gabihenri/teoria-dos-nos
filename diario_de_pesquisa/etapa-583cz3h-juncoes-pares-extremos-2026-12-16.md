# Etapa 583-CZ.3-H — junções distintas de pares de extremos

**Data:** 16/12/2026  
**Estado:** censo estrutural homologado por CI e auditoria do artefato; sem validação independente em escala integral.

## Objetivo

A etapa CZ.3-G reduziu 188,7 milhões de caminhos de comprimento três a 41,4 milhões de pares distintos de extremos. Esta etapa conta pares não ordenados desses pares de extremos que satisfazem as duas arestas cruzadas necessárias para uma decomposição candidata de ciclo de comprimento oito.

## Definição

Sejam (P=(c_1,r_1)) e (Q=(c_2,r_2)) dois pares distintos de extremos, cada um representado por pelo menos um caminho simples de comprimento três. A junção é candidata quando:

- (c_1\ne c_2) e (r_1\ne r_2);
- as arestas cruzadas ((r_1,c_2)) e ((r_2,c_1)) existem;
- cada par de extremos tem ao menos um caminho simples de comprimento três.

Para contar cada par não ordenado uma única vez, impõe-se (c_1<c_2). A implementação constrói, por coluna (c), a lista ordenada de extremos de linha (r) para os quais existe ao menos um caminho de comprimento três. Em seguida percorre os vizinhos cruzados e consulta por busca binária se o par ((c_2,r_2)) também está presente.

## Resultados

- Caminhos simples de comprimento três: 188.735.227.
- Pares distintos de extremos: 41.436.748.
- Pares não ordenados de pares de extremos com ambas as arestas cruzadas: **747.421.394**.
- Pares de extremos que participam de ao menos uma junção: 29.625.682.

Comparação com CZ.3-D:

- Candidatos ponderados de junção de caminhos individuais: 37.906.449.566.
- Junções entre pares distintos de extremos: 747.421.394.
- Redução aproximada: fator 50,71.

## Validação e auditoria

- CI: `49734347694`, job `153207703905`, conclusão `success`.
- Artefato: `borromean-stage583cz3h-distinct-endpoint-pair-joins`, ID `16969970054`.
- SHA-256 do ZIP: `c402fa5b8692f330af16fc44a4495bb5acf5678356f1f8e06a572b3ea6ab56b9`.
- SHA-256 do JSON: `a99df7ca3c835426aaec1382f87a6b78ea27383fbf094f2e031161e2a7531c9e`.

A tentativa de reproduzir independentemente o censo integral no ambiente local excedeu 15 minutos e foi interrompida sem resultado. Portanto, não se afirma validação independente em escala integral nesta etapa; o resultado está apoiado na CI, no hash da fonte e na inspeção do artefato.

## Consequência

A compressão por pares de extremos reduz significativamente o universo de junções: de 37,9 bilhões de pares de caminhos ponderados para 747,4 milhões de pares de pares de extremos. Ainda assim, 747 milhões é um conjunto grande e contém candidatos que podem não possuir caminhos internamente disjuntos.

A próxima etapa precisa calcular, para cada junção, o número de pares de caminhos internamente disjuntos, usando a inclusão-exclusão da etapa CZ.3-F. Não se deve identificar este censo de junções com ciclos simples de comprimento oito.

## Limites

A etapa não impõe disjunção dos vértices internos dos dois caminhos. Logo, 747.421.394 não é o número de ciclos de comprimento oito, nem sequer o número de decomposições válidas. Nenhuma contagem global (C_8) foi obtida. A estrutura é do grafo de incidência sem rótulos e não é invariante de nó ou enlace.
