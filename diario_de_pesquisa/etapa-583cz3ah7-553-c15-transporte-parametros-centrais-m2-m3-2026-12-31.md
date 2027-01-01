# AH.7.553-C15 — transporte dos parâmetros centrais entre M2 e M3

**Data:** 31/12/2026

## Objetivo

Estender a conjugação unimodular de AH.552 ao ansatz de grupos de classe dois, transportando explicitamente os parâmetros binários \((c,b,q)\) por meio da matriz \(P\).

## Construção

Seja \(F\) o homomorfismo candidato induzido pelas imagens dos geradores de M2 dadas pelas colunas de \(P\), escritas na forma normal ordenada do grupo de M3. O verificador calcula:

1. os seis parâmetros comutadores \(c'_{ij}\) a partir dos comutadores das imagens dos geradores;
2. os quatro parâmetros \(b'_i\) comparando \(F(\varphi_2(t_i))\) com a palavra normal prescrita por \(H_{M3}e_i\);
3. a preservação de \(q\), pois \(Pa_{M2}=a_{M3}\) e a coordenada central \(z^q\) é fixa.

## Verificador e critério

Arquivo: `verificadores/ah7553_c15_transport_central_parameters_m2_m3.py`.

O teste percorre todas as tuplas binárias \((c,b,q)\) aceitas pela auditoria exata de relações de AH.531 nos dois modelos. Exige que o transporte leve cada tupla admissível de M2 a uma tupla admissível de M3, seja injetivo e atinja exatamente o conjunto admissível de M3.

## Estado de homologação

A execução automatizada está pendente. Até que a CI termine com sucesso, esta etapa é **proposta em verificação**, não homologada. Se houver falha, o log será analisado e a afirmação de equivalência central não será adotada.

## Limites

Mesmo que o teste seja aprovado, a conclusão será restrita ao ansatz de apresentação de classe dois implementado em AH.531. Isso não demonstra que o ansatz abrange todas as extensões centrais relevantes, não classifica extensões fora dele e não determina a classe de Whitehead.

## Próximo passo

Após a CI, auditar a fórmula do transporte em nível estrutural e verificar se a equivalência obtida é natural sob as mudanças de seção e de levantamento já estudadas em AH.540–549.
