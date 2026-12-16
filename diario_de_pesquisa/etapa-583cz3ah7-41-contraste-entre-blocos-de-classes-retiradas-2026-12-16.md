# Etapa 583-CZ.3-AH.7.41 — contraste entre blocos de classes retiradas

**Data:** 16/12/2026  
**Estado:** PROTOCOLO REGISTRADO — execução pendente; não homologada.

## Motivação

A AH.7.40 identificou, para P25 e P17, uma separação consistente entre as retiradas {P04,P20,P24} e {P05,P11,P18}. Esta etapa testa se o contraste é geral entre as 15 classes inseríveis ou se é concentrado em poucas colunas.

## Objetivos

1. Para cada classe inserida, comparar a média de |I6| e de I6 assinado nos dois blocos de retirada, cada qual com três classes.
2. Calcular o contraste bloco A menos bloco B, razão de médias absolutas e consistência do sinal entre holonomias.
3. Decompor a matriz reduzida 2×15 em média geral, efeito do bloco, efeito da classe inserida e interação bloco×inserção.
4. Identificar as classes inseríveis com maior contraste absoluto e as classes para as quais o contraste muda de sinal entre holonomias.
5. Verificar se P25 e P17 são casos extremos e se o padrão de dois blocos explica a maior parte da interação observada em AH.7.40.
6. Preservar a distinção entre I6 assinado e |I6|.

## Método e controles

Bloco A={P04,P20,P24}; bloco B={P05,P11,P18}. Cada classe inserida tem três células em cada bloco. A comparação será feita em precisão arbitrária de 80 dígitos. Serão calculados os contrastes por coluna, as médias agregadas dos blocos e a interação residual do desenho 2×15. O script verificará as 90 células sem duplicatas, os seis rótulos de retirada e as 15 colunas inseridas.

## Critério de conclusão

Homologação somente após quatro ou mais controles sintéticos, grade integral validada, identidades aritméticas reconciliadas, CI verde e artefato baixado/conferido por SHA-256.

## Limites interpretativos

O contraste é uma descrição de uma partição escolhida a partir da observação da AH.7.40. Não é teste confirmatório independente, inferência estatística, causalidade, invariância por isotopia ou universalidade.
