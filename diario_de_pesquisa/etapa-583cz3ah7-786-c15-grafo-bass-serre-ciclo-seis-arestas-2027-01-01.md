# AH.7.786-C15 — grafo de Bass–Serre como ciclo de seis arestas

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53131631733`; job `verify`, etapa `Verify Bass-Serre six-cycle`, sucesso).

Para A,B≅D8 com C=A∩B=V4, o grafo de grupos do amalgamado
A *_C B é uma aresta com grupos de vértice A,B e grupo de aresta C.
O quociente desse árvore de Bass–Serre pelo núcleo N da aplicação
para S4 tem:
- vértices do tipo A: S4/A, três;
- vértices do tipo B: S4/B, três;
- arestas: S4/C, seis.

A incidência é gC↦(gA,gB). Cada vértice tem grau |A:C|=2
ou |B:C|=2. O grafo é conexo, tem seis vértices e seis arestas;
portanto é um ciclo de comprimento seis, com primeiro número
de Betti 1. Isso fornece uma realização geométrica do gerador
livre de N≅Z encontrado na AH.785: é a volta ao redor desse ciclo,
determinada até inversão e conjugação pela escolha de árvore
geradora e representantes.

O verificador enumera cosets e incidências em S4, confirma
conexidade, graus e número de Betti. O resultado torna explícita
a geometria do núcleo, mas ainda não calcula a imagem do ciclo
sob uma colagem de seções na extensão integral.

Verificador: `verificadores/ah7786_c15_bass_serre_six_cycle.py`.
