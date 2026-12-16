# Etapa 583-CZ.3-AH.7.37 — vizinhança de uma troca do sextuplo extremo

**Data:** 16/12/2026  
**Estado:** PROTOCOLO REGISTRADO — execução pendente; não homologada.

## Motivação

A AH.7.35 localizou o máximo global de sexta diferença no sextuplo Q*=P04–P05–P11–P18–P20–P24, com testemunha P13/`11111111` em ambas as holonomias. A AH.7.36 mostrou que esse resíduo é produto de cancelamento intenso entre as 64 parcelas, e que três vizinhos obtidos pela substituição de P05, P11 ou P18 por P13 também aparecem entre os maiores resíduos.

A próxima pergunta não é aumentar a ordem: é determinar se Q* é um pico local isolado, parte de uma região de valores elevados ou apenas uma das muitas configurações próximas.

## Universo e desenho

A vizinhança de uma troca substitui exatamente um dos seis membros de Q* por uma classe fora de Q*. Para manter a mesma testemunha P13/`11111111`, excluem-se as seis trocas que inseririam P13 no conjunto removido. Restam 15 classes admissíveis para substituição e:
\[
6\times15=90
\]
vizinhos distintos por holonomia.

O universo analisado é Q* mais esses 90 vizinhos. Não é uma nova varredura de todos os sextuplos.

## Objetivos

1. Recalcular em precisão arbitrária de 80 dígitos I6 para a mesma célula P13/`11111111` no centro e nos 90 vizinhos de uma troca, nas duas holonomias.
2. Comparar cada valor local com o máximo absoluto de I6 do sextuplo no censo homologado AH.7.35, incluindo a identidade da testemunha que maximiza cada conjunto.
3. Ordenar as 90 trocas por |I6(P13;11111111)|, por holonomia, e medir a queda ou aumento em relação ao centro.
4. Decompor as parcelas por cardinalidade para os vizinhos mais fortes e mais fracos, identificando se a sequência de sinais e o cancelamento do centro persistem.
5. Testar se as substituições envolvendo P04, P05, P11, P18, P20 ou P24 formam padrões assimétricos e se há classes externas que sistematicamente elevam ou reduzem o resíduo.
6. Comparar a paisagem da testemunha fixa com o máximo global de cada sextuplo; a testemunha fixa pode deixar de ser a maximizadora local.

## Método e controles

As marginais são recalculadas a partir dos dados inteiros para todos os estados de subconjunto necessários. Nenhum valor de log2 R arredondado dos artefatos AH.7.35/AH.7.36 será reutilizado. A soma alternada e os agrupamentos por cardinalidade serão acumulados em precisão arbitrária de 80 dígitos.

Os 90 vizinhos serão enumerados explicitamente e validados como distintos, com diferença simétrica de exatamente duas classes em relação a Q*. A testemunha P13 deve permanecer fora de cada conjunto excluído. Os máximos globais e os cruzamentos são lidos do censo AH.7.35, com seu hash verificado.

## Critério de conclusão

A etapa só poderá ser homologada após:
- testes sintéticos para cardinalidade da vizinhança, distância de uma troca e acumulação em alta precisão;
- recomputação integral dos 90 vizinhos em ambas as holonomias;
- reconciliação do centro com AH.7.36 dentro de tolerância explícita;
- comparação com o máximo global de cada vizinho;
- CI aprovada, artefato baixado e SHA-256 conferido.

## Limites interpretativos

A vizinhança é definida na partição rotulada de 22 classes positivas. A estrutura local encontrada não é, por si só, invariante por isotopia, causal, estatisticamente inferencial ou universal. O fato de Q* ser ou não máximo local neste grafo de trocas não implica ótimo global fora do universo finito já examinado.
