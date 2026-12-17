# Etapa 583-CZ.3-AH.7.499 — aplicação do ranking esparso ao censo real

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Pergunta
O ranking combinádico AH.498 reduz o tamanho serializado dos histogramas reais de trocas dirigidas, quando comparado ao esquema radix AH.494?

## Método
Reutilizar a rotina de construção dos histogramas de AH.494, mantendo as oito classes de incidência. Cada par \((x,y)\) é mapeado ao índice \(i=x+10y\) no universo de 100 pares. Em cada classe, o suporte e o vetor ordenado de multiplicidades são codificados pelos rankings combinádicos AH.498.

Os inteiros dos rankings são convertidos em bytes de largura mínima e Base64, evitando perda de precisão em consumidores JSON. O objeto inclui assinaturas, tamanho do suporte, total de multiplicidade e parâmetros do universo.

## Comparador
A referência radix é reconstruída com o mesmo censo e o mesmo esquema compacto JSON AH.494. Ambos os objetos são medidos em JSON bruto e gzip determinístico. A comparação verifica reconstrução integral por classe, total de 828.696 trocas e suporte agregado de 348 termos.

## Estado
Auditoria de aplicação registrada. Verificador, testes e CI pendentes. Não antecipar conclusão sobre economia antes dos tamanhos efetivamente medidos.

## Limites
O resultado vale para o censo, a indexação, os metadados e os formatos explicitados. Não demonstra compressão universal nem invariância topológica.


## Ajuste de ordenação do suporte

A indexação \(i=x+10y\) ordena os pares por coordenada \(y\) primeiro e depois \(x\). Portanto, a lista de suporte precisa ser ordenada pelo índice linearizado, não pela ordem lexicográfica original de \((x,y)\). O verificador foi corrigido para construir `entries` e a referência radix na ordem crescente de índice. A CI iniciada na criação do workflow permanece em execução; a homologação aguarda execução concluída sobre o código corrigido.
