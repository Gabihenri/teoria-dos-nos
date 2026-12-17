# Etapa 583-CZ.3-AH.7.51 — certificado combinatório K4,4 dos blockers

**Data:** 16/12/2026  
**Estado:** ESTRUTURA COMBINATÓRIA EXATA IDENTIFICADA E COMPARADA; HOMOLOGAÇÃO PENDENTE DE CI E CONFERÊNCIA DO ARTEFATO.

## Questão

Explicar combinatoriamente a relação inteira encontrada em AH.7.50 para a família {2,3}, no limiar 0,1:
\[
r_{P01}-r_{P04}-r_{P05}+r_{P10}-r_{P11}
+r_{P13}+r_{P17}-r_{P18}=0.
\]

## Resultado: grafo bipartido completo

A enumeração exata dos blockers mínimos da família {2,3} a 0,1 retorna 18 elementos:
- Dois singletons: {P20} e {P24}.
- Dezesseis pares, todos de forma {l,r}, com
\[
L=\{P01,P10,P13,P17\},\qquad
R=\{P04,P05,P11,P18\}.
\]

A família de pares é exatamente o produto cartesiano:
\[
\mathcal E=\{\{l,r\}:l\in L,\ r\in R\}=L\times R.
\]
Não falta nenhum dos 16 pares cruzados e não existe par interno a L ou a R. Portanto, o grafo simples formado pelos blockers de tamanho dois é exatamente o grafo bipartido completo \(K_{4,4}\).

Cada vértice dos dois lados tem grau 4:
\[
\deg(l)=4\quad(l\in L),\qquad
\deg(r)=4\quad(r\in R).
\]

Os blockers unitários {P20} e {P24} não participam do suporte da relação e contribuem zero para ambos os lados.

## Derivação da identidade

Seja \(M\) a matriz de incidência classe × blocker. Em cada uma das 16 colunas correspondentes a uma aresta de \(K_{4,4}\), existe exatamente um 1 nas linhas de L e exatamente um 1 nas linhas de R. Nas duas colunas unitárias, ambas as somas são zero. Logo, coluna a coluna:
\[
\sum_{l\in L}r_l=\sum_{r\in R}r_r.
\]
Reorganizando:
\[
r_{P01}-r_{P04}-r_{P05}+r_{P10}
-r_{P11}+r_{P13}+r_{P17}-r_{P18}=0.
\]
Esta é precisamente a relação primitiva do núcleo racional obtida em AH.7.50. A dependência não é apenas uma coincidência entre números de incidência: é consequência direta da estrutura bipartida completa da família de blockers.

## Comparação com a outra holonomia

Aplicando o mesmo funcional de balanceamento
\[
\Delta(B)=|B\cap L|-|B\cap R|
\]
aos blockers de {1,4}, no mesmo limiar:
- 21 blockers no total;
- 9 blockers com \(\Delta=0\);
- 9 blockers com \(\Delta=-1\);
- 3 blockers com \(\Delta=-2\).

Logo, a relação não vale para todos os blockers de {1,4}. A união das famílias de sextuplos, por sua vez, tem exatamente a mesma família de blockers de {1,4} a 0,1 (21 elementos, igualdade de conjuntos verificada), e portanto também não satisfaz a identidade em todas as colunas.

## Certificado computacional

O verificador registra:
- lista completa dos 18 blockers;
- decomposição por tamanho (2 singletons e 16 pares);
- partições L e R;
- 16 arestas cruzadas esperadas e observadas;
- lista de arestas ausentes e inesperadas (ambas vazias);
- grau 4 de cada vértice;
- histograma de Δ;
- confirmação da identidade em todas as colunas.

Implementação:
- scripts/analyze_stage583cz3ah7_51_k44_certificate.py
- scripts/tests/test_stage583cz3ah7_51_k44_certificate.py (seis controles sintéticos, incluindo remoção deliberada de uma aresta para testar a rejeição do certificado)
- .github/workflows/verify-stage583cz3ah7-51.yml

Manifesto AH.7.35: SHA-256 c7e250ecbd08cb3ae2ee4b57ed90ebec10f652cec256b5e36942105724c1f595.

## Limites interpretativos e próximo problema

O \(K_{4,4}\) é uma descrição exata da família finita de blockers obtida neste limiar. Ainda não foi demonstrado que a estrutura persista em outro limiar, em outra família de sextuplos, ou sob equivalências topológicas. Também não se deve interpretar a identidade como invariante topológico.

Próxima investigação: determinar se a estrutura \(K_{4,4}\) pode ser deduzida diretamente da família original de sextuplos (sem enumerar todos os blockers) e se existe uma caracterização por condições de transversalidade mínimas.

## CI

O workflow foi atualizado para testar a versão reforçada do certificado. A consulta de execução/status ainda precisa confirmar a execução e o artefato. Até essa confirmação, AH.7.51 permanece em validação, sem homologação.
