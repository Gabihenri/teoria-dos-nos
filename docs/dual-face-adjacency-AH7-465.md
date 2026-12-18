# AH.7.465 — adjacência dual de faces em patches

## Modelo
Cada patch contém:
- portos distintos em ordem cíclica orientada;
- emparelhamento terminal;
- faces, incluindo uma face externa distinguida;
- face incidente ao lado interno de cada intervalo orientado da fronteira;
- lista de arestas internas do grafo dual, cada uma dada pelo par de faces que separa.

Arestas duais internas são um multiconjunto: arestas paralelas são preservadas. Laços são permitidos, pois uma aresta primal pode ter a mesma face em ambos os lados. Cada intervalo de fronteira também define uma incidência dual entre a face externa e a face do lado interno; essas incidências ficam ancoradas pelo rótulo do porto inicial do intervalo.

## Certificado
Comparamos patches por isomorfismo de grafos duais que preserva:
1. ordem cíclica orientada dos portos, módulo rotação;
2. emparelhamento terminal;
3. face externa distinguida;
4. incidência face-intervalo da fronteira, com intervalos identificados pelo porto inicial;
5. multiconjunto de arestas duais internas, incluindo multiplicidades e laços.

Os nomes das faces e das arestas internas são irrelevantes. A busca de bijeções entre faces é feita com restrições pelas assinaturas de fronteira e teste final do multiconjunto de adjacências.

## Garantias e limites
Para o modelo finito fornecido, o certificado decide se os dados duais são isomorfos com essas marcações preservadas. Isso é mais forte que comparar apenas as assinaturas de fronteira, mas ainda não certifica um mapa celular completo: não registra a ordem cíclica das arestas em torno de cada vértice primal, orientações locais de incidência, nem uma realização geométrica. Não prova homeomorfismo relativo ou isotopia no disco. A validade da transcrição da figura-fonte permanece separada.

Todas as fixtures são sintéticas e independentes da figura G2.
