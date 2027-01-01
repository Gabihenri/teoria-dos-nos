# AH.7.781-C15 — imagem dos Sylow 2 no quociente residual S3

**Data:** 2027-01-01  
**Estado:** verificador criado; CI pendente.

Considere o quociente residual \(S_4\to S_3\) cujo núcleo é
o Klein normal \(V_4\). Cada Sylow 2 \(P\cong D_8\) contém
V4, logo \(|P/V_4|=2\). A imagem de P em S3 é, portanto, um
subgrupo de reflexão C2. Os três Sylow 2 conjugados de S4
produzem os três subgrupos C2 distintos de S3.

Como a classe não nula em \(H^2(S_3,R)\) restringe-se não
trivialmente a cada C2 de reflexão (AH.777–AH.779), a restrição
da extensão residual a cada Sylow D8 continua não cindida:
ela é o pullback da obstrução detectada no quociente C2.

O verificador realiza a ação de S4 sobre as três partições em
pares, identifica o quociente S3, constrói os três Sylow D8,
verifica que contêm V4 e calcula suas imagens distintas de ordem 2.

Este resultado é somente para a extensão finita residual. Não
estabelece que a restrição da extensão integral com núcleo C0
seja não cindida, pois ainda não foi calculada a correspondente
ação/cociclo não abeliano.

Verificador: `verificadores/ah7781_c15_sylow2_residual_quotient.py`.
