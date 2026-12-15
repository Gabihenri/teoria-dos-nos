# Etapa 583-AD — comparação exata dos domínios de busca de Van Kampen

**Data:** 15/12/2026  
**Branch:** \`main\`  
**CI homologada:** execução [49663542988](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49663542988), conclusão \`success\` após nova tentativa do job.  
**Artefato:** \`borromean-stage583ad-domain-comparison\`, ID \`16937492949\`.

## Pergunta

A busca da Etapa 583-Y examinou até seis células com conjugadores de raio 2; a Etapa 583-AC examinou até quatro células com raio 3. Antes de ampliar o orçamento de células, é necessário verificar se um desses domínios contém o outro. Sem isso, resultados negativos não podem ser apresentados como uma sequência monotônica de obstruções.

## Construção e inclusão dos alfabetos de células

Para \(r=2,3\), seja \(C_r\) a identidade junto com todas as células reduzidas distintas \(cR_i^{\pm1}c^{-1}\), com conjugadores reduzidos de comprimento no máximo \(r\).

A enumeração exata reproduziu:

| Quantidade | Raio 2 | Raio 3 |
|---|---:|---:|
| Células orientadas não triviais | 222 | 1.122 |
| Conjunto incluindo identidade | 223 | 1.123 |
| Comprimento reduzido máximo | 14 | 16 |

A inclusão \(C_2\subset C_3\) foi verificada por comparação exata das palavras reduzidas, não apenas inferida da definição.

## Testemunho de que seis células de raio 2 não cabem em quatro células de raio 3

A auditoria construiu explicitamente seis palavras de \(C_2\), cada uma com comprimento 14, cuja concatenação não tem cancelamentos nas cinco junções. O produto reduzido tem comprimento 84.

Por outro lado, qualquer produto de quatro células de \(C_3\) tem comprimento reduzido no máximo
\[
4\cdot16=64.
\]
Logo, o testemunho de comprimento 84 pertence a \(C_2^6\), mas não pertence a \(C_3^4\).

Isso prova a não inclusão
\[
C_2^6\not\subseteq C_3^4.
\]
Portanto, a busca de seis células/raio 2 da Etapa 583-Y não está contida na busca de quatro células/raio 3 da Etapa 583-AC. Os dois resultados negativos não podem ser combinados como se o segundo fosse uma extensão monotônica do primeiro.

O certificado contém as seis palavras fatoriais, o produto reduzido completo, os comprimentos e a verificação de todas as junções.

## Interpretação e limites

- A comparação é entre os domínios finitos de palavras que as buscas efetivamente cobrem.
- Não se afirma a inclusão inversa \(C_3^4\subseteq C_2^6\); ela não foi testada nesta etapa.
- A auditoria não decide se algum dos 45 alvos pertence a \(C_3^5\) ou \(C_3^6\).
- Não há conclusão sobre o fecho normal completo, preservação periférica, realização geométrica ou homeomorfismo do complemento de Borromeu.

## Reprodutibilidade

- Enumeração e testemunho: \`scripts/borromean_stage583ad_domain_audit.cpp\`.
- Validação independente e certificado: \`scripts/borromean_stage583ad_finalize.py\`.
- Workflow: \`.github/workflows/borromean-stage583ad-domain-audit.yml\`.
- Certificado JSON: artefato CI \`16937492949\`.

## Histórico de execução

As primeiras tentativas da CI identificaram erros de compilação no próprio script de auditoria (ordem de declaração e duplicação da declaração dos comprimentos máximos). Ambos foram corrigidos; a tentativa final compilou, enumerou os conjuntos, validou o testemunho e publicou o artefato com sucesso. O histórico das tentativas permanece disponível na execução do workflow.

## Próxima decisão metodológica

Uma busca futura em cinco ou seis células com raio 3 deve ser tratada como novo domínio, com estimativa de custo e validação de poda próprias. Não se deve declarar que ela cobre os resultados anteriores sem uma prova de inclusão dos domínios. A próxima etapa deve primeiro desenhar uma decomposição exata para \(C_3^5\) ou \(C_3^6\), estimar custo e memória e só então decidir se a busca integral dos 45 alvos é viável.
