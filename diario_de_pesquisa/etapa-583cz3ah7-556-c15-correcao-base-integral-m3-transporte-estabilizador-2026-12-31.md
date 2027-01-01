# AH.7.556-C15 — correção da base integral de M3 e transporte do estabilizador

**Data:** 31/12/2026

## Auditoria crítica

Ao tentar transportar os estabilizadores pela conjugação unimodular de AH.552, surgiu uma inconsistência: a base de \(\ker_{\mathbb Z}(I+H_{M3})\) usada desde AH.542 não era uma base integral saturada.

A base anterior era

\[
(-2,0,3,0),\quad(-1,-3,0,3).
\]

O máximo divisor comum dos seis menores \(2\times2\) da matriz dessas colunas é 3, não 1. Portanto, ela gera um sub-reticulado de índice 3 dentro do reticulado inteiro do núcleo. A afirmação anterior de primitividade para M3 estava incorreta e fica explicitamente corrigida por esta etapa.

## Base corrigida

A partir da base de M2 e da conjugação \(P\), obtém-se

\[
P(2,0,-3,0)^T=(2,0,-3,0)^T,
\]

\[
P(0,-1,0,1)^T=(1,-1,-2,1)^T.
\]

A base integral corrigida para M3 é, portanto,

\[
(2,0,-3,0),\quad(1,-1,-2,1).
\]

Ambos os vetores pertencem ao núcleo de \(I+H_{M3}\), e o máximo divisor comum de seus menores coordenados é 1. Como o posto de \(I+H_{M3}\) é 2, o núcleo racional tem dimensão 2; a saturação e a imagem unimodular de uma base integral de M2 identificam o núcleo inteiro completo.

## Correções de código

Atualizados:
- `verificadores/ah7542_c15_integral_kernel_I_plus_H.py`;
- `verificadores/ah7544_c15_stabilizer_subgroups.py`.

Os verificadores posteriores que importam `KERNELS` de AH.544 passam a receber a base corrigida. A execução da CI específica ainda precisa confirmar os testes após a correção.

## Consequência para AH.553

A inspeção também revelou que o cálculo de \(b'_i\) em AH.553 comparava \(F(\varphi_3(t'_i))\) com a palavra de expoente \(H_3e_i\) diretamente em coordenadas de M2. A palavra correta em M2 tem expoente \(P^{-1}H_3e_i\). O verificador foi corrigido para usar essa transformação.

Portanto, as conclusões computacionais de AH.553–554 devem permanecer pendentes até que os verificadores corrigidos executem com sucesso. Não se deve inferir equivalência central homologada a partir das versões anteriores.

## Resultado e limites

**Demonstrado:** a base anterior de M3 era de índice 3; a nova base é obtida transportando a base de M2 por \(P\) e é primitiva. Isso corrige a parametrização integral do estabilizador de M3.

**Pendente:** reexecutar as auditorias de estabilizadores e de transporte com a base corrigida; confirmar CI e atualizar as tabelas de frequências se necessário.

A correção não altera a identidade \(PH_2=H_3P\), nem a equivalência dos pares \((H,a)\). Não determina a classe de Whitehead.
