# AH.7.764-C15 — decomposição do módulo residual

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada corrigida (run `53127696699`; job `verify` e etapa `Verify residual module decomposition` concluídos com sucesso). A primeira auditoria reforçada falhou por codificar incorretamente a permutação restrita; a representação por posições foi corrigida. A CI posterior `53127696699` homologou a decomposição.

Nos casos em que \(R=C_0/\Gamma(2)\cong (\mathbb F_2)^3\), a ação
de \(S_3\) tem quatro órbitas de tamanhos \(1,1,3,3\), e o
subespaço fixo comum tem exatamente dois elementos, portanto dimensão 1.

O verificador foi ampliado para enumerar os subgrupos de ordem quatro
de R, testar a invariância sob a imagem de S3 e procurar um complemento
ao subespaço fixo. A existência de um complemento invariante cuja ação
restrita tem imagem de ordem seis certifica a decomposição
\[
R\cong \mathbf 1\oplus V_{\mathrm{nat}},
\]
onde \(\mathbf 1\) é o módulo trivial unidimensional e
\(V_{\mathrm{nat}}\cong\mathbb F_2^2\) é a representação natural
de \(S_3\cong GL(2,\mathbb F_2)\).

A decomposição é afirmada apenas após a nova verificação de CI. Ela
descreve o quociente residual finito, não o módulo infinito
\(\Gamma(2)\), nem resolve a cisão da extensão integral.

Verificador: `verificadores/ah7762_c15_residue_conjugation_action.py`.


## Resultado homologado

Nos casos não triviais, as órbitas têm tamanhos 1,1,3,3 e o subespaço fixo tem dimensão 1. O verificador encontra complemento invariante de dimensão 2, cuja ação tem imagem de ordem 6. Portanto R se decompõe como soma direta do módulo trivial unidimensional e do módulo natural bidimensional de S3. O contador de candidatos registra três pares geradores para o mesmo subgrupo complementar; não deve ser interpretado como três complementos distintos.
