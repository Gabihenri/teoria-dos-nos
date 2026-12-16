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
\n\n## Primeiro resultado computacional e refinamento do relatório\n\n- Primeira CI: [run 49903339490](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49903339490), concluída com sucesso; controles sintéticos, análise e upload aprovados.\n- Artefato `17049385065`, digest SHA-256 do ZIP `d53df5d3e53738840d5aec0a62dc084b16a746db657ad8b9dd6f681676bad7bd`; SHA-256 do JSON `7e8b68e29ea5546040d5b5c3cf828c3623f1188885d6e863324d46293acfc69d`, conferido contra o manifesto.\n- O censo encontrou 14.385 componentes C8 nulos, 20.625 componentes C8 positivos com MI local nula e 284 componentes com MI positiva.\n- Os 20.625 componentes de MI nula exibem dois padrões de suporte (D8, holonomia): 20.580 suportam somente `00101101` × `{1,4}`; 45 suportam somente `00000000` × ambas as classes de holonomia. Em nível de matriz exata, os 20.580 se subdividem em oito contagens locais distintas; os 45 têm a mesma matriz local `[10.338.300, 7.935.036]` na linha `00000000`.\n- Refinamento posterior separou explicitamente `support_pattern_count` de `exact_matrix_signature_count`; a primeira tentativa desse refinamento teve erro de sintaxe na quebra de linha, já corrigido. Nova CI `49903491895` está em fila para validar a versão corrigida; não declarar AH.7.5 homologada até sua conclusão.\n\n\n## Homologação AH.7.5\n\n- CI final: [run 49903603513](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49903603513), success; controles sintéticos, download do artefato AH.7.1, auditoria e upload aprovados. As falhas anteriores foram erros de sintaxe introduzidos no refinamento do relatório e foram corrigidas antes desta execução.\n- Artefato `17049595085`, digest SHA-256 do ZIP `d11d1bdf067679f714fb425a3de43191761ce16e2a5112f21bebd6691aec86b0`.\n- SHA-256 do JSON interno `9af007b7f4d44f66fcb32c1110e53b86e2b73c30994a7b0369f116197bb5818f`, conferido contra o manifesto `.sha256`.\n- Partição exata: 14.385 componentes C8 nulos; 20.625 componentes C8 positivos com MI local nula; 284 com MI local positiva.\n- Há exatamente **dois padrões de suporte** no grupo não vazio/MI nula e **nove matrizes exatas** (oito magnitudes para a assinatura D8 `00101101` e uma para `00000000`).\n- 20.580 componentes têm suporte somente em `00101101` × `{1,4}`. Seus C8 locais são 1, 2, 3, 4, 6, 8, 9 ou 12; totalizam 111.300 ciclos C8.\n- Os outros 45 componentes têm suporte somente em `00000000`, com matriz bruta local idêntica `[10.338.300, 7.935.036]` para holonomias `{1,4}` e `{2,3}`; cada um tem C8=4.568.334, totalizando 205.575.030 ciclos.\n- Interpretação: cada componente do complemento tem uma única classe D8 no seu suporte, logo MI local nula; porém, ao agregar componentes, a classe `00101101` ocorre apenas com `{1,4}`, enquanto `00000000` ocorre com ambas as holonomias. A associação agregada do complemento é, portanto, produzida pela composição entre componentes (efeito de agregação), não por associação local dentro de cada componente. Esta é uma descrição exata desta matriz, não um mecanismo topológico universal.\n