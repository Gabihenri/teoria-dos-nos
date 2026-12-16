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
\n\n## Primeiro resultado computacional e refinamento do relatório\n\n- Primeira CI: [run 49903339490](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49903339490), concluída com sucesso; controles sintéticos, análise e upload aprovados.\n- Artefato `17049385065`, digest SHA-256 do ZIP `d53df5d3e53738840d5aec0a62dc084b16a746db657ad8b9dd6f681676bad7bd`; SHA-256 do JSON `7e8b68e29ea5546040d5b5c3cf828c3623f1188885d6e863324d46293acfc69d`, conferido contra o manifesto.\n- O censo encontrou 14.385 componentes C8 nulos, 20.625 componentes C8 positivos com MI local nula e 284 componentes com MI positiva.\n- Os 20.625 componentes de MI nula exibem dois padrões de suporte (D8, holonomia): 20.580 suportam somente `00101101` × `{1,4}`; 45 suportam somente `00000000` × ambas as classes de holonomia. Em nível de matriz exata, os 20.580 se subdividem em oito contagens locais distintas; os 45 têm a mesma matriz local `[10.338.300, 7.935.036]` na linha `00000000`.\n- Refinamento posterior separou explicitamente `support_pattern_count` de `exact_matrix_signature_count`; a primeira tentativa desse refinamento teve erro de sintaxe na quebra de linha, já corrigido. Nova CI `49903491895` está em fila para validar a versão corrigida; não declarar AH.7.5 homologada até sua conclusão.\n