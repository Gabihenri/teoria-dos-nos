# AH.7.469 — reconstrução combinatória de diagramas fechados

## Objetivo
Conectar as decorações locais de AH.7.468 por arcos orientados e reconstruir as componentes e a palavra de Gauss assinada do diagrama fechado.

## Esquema
O documento contém:
- `crossings`: registros locais de AH.7.468 (quatro darts cíclicos, pares over/under, dart de saída em cada passagem e sinal);
- `arcs`: cada arco liga um dart de saída de um cruzamento a um dart de entrada de outro cruzamento. Cada dart deve ocorrer como endpoint exatamente uma vez.

Não há `boundary_ports`: esta etapa trata apenas de diagramas fechados. Tanglas com fronteira continuam no esquema genérico de conectividade e não são aceitos silenciosamente como links fechados.

## Reconstrução
Em cada cruzamento, a passagem orientada leva o dart de entrada ao dart de saída do mesmo par over ou under. Em seguida, o arco leva esse dart de saída ao dart de entrada do cruzamento seguinte. A composição dessas duas operações é uma permutação dos darts de entrada. Suas órbitas são as componentes orientadas fechadas.

Cada visita produz a letra (crossing ID, O/U, sinal). A saída inclui também entry/exit darts para auditoria. A palavra de cada componente é rotacionada para uma apresentação determinística por rótulos; componentes são ordenadas lexicograficamente. Essa normalização é apenas serialização: não identifica diagramas sob relabeling arbitrário, Reidemeister ou isotopia.

## Certificados e limites
O verificador checa:
1. validade local de cada cruzamento pela convenção AH.7.468;
2. unicidade de IDs e cobertura exata de todos os darts por arcos;
3. direção OUT→IN em cada arco;
4. continuidade de orientação em cada passagem;
5. fechamento e cobertura das órbitas, com exatamente duas visitas por cruzamento.

A palavra de Gauss é uma reconstrução combinatória dos dados fornecidos. Não é uma transcrição da figura G2, não demonstra que os dados representam uma projeção planar geometricamente realizável e não certifica equivalência por movimentos Reidemeister. Nenhuma fixture foi derivada de Carmi–Cohen ou de Barnett.
