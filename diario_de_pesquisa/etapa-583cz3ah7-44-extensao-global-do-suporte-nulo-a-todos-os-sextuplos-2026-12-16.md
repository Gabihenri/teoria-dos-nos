# Etapa 583-CZ.3-AH.7.44 — extensão global do suporte nulo a todos os sextuplos

**Data:** 16/12/2026  
**Estado:** PROTOCOLO REGISTRADO — execução pendente; não homologada.

## Motivação

A AH.7.43 demonstrou que nove classes têm massa exatamente zero em {2,3}. Se um sextuplo Q contém qualquer uma dessas classes, a variável de exclusão correspondente não altera R(E) e a sexta diferença cancela em pares para qualquer célula classe–palavra válida. A consequência é global: entre as 74.613 combinações de seis classes, apenas sextuplos formados inteiramente pelas 13 classes com massa positiva em {2,3} podem apresentar I6 não nulo.

## Objetivos

1. Particionar exatamente o universo de 74.613 sextuplos em Q que contêm pelo menos uma das nove classes de massa nula em {2,3} e Q inteiramente contidos nas 13 classes ativas.
2. Confirmar:
\[
\binom{22}{6}=74.613,\qquad
\binom{13}{6}=1.716,\qquad
74.613-1.716=72.897.
\]
3. Cruzar a partição com o censo integral AH.7.35, verificando se todos os 72.897 sextuplos forçados a zero em {2,3} apresentam apenas resíduos de ponto flutuante abaixo de 10^-10.
4. Confirmar que todos os 45 sextuplos acima de 0,01 bit e os dois acima de 0,1 bit em {2,3} pertencem ao universo de 1.716 sextuplos ativos.
5. Comparar a mesma partição em {1,4}, onde as nove classes têm massa positiva e não existe cancelamento forçado por variável inativa.
6. Formular a consequência global com escopo exato: em {2,3}, qualquer I6 não nulo só pode ocorrer em sextuplos contidos nas 13 classes ativas.

## Método e controles

Os artefatos AH.7.35 e AH.7.43 serão validados por SHA-256. A lista `all_sextuple_scenarios` será verificada como bijeção com todas as combinações de seis entre as 22 classes. A partição combinatória será calculada independentemente e reconciliada com o censo.

A nulidade dos 72.897 sextuplos em {2,3} decorre da prova geral de cancelamento pareado AH.7.43, não de um limiar numérico. Os resíduos AH.7.35 serão usados apenas como verificação computacional da previsão exata. Em {1,4}, a mesma partição é comparativa, não uma previsão de nulidade.

## Critério de conclusão

A etapa só poderá ser homologada após:
- validação da bijeção de 74.613 sextuplos;
- reconciliação exata da contagem 72.897 + 1.716;
- verificação dos máximos e limiares de AH.7.35;
- testes sintéticos combinatórios;
- CI aprovada e artefato baixado/conferido por SHA-256.

## Limites interpretativos

A conclusão é uma restrição combinatória exata para a função I6 e a holonomia {2,3}, condicionada às nove classes com massa nula identificadas. Não implica invariância por isotopia, causalidade topológica ou universalidade fora do conjunto de classes e da definição de R deste estudo.
