# Etapa 568 — compatibilidade entre orientação, código de Gauss e simetria C3 — 15/12/2026

## Objetivo

Determinar quais escolhas de orientação das quatro componentes (L1,L2,L3,A) preservam a simetria cíclica de deck C3 como simetria do enlace orientado. Cruzamos a matriz de ligação da Etapa 366, o código de Gauss assinado da Etapa 368 e a lei de mudança de orientação da Etapa 567.

## 1. Ação cíclica

A permutação de componentes é L1→L2→L3→L1, com A fixa. No diagrama de Gauss, os cruzamentos seguem duas órbitas:
- C1→C2→C3→C1 (sinais base −1);
- C4→C5→C6→C4 (sinais base +1).

A transformação preserva os papéis O/U. O verificador confirma que as incidências e os sinais das palavras da Etapa 368 são transportados exatamente por essa ação.

## 2. Orientações e matriz

Para e_i∈{±1}, a matriz orientada é Λ'=DΛD. A compatibilidade C3 exige que a matriz transformada seja invariável pela permutação cíclica. Como lk(L_i,A)=e_i e_A na matriz transformada, isso ocorre exatamente quando
\[
e_{L_1}=e_{L_2}=e_{L_3},
\]
sem restrição adicional sobre e_A.

Há 16 escolhas de orientação das quatro componentes. Exatamente quatro preservam a marcação orientada C3: as duas escolhas comuns para L1,L2,L3, combinadas com as duas escolhas independentes para A. As outras 12 quebram a simetria do enlace orientado.

## 3. Ação assinada em H1

Na base de meridianos reorientados, a matriz da ação é conjugada pela matriz diagonal D:
\[
Q=D^{-1}PD=DPD,
\]
pois D^{-1}=D. A conjugação preserva a ordem: Q³=I para todas as 16 escolhas. Portanto, mesmo quando a marcação orientada não é C3-invariante, a ação algébrica conjugada continua sendo uma ação de ordem três. Não se deve confundir a existência da ação conjugada com a preservação da orientação escolhida em cada componente.

## 4. Compatibilidade com o código de Gauss

Para cada cruzamento intercomponente entre L_i e L_j, a reorientação multiplica seu sinal por e_i e_j. O código assinado permanece equivariamente transportado pela permutação C3 exatamente quando e_L1=e_L2=e_L3. O verificador compara evento por evento:
- componente de origem e componente de destino;
- rótulo de cruzamento na órbita;
- papel over/under;
- sinal assinado.

A condição obtida coincide com a da matriz integral de ligação.

## 5. Resultado

Foram verificadas as 16 orientações possíveis. Resultado:
- 4 preservam a simetria C3 do enlace orientado;
- 12 quebram essa simetria;
- as 16 mantêm uma ação assinada conjugada de ordem três em H1;
- a matriz de ligação e o código de Gauss concordam na classificação.

## 6. Limites

- O código de Gauss da Etapa 368 inclui apenas L1,L2,L3; o eixo A aparece na matriz de ligação, mas não no diagrama assinado.
- O resultado é combinatório e de H1; não prova isotopia ambiente equivariante nem levantamento ao grupo não abeliano e aos sistemas periféricos completos.
- A permutação dos rótulos de cruzamento é validada para o diagrama fixado, não por um algoritmo geral de automorfismos de diagramas.

## Conclusão

A marcação orientada preserva C3 precisamente quando as três componentes Borromeanas têm orientações concordantes; a orientação do eixo A é independente. Essa condição é detectada de forma independente pela matriz de ligação e pelo código de Gauss assinado. A ação conjugada em H1 permanece de ordem três mesmo nas escolhas que quebram a simetria da marcação orientada.

## Próxima etapa

Etapa 569: investigar se a compatibilidade C3 identificada em H1 e nos códigos de Gauss pode ser levantada às apresentações não abelianas de Wirtinger e aos pares periféricos (meridiano, longitude), retomando explicitamente as lacunas das Etapas 412 e 421.

## Homologação

CI aprovada: execução `49630601150`, job `verify` concluído com `success`; o verificador e a checagem independente do certificado passaram. A primeira execução encontrou um erro de indexação na construção da matriz assinada de deck; a indexação foi corrigida e a execução final confirmou os resultados.
