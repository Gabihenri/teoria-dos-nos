# AH.7.861 — sistema global de rotação e equivalência PL dos grafos

**Data:** 01/01/2027  
**Estado:** verificador e CI adicionados; aguarda resultado.

AH.859 e AH.860 compararam, respectivamente, a ordem dos cruzamentos ao longo dos fios e as ordens cíclicas locais das semirretas em cada cruzamento. AH.861 reúne esses dados numa estrutura global: subdivide cada fio nos dois cruzamentos rotulados, forma o grafo planar marcado e compara incidência, rotação em cada vértice e ordem cíclica dos seis extremos na fronteira.

A estrutura esperada tem nove arestas (três por fio), três vértices de cruzamento de grau quatro e seis extremos marcados de grau um. O teste usa as coordenadas racionais exatas transportadas ao disco comum. A equivalência de grafos planares rotulados com sistemas de rotação compatíveis e extremos de fronteira correspondentes permite aplicar o teorema de equivalência de embeddings planares para obter um homeomorfismo PL orientado dos discos, levando o grafo de Before ao de After e correspondendo os seis extremos marcados.

**Cuidado:** o homeomorfismo assim obtido pode induzir uma aplicação não trivial na fronteira; não é, sem etapa adicional, identidade pontual na fronteira. Tampouco é a família de isotopias da interpolação linear específica AH.858. A etapa busca equivalência PL entre os diagramas extremos, não prova de que a interpolação linear seja a isotopia correspondente.

Verificador: `verificadores/tn_v_008_global_rotation_system.py`. Workflow: `.github/workflows/tn-v-008-global-rotation-system.yml`.


## Resultado da CI — 01/01/2027

CI AH.861 `53197578479`: **success**. Foram confirmados 9 vértices (seis extremos marcados e três cruzamentos) e 9 arestas (três subdivisões por fio) em cada painel. As ordens locais de rotação coincidem nos três cruzamentos e a ordem cíclica dos seis extremos é a mesma. Entretanto, a incidência rotulada das arestas muda em todos os nove trechos: no Before, por exemplo, A segue L_A–X_AB–X_AC–R_A; no After, A segue L_A–X_AC–X_AB–R_A; analogamente para B e C.

Isso é uma **obstrução** à equivalência planar global que preserve simultaneamente os rótulos dos três fios e a identidade de cada cruzamento AB, AC e BC. Um homeomorfismo planar que preservasse esses rótulos teria de preservar a ordem dos vértices de cruzamento ao longo de cada arco, o que contradiz os dados exatos. Portanto, não existe tal homeomorfismo rotulado entre os dois grafos projetados.

A conclusão é compatível com Reidemeister III: o movimento é uma isotopia ambiente tridimensional, não uma isotopia planar dos grafos projetados com os cruzamentos rotulados. AH.858 fornece a família de embeddings em 3D para a candidata PL específica; AH.859–860 comparam sua estrutura combinatória local com a forma normal. A AH.861 mostra que não devemos tentar obter a ponte por um homeomorfismo do disco que preserve os cruzamentos rotulados. O próximo passo deve ser formalizar diretamente a equivalência tridimensional / o evento de cruzamento triplo, sem exigir uma equivalência planar impossível.
