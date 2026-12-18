# AH.7.654 — sinais de crossing não determinam a classe relativa à fronteira

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Pergunta

A identidade algébrica do produto dos sinais demonstrada em AH.7.653, ou mesmo o vetor completo de sinais, é suficiente para certificar que duas apresentações de um tangle representam o mesmo movimento de Reidemeister III ou a mesma classe por isotopia relativa à fronteira?

## Resultado

Não. Os sinais são dados locais associados aos crossings; eles não codificam, por si sós, a conectividade das strands entre os portos. A distinção pode ser demonstrada em uma transcrição combinatória mínima com um crossing.

Considere a transcrição inicial com portos na ordem cíclica `(N,E,S,W)`, rotação local `(a,b,c,d)), par over `(a,c)` e sinal (+1). Os arcos são:
- (N\to a\), (b\to E);
- (c\to S\), (W\to d).

A continuação pelas metades opostas fornece a conectividade orientada:
[
(N,S), (W,E).
]

Na segunda transcrição, preservam-se os mesmos quatro portos, a mesma orientação nos portos e o mesmo sinal (+1), mas altera-se a rotação para `(a,c,b,d)) e o par over para `(a,b)`. Com os mesmos arcos, a conectividade passa a:
[
(N,E), (W,S).
]

Logo:
- vetor de sinais inicial = vetor de sinais final = ((+1));
- assinatura de orientação dos portos é a mesma;
- assinatura de conectividade porto–porto é diferente.

A diferença de conectividade é uma obstrução necessária à isotopia relativa à fronteira: uma isotopia que fixa a fronteira não pode trocar o emparelhamento dos extremos.

## Verificação computacional

Foi acrescentado o teste `test_crossing_signs_alone_do_not_determine_relative_boundary_class` em `scripts/tests/test_oriented_tangle_transcription.py`. Ele verifica simultaneamente:
1. igualdade dos vetores de sinais;
2. igualdade da assinatura de orientação dos portos;
3. desigualdade da conectividade porto–porto;
4. rejeição pelo comparador `relative_boundary_errors`.

**Limite importante:** este é um contraexemplo no nível das transcrições combinatórias aceitas por `validate_tangle`. A segunda rotação não foi certificada aqui como uma embedding planar no disco com a ordem de fronteira fixada. Portanto, não se afirma que ambas sejam diagramas planares admissíveis de um mesmo R3. O resultado basta para mostrar que sinais (mesmo acompanhados apenas das orientações dos extremos) não determinam a conectividade; a certificação planar exige dados adicionais.

## Hierarquia de dados para um certificado R3

Um certificado auditável precisa manter separados:
1. incidência dos darts e emparelhamento de cada strand;
2. rotação cíclica local em cada crossing;
3. ordem cíclica marcada dos portos na fronteira;
4. conectividade porto–porto e componentes fechadas;
5. informação over/under e sinais calculados segundo uma convenção explícita;
6. realizabilidade planar no disco;
7. sequência de movimentos locais ou prova de isotopia relativa à fronteira.

Os itens 1–5 são dados combinatórios/diagramáticos. O teste de planarity verifica uma condição de realizabilidade para a rotação fornecida. As assinaturas de fronteira e contagem de componentes são obstruções necessárias, não critérios suficientes de isotopia. A demonstração de AH.7.653 continua válida como identidade algébrica, mas não substitui nenhum dos níveis estruturais acima.

## Estado da homologação

- Commit do teste: `f737bdb5ac819b195dd0c75e2f15d0de3bb003b1`.
- CI específica de transcrição orientada: workflow #25, execução `50204930390`, job `verify` (`154834966228`): **success**, 17 testes aprovados, incluindo o novo teste discriminante.
- Nenhuma conclusão nova sobre G2: a figura não foi transcrita independentemente nesta etapa; G2 continua sem homologação geométrica.

## Próximo problema

Construir um critério de equivalência combinatória mais forte para tangles no disco: comparar sistemas de rotação marcados, conectividade, over/under e componentes, e determinar quais dados ainda deixam apresentações não equivalentes. Só depois disso testar a suficiência do certificado em uma sequência explícita de movimentos Reidemeister.
