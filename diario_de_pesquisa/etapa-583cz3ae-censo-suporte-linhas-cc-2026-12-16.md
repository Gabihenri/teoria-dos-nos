# Etapa 583-CZ.3-AE — censo do suporte das linhas do sistema CC

**Data:** 16/12/2026  
**Estado:** homologada; CI 49770953314 aprovada e certificado inspecionado.

## 1. Objetivo

Auditar a estrutura de suporte da exportação esparsa 583-CC sem confundir o número de coeficientes finais com o número de contribuições algébricas antes da soma em F5.

## 2. Fonte

- Artefato: `borromean_stage583cc_sparse_equations_f5.jsonl.gz`, obtido da execução 49709895701.
- SHA-256 do gzip: `ee23e3e54046911524a7f18a9c228cbf11f96c408e3dd92d1d7cf178245f4215`.
- SHA-256 do JSONL descompactado: `eb071d35f21214b5fc0200b352e4b5636526091db13acf12854640e9fc6c3eb2`.
- O manifesto declara 1.629.156 linhas, 791.676 colunas compartilhadas e 2.984.225 coeficientes não nulos.

## 3. Censo independente do suporte final

A leitura independente do JSONL validou sequência de IDs de linha, campo F5, IDs de coluna ordenados e únicos, coeficientes entre 1 e 4, e os hashes dos fluxos comprimido e descompactado.

Resultados:
- 1.629.156 linhas escalares.
- 2.984.225 coeficientes não nulos no sistema já combinado em F5.
- 602.382 linhas com suporte vazio (coeficientes todos nulos).
- 1.026.774 linhas com suporte não vazio.
- 901.868 linhas com exatamente dois coeficientes não nulos.
- Maior suporte observado numa linha: 56 coeficientes.
- Linhas com termo independente não nulo: 310 para X e 741 para Y, total 1.051.
- Linhas de X: 814.303; linhas de Y: 814.853.

Distribuição de suporte por operador e total foi calculada integralmente pelo script versionado `scripts/borromean_stage583czae_row_support_census.py` e é emitida no certificado CI.

## 4. Interpretação e limite lógico

Quase 37% das linhas têm suporte vazio após a combinação dos termos, e mais de 55% têm exatamente dois coeficientes finais. Esses números descrevem a matriz esparsa exportada, não as contribuições separadas de `G[T,U]N[U,S]` e `-N[T,U]G[U,S]` antes da soma.

Em particular, uma linha de suporte vazio pode decorrer de ausência de contribuições ou de cancelamento módulo 5; este censo não distingue os casos. Da mesma forma, não conta sobreposições entre os dois somatórios. Portanto, não deve ser usado como prova de emparelhamento quadrático ou positividade de holonomias.

## 5. Reprodutibilidade

- Script: `scripts/borromean_stage583czae_row_support_census.py`.
- Workflow: `.github/workflows/verify-stage583czae.yml`.
- Execução: 49770953314; pendente na última consulta, sem homologação antecipada.

**Conclusão:** a exportação CC apresenta forte esparsidade e uma distribuição de suporte precisamente auditável. A separação das contribuições antes da redução em F5 permanece como tarefa distinta.

## 6. Homologação CI

- Execução: `49770953314` — conclusão `success`.
- Job: `153329285634` — `row-support-census`, aprovado.
- Artefato: `16986075252`, `borromean-stage583czae-row-support-census`.
- SHA-256 do ZIP: `818916ed4c1b5d62c0f5c92488656795c307dd5bd329028b2d9c28412d59ae50`.
- O JSON do certificado foi baixado e inspecionado; seus totais e histogramas coincidem com a leitura independente local.

A homologação confirma a reprodução do censo para o artefato CC identificado pelos hashes acima. Não amplia o escopo lógico descrito na seção 4.


## 7. Verificação adicional: linhas vazias e termos independentes

Uma varredura local independente cruzou o suporte final de cada linha com seu termo independente. Nenhuma das 602.382 linhas de suporte vazio possui termo independente não nulo. As 1.051 linhas com termo independente não nulo (310 de X e 741 de Y) têm todas suporte não vazio. Portanto, o artefato não contém contradição escalar imediata da forma `0 = c`, com `c != 0`. Isso é apenas uma condição necessária para consistência; não prova que o sistema completo seja consistente nem que exista solução. O script foi ampliado para certificar essa partição, mas a nova execução CI dessa versão ainda não foi observada como concluída.



## 8. Reprodução ampliada com auditoria do termo independente

A primeira tentativa de ampliar o script falhou por um erro sintático de quebra de linha escapada; essa execução não foi considerada evidência. O erro foi corrigido e a nova execução `49771723979` terminou com sucesso (job `153331928570`). Artefato `16984563230`, SHA-256 do ZIP `5b57d6e6c06c88da175decfc1cbfa49957e4b2d1e26fcdddf8f8572cb27e2a4e`. O certificado foi baixado e inspecionado: `empty_support_rows_with_nonzero_rhs_by_operator={"x":0,"y":0}` e `nonempty_support_rows_with_nonzero_rhs_by_operator={"x":310,"y":741}`. A auditoria adicional está, portanto, homologada.
