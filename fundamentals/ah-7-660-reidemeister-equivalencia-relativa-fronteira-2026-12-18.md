# AH.7.660 — movimentos de Reidemeister e equivalência relativa à fronteira

**Data:** 18/12/2026  
**Branch:** \`main\`

## 1. Questão matemática

A AH.7.659 estabelece quando um sistema de rotações admite realização no disco. Isso não determina quando duas realizações representam o mesmo tangle. A equivalência topológica exige comparar diagramas por transformações que preservem a classe de isotopia relativa à fronteira.

## 2. Teorema de Reidemeister — versão relativa

Para diagramas regulares de tangles tame em um disco, com extremos marcados e mantidos fixos na fronteira, a equivalência por isotopia ambiente relativa à fronteira corresponde à existência de uma sequência finita de movimentos de Reidemeister I, II e III realizados no interior do disco, desde que:
- os diagramas sejam projeções regulares genéricas, com crossings transversais duplos e sem singularidades adicionais;
- a isotopia mantenha os extremos e a parametrização/identificação dos portos fixos;
- a sequência de projeções genéricas seja escolhida sem eventos na fronteira;
- em diagramas orientados, cada movimento respeite a orientação das strands e os dados over/under.

A formulação relativa é a versão com fronteira fixa do teorema clássico. O enunciado não se aplica automaticamente a transcrições combinatórias abstratas sem uma realização diagramática.

## 3. Os três movimentos

### R1 — torção local

Um arco adquire ou perde um único crossing por criação/remoção de um pequeno laço. O número de crossings varia em \(+1\) ou \(-1\). O movimento ocorre em uma região cuja fronteira encontra o diagrama em dois pontos.

### R2 — criação/remoção de par

Dois trechos de strand passam a cruzar duas vezes ou deixam de fazê-lo. O número de crossings varia em \(+2\) ou \(-2\). Para diagramas orientados, o par criado tem sinais opostos, sob a convenção usual de sinal de crossing.

### R3 — passagem de strand

Uma strand passa por cima ou por baixo de um crossing formado por outras duas strands. O número de crossings permanece constante. O movimento reorganiza a ordem local de três crossings e preserva os dados de crossing correspondentes.

Em todos os casos, o patch é substituído dentro de um disco local, mantendo fixa a forma como o patch se conecta ao exterior.

## 4. Invariantes necessários para equivalência relativa

Uma sequência de movimentos no interior do disco preserva:
- a ordem cíclica marcada dos portos;
- a orientação de entrada/saída em cada porto;
- a conectividade orientada entre portos;
- o número de componentes fechadas;
- a classe de isotopia relativa à fronteira.

Os primeiros quatro itens são verificações combinatórias necessárias no modelo atual. Não são, isoladamente, suficientes para equivalência.

## 5. Filtro computacional implementado

Foi criado \`scripts/verify_reidemeister_candidates.py\`, com a função \`reidemeister_candidate_errors(move_type, initial, final)\`.

Ela verifica:
1. validade das duas transcrições;
2. compatibilidade relativa à fronteira via \`relative_boundary_errors\`;
3. variação do número de crossings compatível com o tipo declarado:
   - R1: \(\Delta n\in\{-1,+1\}\);
   - R2: \(\Delta n\in\{-2,+2\}\);
   - R3: \(\Delta n=0\).

O módulo é deliberadamente um **filtro de condições necessárias**, não um reconhecedor de movimentos. Uma saída vazia significa apenas que a proposta não foi eliminada por essas condições globais.

## 6. Por que ainda não há certificado de movimento

O modelo \`OrientedTangle\` registra crossings, rotação cíclica, pares over/under, sinais e incidências orientadas. Ele não registra:
- uma incorporação geométrica explícita do diagrama no disco;
- um disco local candidato e sua fronteira de interseção com o diagrama;
- a ordem dos pontos de attachment do patch na fronteira do disco local;
- a correspondência entre os trechos externos antes/depois;
- uma isotopia explícita entre os dois patches.

Sem esses dados, verificar apenas \(\Delta n\) e as assinaturas de fronteira não certifica que a diferença está confinada a um patch R1/R2/R3. Por isso, a função não se chama \`verify_reidemeister_move\` e não declara equivalência topológica.

## 7. Testes

A suíte nova \`scripts/tests/test_reidemeister_candidates.py\` verifica:
- aceitação do caso R3 trivial como candidato, sem afirmar que ocorreu um movimento não trivial;
- rejeição de variação de crossings incompatível com R1;
- rejeição de transcrição inválida;
- rejeição de tipo de movimento não suportado.

A suíte foi integrada ao workflow de transcrição orientada, para executar junto com os testes existentes.

## 8. Próxima exigência para um certificado genuíno

O próximo desenvolvimento deverá introduzir uma representação explícita de patches locais:
1. disco local orientado com pontos de attachment ordenados;
2. grafo/diagrama planar local antes e depois;
3. correspondência fixa dos extremos do patch;
4. padrões locais R1, R2 e R3 reconhecidos por rotação, orientação e over/under;
5. prova ou algoritmo validado de que o exterior é idêntico e que a substituição local é um dos três movimentos.

Somente após isso poderemos produzir certificados verificáveis de sequências de Reidemeister. A equivalência por isotopia continua não decidida pelo filtro desta etapa.

## Conclusão

A AH.7.660 estabelece o quadro teórico relativo à fronteira e implementa uma primeira camada de rejeição de candidatos impossíveis. O projeto não afirma ainda reconhecer movimentos de Reidemeister nem decidir equivalência entre tangles. A etapa seguinte deve construir os certificados locais sem ultrapassar os dados disponíveis.


## CI

- Workflow de transcrição orientada **#35**, execução `50206361356`, job `154839703270`: **30 testes aprovados** (`Ran 30 tests`, `OK`), incluindo os três testes do filtro de candidatos de Reidemeister.
- A primeira execução #34 identificou uma expectativa incorreta em uma asserção do teste R2; a asserção foi corrigida para verificar a rejeição pela variação do número de crossings. A execução #35 confirmou a correção.

G2 permanece sem homologação geométrica independente.
