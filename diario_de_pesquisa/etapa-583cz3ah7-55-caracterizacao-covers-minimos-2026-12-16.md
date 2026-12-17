# Etapa 583-CZ.3-AH.7.55 — grafos bipartidos incompletos e número de blockers inversos

**Data:** 16/12/2026  
**Estado:** TEOREMA FORMALIZADO; VERIFICADOR E TESTES REGISTRADOS; HOMOLOGAÇÃO PENDENTE DE CI.

## Problema

Para um grafo bipartido G=(L,R,E), com lados não vazios, conectado e sem vértices isolados, considere
\[
\mathcal B_G=\{\{c\}:c\in C\}\cup\{\{l,r\}:(l,r)\in E\},
\]
com C não vazio e disjunto de L∪R.

Um transversal de B_G deve conter todo C e, fora dele, um vertex cover de G. Portanto
\[
b(\mathcal B_G)=\{C\cup X:X\text{ é um vertex cover mínimo de }G\}.
\]
Em particular, a quantidade de hiperarestas reconstruídas é exatamente o número de vertex covers mínimos por inclusão de G.

## Teorema de caracterização

Para G bipartido, conectado, com L,R não vazios e sem vértices isolados:
\[
\boxed{G=K_{|L|,|R|}\iff G\text{ tem exatamente dois vertex covers mínimos}.}
\]

### Prova

Se G é completo bipartido, todo vertex cover contém L ou contém R. De fato, se faltar l∈L e r∈R, a aresta lr não será coberta. Os únicos covers mínimos são L e R.

Reciprocamente, suponha G incompleto. Existe um par não adjacente l∈L, r∈R. Então {l,r} é independente. Como G é finito, esse conjunto pode ser estendido a um conjunto independente maximal I. I contém ao menos um vértice de cada lado, portanto I≠L e I≠R. O complemento de um conjunto independente maximal é um vertex cover mínimo. Assim V\\I fornece um terceiro cover mínimo, distinto de L e R. Logo G não pode ter exatamente dois.

A correspondência usada é a dualidade elementar: X é vertex cover iff V\\X é independente; X é inclusion-minimal iff V\\X é independente maximal.

## Consequência para blockers

A segunda aplicação do blocker tem exatamente duas hiperarestas se e somente se o grafo dos pares é completo bipartido, sob as hipóteses acima. Para grafos incompletos, a segunda aplicação produz ao menos três hiperarestas. O número exato é o número de vertex covers mínimos do grafo.

## Verificação computacional

Implementação:
- enumera todos os vertex covers por inclusão e filtra os mínimos;
- enumera conjuntos independentes maximais;
- em grafos incompletos, fornece certificado de um não-par e de conjunto independente maximal misto;
- compara a contagem de covers mínimos com o predicado de completude;
- enumera exaustivamente grafos bipartidos conectados sem isolados até lados de tamanho 3×3.

Testes:
- K4,4 produz exatamente dois covers mínimos;
- K1,1;
- caminho de quatro vértices, com três covers mínimos;
- grafo incompleto com certificado misto;
- rejeição de grafos desconexos e vértices isolados;
- enumeração exaustiva até 3×3.

Arquivos:
- scripts/analyze_stage583cz3ah7_55_bipartite_minimal_covers.py
- scripts/tests/test_stage583cz3ah7_55_bipartite_minimal_covers.py
- .github/workflows/verify-stage583cz3ah7-55.yml

## Limites

Conectividade e ausência de isolados são hipóteses explícitas. Para grafos desconexos, a contagem de covers mínimos combina-se entre componentes e a caracterização deve ser reformulada componente a componente. Vértices isolados não pertencem a covers mínimos e não podem ser inferidos pelo blocker. A etapa não faz afirmações topológicas.

## Próxima etapa

AH.7.56 deve estudar a contagem dos vertex covers mínimos em grafos bipartidos incompletos e relacioná-la a decomposição em componentes, emparelhamentos, conjuntos independentes maximais e estrutura de König. O objetivo é obter limites e invariantes úteis para medir o grau de não unicidade da reconstrução.
