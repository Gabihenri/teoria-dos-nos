# AH.7.879 — isomorfismo combinatório marcado dos grafos Before/After

**Data:** 01/01/2027  
**Estado:** homologada como certificado negativo específico; CI `53212325699` (success).

A AH.878 extraiu os dois grafos planares completos, ambos com 15 vértices, 15 arestas e três vértices de cruzamento de grau 4. A AH.879 testa uma condição mais forte: existência de isomorfismo que preserve simultaneamente os extremos rotulados (L_A,R_A,L_B,R_B,L_C,R_C), os fios A/B/C, os rótulos dos cruzamentos AB/AC/BC e a orientação de cada fio do extremo L ao extremo R.

O teste calcula as interseções com aritmética racional, localiza cada cruzamento na parametrização PL de cada fio e extrai a palavra ordenada de vértices marcados em cada caminho. Em seguida, compara as sequências e as arestas marcadas entre os painéis.

**Critério:** um isomorfismo que preserve todos esses dados precisa preservar, em cada fio orientado, a ordem dos dois cruzamentos rotulados e, portanto, as adjacências entre vértices consecutivos.

**Limite:** um resultado negativo refuta apenas essa noção estrita de isomorfismo planar marcado. Não contradiz o movimento de Reidemeister III, que é realizado por isotopia ambiente tridimensional; tampouco decide a existência de um homeomorfismo de discos com marcações mais fracas ou uma isotopia relativa à fronteira para o TN-V-008.

Verificador: `verificadores/tn_v_008_marked_graph_isomorphism.py`. Workflow: `.github/workflows/tn-v-008-marked-graph-isomorphism.yml`.


## Resultado da CI — 01/01/2027

CI AH.879 `53212325699`: **success**, homologando o certificado negativo para o isomorfismo marcado estrito. As palavras de vértices, lidas do extremo L ao extremo R, são:

- Before: A (L_A<AB<AC<R_A); B (L_B<AB<BC<R_B); C (L_C<BC<AC<R_C).
- After: A (L_A<AC<AB<R_A); B (L_B<BC<AB<R_B); C (L_C<AC<BC<R_C).

Em cada um dos três fios, a ordem dos dois cruzamentos se inverte. Consequentemente, as nove arestas marcadas (três por fio) mudam de incidência entre os painéis. Não existe isomorfismo de grafos que preserve simultaneamente os seis extremos nomeados, os rótulos dos fios A/B/C, as identidades dos cruzamentos AB/AC/BC e a orientação L→R de cada fio.

**Interpretação:** esta é a obstrução combinatória planar esperada para uma troca de Reidemeister III. Não contradiz uma isotopia ambiente tridimensional. Também não demonstra um homeomorfismo PL comum dos discos nem isotopia relativa à fronteira para o TN-V-008.
