# Auditoria do Capítulo 15 — estrutura algébrica do grupo do trevo

**Data:** 02/01/2027  
**Fonte:** `docs/pesquisa/15-estrutura-grupo-trevo.md`  
**Classificação:** argumento algébrico consistente; ressalvas topológicas e referências localizáveis pendentes.

## 1. Mudança de geradores

Partindo de (G=\langle x,y\mid xyx=yxy\rangle), defina (a=xyx) e (b=xy). Então
(a^2=(xyx)(xyx)=(xyx)(yxy)=(xy)^3=b^3).
As fórmulas inversas (x=b^{-1}a), (y=a^{-1}b^2) recuperam os geradores originais, de modo que a mudança é reversível e fornece (G\cong\langle a,b\mid a^2=b^3\rangle).

## 2. Centro e ordem

O elemento (z=a^2=b^3) comuta com (a) e (b), logo é central. A abelianização tem relação (2[a]=3[b]), portanto é infinita cíclica; com gerador (m), ([a]=3m), ([b]=2m) e ([z]=6m\ne0). Assim (z) tem ordem infinita.

## 3. Quociente e centro completo

Impor (z=1) dá (G/\langle z\rangle\cong C_2*C_3). O centro de um produto livre não trivial de grupos não triviais é trivial. Portanto, qualquer elemento central de (G) tem imagem trivial no quociente e pertence a (\langle z\rangle). Como (z) já é central, (Z(G)=\langle z\rangle\cong\mathbb Z).

## 4. Abelianização

Na apresentação original, a relação abelianizada implica ([x]=[y]), logo (G_{ab}\cong\mathbb Z). A afirmação de que (a,b) representam (3m,2m) está correta. O elemento central representa (6m), não um meridiano primitivo.

## 5. Limites topológicos

A compatibilidade do centro com a estrutura de Seifert do complemento do trevo é correta como interpretação clássica. A apresentação de grupo, isoladamente, não classifica o complemento nem substitui dados periféricos. A fonte faz essa ressalva adequadamente. Para publicação, acrescentar referências localizáveis para a apresentação toroidal, a estrutura Seifert e o centro de (C_2*C_3).

## 6. Decisão

A demonstração algébrica central foi verificada e a conversão LaTeX de trabalho pode prosseguir. A classificação geométrica permanece atribuída à teoria clássica; não há alegação de que o grupo sozinho determine o complemento. Compilação, revisão bibliográfica precisa e inspeção visual permanecem pendentes.
