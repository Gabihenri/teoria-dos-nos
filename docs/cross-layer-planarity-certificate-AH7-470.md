# AH.7.470 — certificado de consistência entre camadas

## Objetivo
Verificar, num único objeto finito, a compatibilidade entre (i) o mapa combinatório da projeção, (ii) as decorações over/under e orientações locais, (iii) os arcos orientados e (iv) as componentes fechadas reconstruídas em AH.7.469.

## Definição do certificado
O mapa é dado por uma rotação cíclica de quatro darts em cada vértice de cruzamento e pelo emparelhamento α dos darts em arestas. Cada arco orientado deve emparelhar exatamente os mesmos dois darts que uma aresta não orientada do mapa. A rotação em cada vértice deve coincidir, até deslocamento cíclico, com a ordem local da decoração AH.7.468; reflexão não é permitida.

Calculam-se as caminhadas faciais por φ=σ∘α. Em cada componente conexa, calcula-se χ=V-E+F e o gênero orientável g=(2-χ)/2. O certificado exige g=0 em todas as componentes. Em seguida, reconstrói-se o diagrama fechado com AH.7.469 e compara-se a cobertura de crossings e componentes.

## Interpretação
Este teste prova que os dados finitos fornecidos formam um mapa combinatório orientado planar, com decoração local e fluxo de arcos internamente compatíveis. Não prova que uma leitura visual da fonte esteja correta. Não é critério de equivalência Reidemeister nem prova de isotopia entre diagramas diferentes.

## Codificação
A saída inclui as componentes orientadas e palavras de Gauss assinadas de AH.7.469, mais os face walks e dados de Euler. Não se emite um código PD canônico nesta etapa: a ordenação de entradas de PD depende de convenções de orientação e de crossing local que precisam ser comparadas explicitamente com uma fonte de referência. Também não se usa a paridade simples de Gauss como critério suficiente de realizabilidade.

## Fixtures
Fixtures sintéticas, sem vínculo com Carmi–Cohen, Barnett ou a figura G2. Um caso planar válido e mutações adversariais para rotação refletida, aresta de mapa ausente, mapa de gênero positivo e crossing decoration inconsistente.
