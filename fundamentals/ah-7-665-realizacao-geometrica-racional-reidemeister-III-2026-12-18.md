# AH.7.665 — realização geométrica racional de Reidemeister III

**Data:** 18/12/2026  
**Branch:** \`main\`

## 1. Objetivo

Construir uma realização poligonal racional do movimento R3 em forma de tranças. A relação geométrica a representar é a relação de Yang–Baxter para três strands:
\[
\sigma_1\sigma_2\sigma_1=\sigma_2\sigma_1\sigma_2.
\]
A igualdade aqui é usada como modelo combinatório do movimento local; a certificação computacional verifica os diagramas concretos e seus dados de cruzamento.

## 2. Disco e coordenadas

Usamos o retângulo
\[
D=[-2,2]\times[0,6].
\]
A coordenada vertical é o parâmetro de orientação das strands, crescente de 0 a 6. As três strands são rotuladas \(A,B,C\). Os attachments inferiores são, respectivamente,
\[
A=(-1,0),\quad B=(0,0),\quad C=(1,0),
\]
e os superiores são
\[
A=(1,6),\quad B=(0,6),\quad C=(-1,6).
\]
As extensões exteriores verticais em cada extremo são mantidas fixas por strand.

## 3. Configuração anterior: \(\sigma_1\sigma_2\sigma_1\)

Os vértices poligonais são:
\[
\begin{aligned}
A &: (-1,0)\to(0,2)\to(1,4)\to(1,6),\\
B &: (0,0)\to(-1,2)\to(-1,4)\to(0,6),\\
C &: (1,0)\to(1,2)\to(0,4)\to(-1,6).
\end{aligned}
\]
Há um cruzamento próprio por par de strands, em alturas 1, 3 e 5, respectivamente. Os pares são AB, AC e BC.

## 4. Configuração posterior: \(\sigma_2\sigma_1\sigma_2\)

\[
\begin{aligned}
A &: (-1,0)\to(-1,2)\to(0,4)\to(1,6),\\
B &: (0,0)\to(1,2)\to(1,4)\to(0,6),\\
C &: (1,0)\to(0,2)\to(-1,4)\to(-1,6).
\end{aligned}
\]
Novamente, cada par rotulado cruza exatamente uma vez. As alturas dos crossings mudam, como esperado, mas os pares de strands que se cruzam permanecem AB, AC e BC.

## 5. Dados over/under e sinais

A atribuição de sobreposição é fixa por par:
\[
A>B,\qquad A>C,\qquad B>C.
\]
Ou seja, A é over em AB e AC; B é over em BC. Nos dois diagramas, os determinantes orientados calculados com a tangente over primeiro e a tangente under depois são:
\[
\operatorname{sgn}\det(v_{\rm over},v_{\rm under})=
(+1,+1,+1)
\]
na ordem AB, AC, BC.

Assim, a transformação preserva a identidade dos três pares que cruzam, a strand over em cada par e os sinais orientados. A ordem dos crossings ao longo de cada strand é a que muda no movimento R3.

## 6. Implementação

Criados:
- \`scripts/verify_reidemeister_r3_geometry.py\`
- \`scripts/tests/test_reidemeister_r3_geometry.py\`

O certificado usa \`fractions.Fraction\` e verifica:
1. exatamente três strands rotuladas A, B e C;
2. attachments correspondentes antes/depois;
3. exterior endpoint-wise inalterado;
4. caminhos poligonais simples e não degenerados;
5. exatamente um cruzamento próprio por par em cada configuração;
6. crossings estritamente internos ao disco;
7. a mesma strand over em cada par;
8. preservação dos sinais dos determinantes orientados.

A função \`r3_crossing_data\` retorna as coordenadas racionais dos crossings; \`r3_crossing_signs\` retorna os sinais por par. O workflow de CI foi ampliado para executar os testes R3.

## 7. Escopo e limites

O resultado é um certificado de duas configurações poligonais concretas que exibem o padrão combinatório e geométrico de R3. A relação de tranças fornece a identificação topológica usual do movimento local.

O verificador não constrói uma isotopia ambiente parametrizada, não decide equivalência de tangles arbitrários e não certifica automaticamente a transcrição de diagramas históricos ou de G2. A condição de preservação de sinais é necessária e foi checada exatamente; ela não substitui a identificação local dos três ramos e de sua ordem cíclica em uma transcrição geral.

## 8. Conclusão provisória

A AH.7.665 constrói um candidato explícito de R3 com três strands, três crossings e coordenadas inteiras (portanto racionais), preservando attachments, exterior, pares de cruzamento, dados over/under e sinais.

A CI do workflow **Verify oriented tangle transcription #53** foi aprovada: execução `50207824521`, job `154844622094`, com `Ran 59 tests` e `OK`; job concluído com `success`. A suíte inclui rejeição de attachments fora da fronteira do disco. A etapa seguinte deverá fazer auditoria cruzada R1/R2/R3: interface comum de patches, invariantes preservados e limitações comparadas. G2 continua sem homologação geométrica independente.
