# AH.7.770-C15 — fatoração da representação residual por S4/V4

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53128818032`; job `verify`, etapa `Verify residual representation factorization`, sucesso).

Nos casos não triviais, a AH.756 identifica o grupo de simetrias
\(G\cong S_4\), e AH.763 identifica o núcleo da ação residual como
o subgrupo normal de Klein \(V_4\). A AH.762 mostra que a imagem
é \(S_3\).

A etapa atual fortalece a identificação do quociente: para cada
elemento de G, a fibra da aplicação de ação é exatamente seu coset
por V4. O verificador testa seis fibras, cada uma com quatro
elementos, e compara-as explicitamente com os cosets calculados
na lei de composição dos pares matriciais. Portanto a aplicação
induz uma bijeção de grupos
\[
G/V_4\xrightarrow{\sim}\operatorname{Im}(G\curvearrowright R)
\cong S_3,
\qquad S_4/V_4\cong S_3.
\]

Em consequência, a representação em R é inflada da representação
natural de S3 ao longo do quociente
\(S_4\to S_4/V_4\cong S_3\). O subgrupo V4 atua trivialmente
em R. Isso é uma afirmação sobre a ação residual finita, não sobre
a ação em \(\Gamma(2)\) ou sobre a extensão integral completa.

O verificador testa explicitamente as fibras e os cosets; a CI
dedicada deve concluir antes de declarar homologação.

Verificador: `verificadores/ah7762_c15_residue_conjugation_action.py`.
