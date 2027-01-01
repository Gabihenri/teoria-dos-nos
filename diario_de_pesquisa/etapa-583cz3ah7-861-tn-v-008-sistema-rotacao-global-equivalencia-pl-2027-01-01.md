# AH.7.861 — sistema global de rotação e equivalência PL dos grafos

**Data:** 01/01/2027  
**Estado:** verificador e CI adicionados; aguarda resultado.

AH.859 e AH.860 compararam, respectivamente, a ordem dos cruzamentos ao longo dos fios e as ordens cíclicas locais das semirretas em cada cruzamento. AH.861 reúne esses dados numa estrutura global: subdivide cada fio nos dois cruzamentos rotulados, forma o grafo planar marcado e compara incidência, rotação em cada vértice e ordem cíclica dos seis extremos na fronteira.

A estrutura esperada tem nove arestas (três por fio), três vértices de cruzamento de grau quatro e seis extremos marcados de grau um. O teste usa as coordenadas racionais exatas transportadas ao disco comum. A equivalência de grafos planares rotulados com sistemas de rotação compatíveis e extremos de fronteira correspondentes permite aplicar o teorema de equivalência de embeddings planares para obter um homeomorfismo PL orientado dos discos, levando o grafo de Before ao de After e correspondendo os seis extremos marcados.

**Cuidado:** o homeomorfismo assim obtido pode induzir uma aplicação não trivial na fronteira; não é, sem etapa adicional, identidade pontual na fronteira. Tampouco é a família de isotopias da interpolação linear específica AH.858. A etapa busca equivalência PL entre os diagramas extremos, não prova de que a interpolação linear seja a isotopia correspondente.

Verificador: `verificadores/tn_v_008_global_rotation_system.py`. Workflow: `.github/workflows/tn-v-008-global-rotation-system.yml`.
