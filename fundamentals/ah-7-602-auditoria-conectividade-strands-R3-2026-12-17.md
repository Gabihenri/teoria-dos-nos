# AH.7.602 — auditoria estrutural da fixture planar R3

**Data:** 17/12/2026  
**Escopo:** auditoria crítica do verificador e da fixture AH.7.601.  
**Status:** correção estrutural publicada; testes/CI não confirmados. A fixture continua sem prova de ser um movimento R3 geométrico.

## 1. Auditoria: lacuna encontrada

A inspeção do código AH.7.601 identificou que a igualdade dos rótulos de strand nas extremidades de cada aresta não era suficiente para garantir que cada strand fosse, de fato, um único arco que liga seus dois portos e atravessa os dois crossings incidentes.

Sem uma verificação de conectividade por strand, uma descrição poderia decompor uma strand em componentes desconexas — por exemplo, pequenos componentes fechados junto a crossings e uma aresta separada ligando os portos — e ainda satisfazer parte das verificações locais de rótulos.

Isso é uma falha relevante: a noção de três strands atravessando dois crossings cada exige três caminhos port-to-port conectados, não apenas rótulos locais consistentes.

## 2. Correção implementada

Em `scripts/verify_r3_planar_embedding.py`, para cada strand A, B e C, o verificador agora:
- constrói o subgrafo formado pelos seus dois vértices de crossing e dois portos;
- exige exatamente esses quatro vértices;
- exige grau um nos dois portos e grau dois nos crossings;
- exige que o subgrafo seja conexo.

Foi acrescentado em `tests/test_verify_r3_planar_embedding.py` um teste adversarial que substitui as conexões de uma strand por componentes desconexas, preservando os rótulos de strand nos darts. O teste exige rejeição explícita por falta de caminho conectado.

## 3. Reclassificação do resultado

A fixture AH.7.601 deve ser descrita com precisão como **par sintético de mapas planares com três crossings e seis portos, sujeito a verificações combinatórias**.

Ainda não foi demonstrado que:
1. as duas rotações são obtidas de uma deformação contínua local de três arcos;
2. essa deformação é exatamente um movimento de Reidemeister III;
3. a fronteira do disco permanece fixa durante a deformação;
4. a atribuição de sinais é compatível com uma convenção orientada explicitamente calibrada;
5. a figura G2 possui a mesma incorporação combinatória.

Portanto, o nome técnico da classe `PlanarR3Certificate` é mais forte do que a evidência matemática atual permite. Nesta etapa não renomeamos a API para evitar quebra silenciosa de consumidores; a documentação e o parecer científico, porém, não concedem certificação R3 à fixture.

## 4. Resultado e limitações

A nova checagem fecha uma lacuna de conectividade das strands. Ela não resolve a questão geométrica principal. Não houve execução local confirmada nem CI homologada; os testes são artefatos escritos, não resultados de execução.

A fixture não deve ser usada como evidência da validade dos movimentos extremos da reconstrução G2.

## 5. Próxima etapa — AH.7.603

O próximo avanço deve abandonar a tentativa de inferir um filme R3 apenas da diferença entre duas rotações. Construir uma parametrização explícita de três arcos em um disco, com seis pontos de fronteira fixos e uma família contínua de projeções, identificar o instante genérico em que uma strand atravessa o crossing das outras duas e derivar daí os dados combinatórios antes/depois.

Se essa construção não for produzida e verificada, manter o par AH.7.601 como exemplo combinatório, não como fixture de R3.
