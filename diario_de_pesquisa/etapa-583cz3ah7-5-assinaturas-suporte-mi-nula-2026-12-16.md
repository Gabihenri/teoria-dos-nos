# Etapa 583-CZ.3-AH.7.5 — assinaturas de suporte dos componentes com MI local nula

**Data:** 16/12/2026  
**Estado:** protocolo e implementação preparados; CI e resultado homologado pendentes.

## Pergunta

A MI elevada do complemento AH.7.3 provém de muitos tipos de componentes ou de poucas assinaturas de suporte repetidas? Como os componentes de MI local nula se distribuem entre classes D8 e classes de holonomia?

## Evidência exploratória que motiva a etapa

A inspeção direta do artefato AH.7.1 sugere que os 20.625 componentes não vazios com MI local nula se dividem em dois padrões: 20.580 com suporte apenas na classe D8 00101101 e holonomia {1,4}; 45 com suporte apenas na classe 00000000 e ambas as classes de holonomia. Há ainda 14.385 componentes com C8 nulo. A presente etapa deve reproduzir e validar essa observação por script e CI.

## Procedimento e critérios

- Fixar o artefato AH.7.1, run 49803451685/artifact 17008002286.
- Recalcular MI local com o limiar AH.7.2/7.3 (>10^-15 bits).
- Particionar todos os 35.294 componentes em C8 nulo, C8 positivo/MI nula e MI positiva.
- Para cada componente C8 positivo/MI nula, construir assinatura exata de suporte D8, suporte de holonomia e valores das células não nulas.
- Reconciliar as 60 células e as 30 marginais D8 contra o censo global.
- Agrupar assinaturas idênticas e reportar frequências e distribuição de C8 por assinatura.
- Executar controles sintéticos de suporte misto, suporte unitário, componente vazio e falha de reconciliação.

## Limites

O padrão de suporte é propriedade da matriz rotulada e do particionamento fixado. Não implica equivalência topológica, independência, causalidade ou universalidade.
