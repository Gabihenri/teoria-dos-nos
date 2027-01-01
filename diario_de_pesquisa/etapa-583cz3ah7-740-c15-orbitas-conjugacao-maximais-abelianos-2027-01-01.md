# AH.7.740-C15 — órbitas de conjugação dos maximais abelianos

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53124168408`; job `verify` e etapa de verificação concluídos com sucesso).

Os subgrupos maximais são \(A_k\) e \(B_v\), parametrizados por
\(v+L_k\in\Lambda/L_k\cong D/2^kD\). A conjugação por translações
e por \(g\) desloca o parâmetro por elementos de \(2D/2^kD\):
sob a identificação \(\Lambda/L_k\simeq D/2^kD\), a imagem de
\((I-H)\Lambda=D\) é \((H-I)D=-2D\). Portanto a ação conjugada
sobre os parâmetros tem subgrupo de deslocamentos exatamente
\(2D/2^kD\).

Esse subgrupo tem ordem \(2^{2k-2}\), enquanto o espaço de parâmetros
tem ordem \(2^{2k}\). Consequentemente, há exatamente quatro órbitas,
cada uma de tamanho \(2^{2k-2}\):
\[
\boxed{\#\{\text{órbitas dos }B_v\}=4.}
\]
Para k=1, o deslocamento é zero e os quatro \(B_v\) são individualmente
fixos. Para k≥2, há quatro órbitas não triviais de tamanho crescente.
O subgrupo \(A_k\) é normal e constitui uma órbita separada de tamanho 1.

O resultado vale para M1, M2 e M3 e todo k≥1. O verificador testa
as fórmulas de cardinalidade para k=1,...,8; a redução do deslocamento
a \(2D\) decorre da identidade \((H-I)D=-2D\).

## Limites

Somente os modelos codificados M1–M3. Não identifica a colagem original
C15 e não resolve \(Wh(C_{15})\).
