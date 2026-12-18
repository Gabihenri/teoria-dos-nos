# AH.7.663 — realização geométrica racional de um movimento R1

**Data:** 18/12/2026  
**Branch:** \`main\`

## 1. Objetivo

Construir uma realização planar explícita do padrão R1, em um disco local, com coordenadas racionais e exterior idêntico antes e depois. Diferentemente da AH.7.662, esta etapa não depende apenas de uma rotação abstrata no crossing: verifica segmentos concretos e suas interseções exatas.

## 2. Disco local e attachments

Escolhemos o disco retangular
\[
D=[-\tfrac12,\tfrac52]\times[-\tfrac12,\tfrac52].
\]
Os dois attachments marcados são
\[
A=(-\tfrac12,\tfrac32),\qquad B=(\tfrac52,1).
\]

O exterior é mantido fixo:
\[
E_1=(-2,0)\to A,\qquad E_2=B\to(3,0).
\]
O verificador exige que esses segmentos encontrem o disco somente nos respectivos portos, sem entrar no interior de \(D\).

## 3. Patch antes e depois

Antes da transformação, o patch é o arco simples
\[
A\to B.
\]

Depois, o patch é a poligonal
\[
A\to(0,2)\to(2,0)\to(0,0)\to(2,2)\to B.
\]

Há exatamente um cruzamento próprio, entre os segmentos de índices 1 e 3 (indexação iniciada em zero):
\[
Q=(1,1).
\]
O laço de retorno é o triângulo
\[
Q\to(2,0)\to(0,0)\to Q,
\]
cuja área orientada é não nula. O restante do arco liga os mesmos dois attachments. O segmento de índice 1 é declarado over; o segmento de índice 3 é under.

Com a convenção geométrica explicitamente adotada no código,
\[
\operatorname{sgn}\det(v_{\rm over},v_{\rm under})=+1.
\]
Essa convenção de determinante é registrada separadamente de qualquer convenção externa de sinal de crossing.

## 4. Verificador exato

Criados:
- \`scripts/verify_reidemeister_r1_geometry.py\`
- \`scripts/tests/test_reidemeister_r1_geometry.py\`

O módulo usa \`fractions.Fraction\` e aritmética racional exata. Não usa tolerâncias de ponto flutuante.

O certificado verifica:
1. retângulo não degenerado e dois attachments na fronteira;
2. todos os vértices interiores dos patches estritamente dentro do disco;
3. igualdade dos dados do exterior antes/depois;
4. ausência de entrada do exterior no disco, por recorte exato de segmentos (Liang–Barsky racional);
5. simplicidade do arco antes;
6. exatamente um cruzamento próprio no arco depois, rejeitando contatos e degenerações;
7. cruzamento interior ao disco e escolha de uma das duas ramificações como over;
8. área não nula do monógono de retorno.

O ponto de cruzamento é calculado como fração exata e o teste esperado é \(Q=(1,1)\).

## 5. Interpretação matemática e limite

A construção fornece um par concreto de patches com:
- mesmos attachments;
- mesmo exterior;
- um arco simples antes;
- um único curl R1 depois;
- um monógono simples e isolado;
- informação over/under explícita.

Isso é uma realização geométrica racional do padrão local R1 e constitui um certificado verificável da configuração diagramática padrão. A remoção do curl é precisamente o movimento local R1 do teorema de Reidemeister.

O programa, porém, não produz uma animação ou uma família parametrizada de isotopias ambiente. Ele verifica a configuração geométrica inicial e final e as condições do patch; a identificação da transformação como R1 usa o teorema matemático de Reidemeister. Não se generaliza automaticamente a qualquer embedding, nem certifica R2/R3, isotopia de tangles completos ou G2.

## 6. Testes e CI

A suíte nova inclui:
- aceitação da realização racional;
- coordenada exata do crossing e sinal do determinante;
- rejeição de exterior alterado;
- rejeição de mais de um crossing;
- rejeição de vértice fora do disco;
- rejeição de índice over inválido.

O workflow de transcrição foi atualizado para executar os testes geométricos. A homologação desta etapa depende da conclusão do workflow e da inspeção dos logs.

## 7. Conclusão e próxima etapa

A AH.7.663 alcança a primeira realização planar racional de um patch R1 no projeto. O avanço é local e específico: R1 está representado por coordenadas e verificado por aritmética exata.

Próxima etapa: ampliar o certificado para uma representação de diagramas com múltiplos patches e correspondência explícita do exterior, e então investigar a construção equivalente para R2. Não promover a conclusão local a uma decisão geral de isotopia.

G2 permanece sem homologação geométrica independente.
