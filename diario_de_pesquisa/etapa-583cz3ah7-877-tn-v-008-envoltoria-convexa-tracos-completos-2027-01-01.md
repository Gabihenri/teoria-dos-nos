# AH.7.877 — envoltórias convexas exatas dos traços completos

**Data:** 01/01/2027  
**Estado:** verificador e CI adicionados; homologação pendente.

A AH.876 mostrou que os polígonos definidos apenas pelos seis extremos não contêm todos os caminhos do SVG. A AH.877 substitui esse domínio inadequado por uma envoltória convexa calculada a partir de todos os vértices dos três caminhos completos em cada painel.

O verificador:
- lê exatamente os vértices dos caminhos A, B e C do SVG;
- normaliza a translação horizontal do painel After;
- calcula a envoltória convexa por monotone chain com aritmética racional;
- verifica que todos os vértices dos caminhos pertencem à envoltória;
- verifica que os seis extremos marcados pertencem à fronteira;
- conclui que cada segmento inteiro está contido na envoltória, pela convexidade.

**Escopo:** fornece um domínio poligonal convexo que contém os três traços completos e mantém os seis extremos na fronteira. Não constrói ainda uma triangulação comum, não define a correspondência entre os dois painéis e não prova isotopia nem extensão ambiente 3D.

Verificador: `verificadores/tn_v_008_full_trace_convex_enclosure.py`. Workflow: `.github/workflows/tn-v-008-full-trace-convex-enclosure.yml`.


## Resultado da CI — 01/01/2027

CI `53202654133`: **success**. O painel Before contém 13 vértices de fios e sua envoltória convexa tem 5 vértices; o painel After contém 12 vértices de fios e sua envoltória tem 4 vértices. Em ambos os painéis, os seis extremos rotulados pertencem à fronteira. Todos os segmentos estão no domínio convexo. A conclusão é limitada à existência de domínios convexos que cobrem os caminhos completos.
