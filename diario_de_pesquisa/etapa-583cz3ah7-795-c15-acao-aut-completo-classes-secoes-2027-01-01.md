# AH.7.795-C15 — ação de Aut(N) nas duas classes de seções

**Data:** 2027-01-01  
**Estado:** verificador e workflow criados; CI pendente.

## Questão

AH.794 classificou duas órbitas sob o núcleo integral K=H×C0
no conjunto de seções S4. Nesta etapa calculamos a ação do
quociente completo G=Aut(N)/K sobre essas duas classes.

## Ação induzida

Para g∈G e um levantamento a_g∈Aut(N), a ação sobre uma seção
s é normalizada por
\[
s^{a_g}(h)=a_g\,s(g^{-1}hg)\,a_g^{-1}.
\]
A pré-composição por conjugação interna g^{-1}hg é necessária
para que a seção resultante continue induzindo a identidade
no quociente G.

A escolha do levantamento a_g não deve alterar a classe
K-conjugada, pois dois levantamentos do mesmo g diferem por K.
O verificador escolhe um levantamento integral explícito para
cada um dos 24 elementos de G≅S4, calcula a imagem dos três
geradores de Coxeter e reduz a seção resultante às duas classes
de AH.794.

## Escopo

A análise cobre M1, k=1,…,8 e M2/M3, k=2,…,8, os casos em
que G≅S4 e as 512 seções foram enumeradas. Não inclui M2/M3,
k=1, em que o grupo de imagem é D8 e a apresentação de seção
precisa ser tratada separadamente. O resultado não se transfere
automaticamente à colagem topológica original C15.
