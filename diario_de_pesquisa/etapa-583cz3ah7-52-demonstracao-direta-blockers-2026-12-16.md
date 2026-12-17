# Etapa 583-CZ.3-AH.7.52 — demonstração direta dos blockers mínimos a partir dos dois sextuplos

**Data:** 16/12/2026  
**Estado:** CLASSIFICAÇÃO ANALÍTICA DERIVADA E COMPARADA COM ENUMERAÇÃO EXAUSTIVA; HOMOLOGAÇÃO PENDENTE DE CI E CONFERÊNCIA DO ARTEFATO.

## Dados de entrada

Na família {2,3}, limiar 0,1, o manifesto AH.7.35 contém exatamente dois sextuplos:
\[
S_1=\{P01,P10,P13,P17,P20,P24\},
\]
\[
S_2=\{P04,P05,P11,P18,P20,P24\}.
\]

Defina
\[
L=\{P01,P10,P13,P17\},\quad
R=\{P04,P05,P11,P18\},\quad
C=\{P20,P24\}.
\]
Então \(S_1=L\cup C\), \(S_2=R\cup C\), \(L\cap R=\varnothing\), e \(S_1\cap S_2=C\).

## Teorema — classificação completa dos transversais mínimos

A família de transversais mínimos (blocker) do hipergrafo \(\mathcal H=\{S_1,S_2\}\) é exatamente
\[
b(\mathcal H)=\{\{P20\},\{P24\}\}
\cup\{\{l,r\}:l\in L,\ r\in R\}.
\]
Consequentemente, existem exatamente \(2+4\cdot4=18\) blockers mínimos: dois singletons e dezesseis pares cruzados.

### Prova

Um transversal deve intersectar simultaneamente \(S_1\) e \(S_2\).

1. Se contém \(P20\) ou \(P24\), já contém um elemento da interseção \(S_1\cap S_2=C\). O singleton correspondente é transversal; qualquer conjunto maior que o contenha não é mínimo. Assim, os únicos blockers mínimos que intersectam C são \(\{P20\}\) e \(\{P24\}\).

2. Considere um transversal que não contém elemento de C. Para intersectar \(S_1=L\cup C\), precisa conter algum \(l\in L\). Para intersectar \(S_2=R\cup C\), precisa conter algum \(r\in R\). Logo contém um par \(\{l,r\}\). Todo par desse tipo intersecta ambos os sextuplos; além disso, nenhum dos seus singletons é transversal, pois \(l\notin S_2\) e \(r\notin S_1\). Portanto cada par cruzado é mínimo.

3. Qualquer transversal sem C que tenha mais de dois elementos contém um par cruzado e, por isso, não é mínimo. Isso exclui todos os demais candidatos.

A classificação é completa.

## Consequência para K4,4 e para a relação linear

Os blockers de tamanho dois são precisamente as arestas do grafo bipartido completo \(K_{4,4}\), com classes de vértices L e R. Cada vértice tem grau 4.

Na matriz de incidência classe × blocker, cada par cruzado tem exatamente um elemento de L e um de R; os dois blockers unitários não têm elementos de nenhum dos lados. Portanto, coluna a coluna:
\[
\sum_{l\in L}r_l=\sum_{r\in R}r_r.
\]
Rearranjando, recupera-se a identidade inteira primitiva de AH.7.50:
\[
r_{P01}-r_{P04}-r_{P05}+r_{P10}
-r_{P11}+r_{P13}+r_{P17}-r_{P18}=0.
\]

Agora a relação linear está explicada diretamente pela estrutura dos dois sextuplos originais, sem depender de uma inspeção posterior dos 18 blockers.

## Verificação independente

O script:
- valida a proveniência e o checksum do manifesto;
- exige que a família-alvo seja exatamente {S1,S2};
- constrói analiticamente os dois singletons e os 16 pares cruzados;
- enumera exaustivamente os subconjuntos do universo ativo e calcula os transversais mínimos;
- compara igualdade entre a classificação analítica e a enumeração independente.

Arquivos:
- scripts/analyze_stage583cz3ah7_52_direct_transversal_proof.py
- scripts/tests/test_stage583cz3ah7_52_direct_transversal_proof.py
- .github/workflows/verify-stage583cz3ah7-52.yml

Os testes sintéticos incluem: estrutura de dois hiper-arcos; 18 transversais; minimalidade dos pares; rejeição de uma terceira aresta; rejeição de candidatos não mínimos; e exclusão de singleton que não pertence à interseção.

## Limites

A demonstração é exata para a família de dois sextuplos de {2,3}, limiar 0,1. Não demonstra estabilidade em outros limiares, outras famílias, nem invariância topológica. A conclusão é combinatória e finita.

## CI e homologação

Workflow criado para executar testes, validar SHA-256 do manifesto, gerar certificado JSON e checksum e publicar o artefato. A etapa permanece sem homologação até consulta positiva da execução e conferência do artefato.
