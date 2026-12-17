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


## Resultado preliminar da execução AH.499

A etapa de cálculo do workflow `50126231889` concluiu com sucesso e publicou o artefato `ah499-sparse-census` (ID `17150126373`, SHA-256 `bfadc8b9939277ca9de7fa5e3e35ebfadcdfe5aa7fa727194f81889d436b345c`). O conteúdo do artefato foi inspecionado.

| Medida | Radix AH.494 | Ranking esparso AH.498 |
|---|---:|---:|
| JSON compacto | 3.443 B | 1.344 B |
| JSON gzip | 1.248 B | 904 B |

Economia observada no esquema definido: **2.099 B (61,0%) em JSON** e **344 B (27,6%) em gzip**. A reconstrução foi exata nas oito classes; total de 828.696 trocas e suporte agregado de 348 termos foram preservados. A soma das larguras teóricas dos rankings foi 5.021 bits.

**Estado da CI:** o cálculo, o resumo e a publicação do artefato passaram. O passo de testes unitários ainda estava em execução na última consulta; portanto, a etapa permanece preliminar, sem homologação final. A execução duplicada `50126312286` também completou o cálculo e publicou artefato.


## Homologação computacional

A execução `50126231889` concluiu com sucesso: cálculo, resumo, upload do artefato e testes unitários AH.499 aprovados. A execução independente `50126312286` também concluiu com sucesso. Assim, AH.499 está **homologada computacionalmente**, restrita ao censo, à reconstrução exata e aos esquemas de serialização especificados.

Artefato principal: `ah499-sparse-census`, ID `17150126373`, SHA-256 `bfadc8b9939277ca9de7fa5e3e35ebfadcdfe5aa7fa727194f81889d436b345c`.
