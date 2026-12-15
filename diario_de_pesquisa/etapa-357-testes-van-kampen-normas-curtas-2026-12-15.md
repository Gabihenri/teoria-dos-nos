# Etapa 357 — Testes de Van Kampen para todas as normas curtas — 15/12/2026

## Objetivo

A Etapa 356 encontrou 14 preimagens de `tau^-1` de comprimento até 4 cuja norma tem vetor de expoentes nulo. Esta etapa testa todas essas normas, em vez de testar apenas a norma do comutador escolhido na Etapa 353.

## Procedimento

Para cada uma das 14 normas, o script enumera os conjugados assinados dos oito relatores de Schreier por conjugadores reduzidos de comprimento até 1. São 304 fatores. Constrói todos os produtos ordenados de dois fatores e procura certificados de uma, duas ou três conjugadas de relatores. Qualquer testemunha encontrada é reconstruída e comparada literalmente com a norma-alvo no grupo livre.

## Escopo

A busca é exaustiva para as 14 normas listadas, conjugadores de comprimento até 1 e no máximo três fatores. Uma testemunha positiva prova que aquela norma é trivial em K. A ausência de testemunha é inconclusiva e não prova não-trivialidade.

## Reprodução

- Script: `scripts/borromean_stage357_short_norm_van_kampen_tests.py`
- Certificado: `certificados/borromean_stage357_short_norm_van_kampen_tests.json`
- Entrada: certificado da Etapa 356 e apresentação de K da Etapa 342.
- Execução integrada ao workflow Python após a Etapa 356.

**Classificação:** teste exaustivo limitado para um conjunto finito de candidatos; a questão do levantamento cohomológico continua aberta até que uma norma-cociclo seja certificada.

## Resultado verificado

A execução independente foi concluída com sucesso. Para as 14 normas, foram testados 304 conjugados assinados (19 conjugadores × 8 relatores × 2 sinais), 92.416 produtos ordenados de pares e, para cada alvo, todas as possibilidades de terceiro fator. Não foi encontrado certificado de uma, duas ou três conjugadas para nenhuma das 14 normas.

O certificado registra 92.113 produtos distintos de pares. A busca negativa é conclusiva apenas dentro do universo declarado; não prova que qualquer uma das normas seja não trivial em K.

- Certificado: `certificados/borromean_stage357_short_norm_van_kampen_tests.json`
- CI: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49498082618 — `success`.
- SHA do certificado: `0943cd88ccff5a8d52bb67e0f8aa00ebb3677785`.

A Etapa 356 também foi executada com sucesso: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49497920858. A busca de 93.961 palavras encontrou 1.545 preimagens, 14 normas com vetor de expoentes nulo e nenhuma norma livremente trivial.
