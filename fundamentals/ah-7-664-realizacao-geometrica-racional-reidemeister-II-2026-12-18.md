# AH.7.664 — realização geométrica racional de Reidemeister II

**Data:** 18/12/2026  
**Branch:** \`main\`

## 1. Objetivo

Generalizar o certificado geométrico local da AH.7.663 para o movimento R2. Construímos duas strands poligonais dentro de um retângulo, com quatro attachments marcados, exterior fixo e aritmética racional exata.

## 2. Disco e attachments

O disco local é
\[
D=[-2,2]\times[-2,2].
\]
Os quatro attachments são
\[
P_- =(-2,0),\quad P_+=(2,0),\quad
Q_-=(-2,-1),\quad Q_+=(2,-1).
\]
São distintos e pertencem à fronteira do retângulo.

O exterior é composto pelos quatro segmentos que prolongam cada attachment horizontalmente para fora do disco. O certificado exige que cada segmento exterior encontre o disco apenas em seu porto marcado.

## 3. Configuração anterior

As strands são disjuntas:
\[
P:\ (-2,0)\to(0,0)\to(2,0),
\]
\[
Q:\ (-2,-1)\to(2,-1).
\]
A subdivisão de \(P\) em \(x=0\) é deliberada: ela permite que os dois crossings posteriores pertençam a segmentos distintos de \(P\), tornando explícita a fronteira do bigon no modelo poligonal.

## 4. Configuração posterior

Mantemos \(P\) e substituímos \(Q\) por
\[
Q:\ (-2,-1)\to(-1,1)\to(1,1)\to(2,-1).
\]

As duas interseções próprias são:
\[
X_1=(-\tfrac32,0),\qquad
X_2=(\tfrac32,0).
\]
A strand \(P\) é over nos dois crossings; \(Q\) é under nos dois.

Com a convenção do determinante orientado implementada no verificador:
\[
\det(v_P,v_{Q,1})>0,\qquad
\det(v_P,v_{Q,2})<0.
\]
Logo, os sinais geométricos são opostos, como exige o cancelamento R2 para strands orientadas com a mesma atribuição over/under.

O bigon é delimitado pelo subarco de \(P\) entre \(X_1,X_2\) e pelo subarco de \(Q\) entre os mesmos pontos. Sua área é não nula.

## 5. Implementação

Criados:
- \`scripts/verify_reidemeister_r2_geometry.py\`
- \`scripts/tests/test_reidemeister_r2_geometry.py\`

O verificador usa \`fractions.Fraction\` e checa:
1. retângulo não degenerado e quatro attachments distintos na fronteira;
2. endpoints corretos e vértices interiores dos patches dentro do disco;
3. simplicidade individual de cada strand;
4. exterior idêntico antes/depois e restrito aos quatro portos;
5. ausência de cruzamentos mútuos antes;
6. exatamente dois crossings próprios depois;
7. localização dos crossings no interior do disco;
8. uma mesma strand over nos dois crossings;
9. determinantes orientados não nulos e de sinais opostos;
10. bigon de área não nula.

O workflow de CI foi atualizado para executar os testes R2 junto às suítes anteriores.

## 6. Limites

O certificado demonstra a configuração diagramática poligonal R2 com coordenadas racionais, crossing data e exterior fixo. A identificação do par como movimento R2 usa o teorema de Reidemeister.

O programa não fornece uma família parametrizada de isotopias ambiente, nem resolve isotopia de tangles gerais. A convenção de sinal aqui é o sinal do determinante entre tangentes orientadas over/under; sua tradução para outras convenções de sinais de crossing deve ser explicitada antes de comparar invariantes algébricos.

A implementação atual exige que a mesma strand seja over nos dois crossings. Isso é uma escolha de normalização da configuração R2, não uma afirmação de que todas as apresentações visuais do movimento tenham essa aparência sem rotação/reflexão do patch.

## 7. Conclusão

A AH.7.664 fornece uma realização geométrica racional do bigon R2, com dois crossings próprios de sinais opostos, exterior preservado e quatro attachments identificados.

A CI do workflow **Verify oriented tangle transcription #48** foi aprovada: execução `50207436036`, job `154843308058`, com `Ran 53 tests` e `OK`; job concluído com `success`. A suíte inclui um teste que rejeita retrocesso colinear em segmentos adjacentes. A próxima etapa poderá unificar as estruturas R1/R2 e iniciar a construção geométrica de R3.

G2 permanece sem homologação geométrica independente.
