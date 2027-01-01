# AH.7.879 — isomorfismo combinatório marcado dos grafos Before/After

**Data:** 01/01/2027  
**Estado:** verificador e CI adicionados; homologação pendente.

A AH.878 extraiu os dois grafos planares completos, ambos com 15 vértices, 15 arestas e três vértices de cruzamento de grau 4. A AH.879 testa uma condição mais forte: existência de isomorfismo que preserve simultaneamente os extremos rotulados (L_A,R_A,L_B,R_B,L_C,R_C), os fios A/B/C, os rótulos dos cruzamentos AB/AC/BC e a orientação de cada fio do extremo L ao extremo R.

O teste calcula as interseções com aritmética racional, localiza cada cruzamento na parametrização PL de cada fio e extrai a palavra ordenada de vértices marcados em cada caminho. Em seguida, compara as sequências e as arestas marcadas entre os painéis.

**Critério:** um isomorfismo que preserve todos esses dados precisa preservar, em cada fio orientado, a ordem dos dois cruzamentos rotulados e, portanto, as adjacências entre vértices consecutivos.

**Limite:** um resultado negativo refuta apenas essa noção estrita de isomorfismo planar marcado. Não contradiz o movimento de Reidemeister III, que é realizado por isotopia ambiente tridimensional; tampouco decide a existência de um homeomorfismo de discos com marcações mais fracas ou uma isotopia relativa à fronteira para o TN-V-008.

Verificador: `verificadores/tn_v_008_marked_graph_isomorphism.py`. Workflow: `.github/workflows/tn-v-008-marked-graph-isomorphism.yml`.
