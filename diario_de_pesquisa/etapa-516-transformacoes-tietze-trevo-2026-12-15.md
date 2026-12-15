# Etapa 516 — transformações de Tietze e o grupo do trevo — 15/12/2026

## Objetivo

Exibir explicitamente a equivalência entre a apresentação de trança
[
G=\langle x,y\mid xyx=yxy\rangle
]
e a apresentação
[
G=\langle u,v\mid u^2=v^3\rangle.
]
Essas transformações são mudanças de geradores e eliminações de relações/geradores do tipo permitido pelos movimentos de Tietze.

## Substituição direta

Defina
[
u=xyx,\qquad v=xy.
]
A substituição inversa é
[
x=v^{-1}u,\qquad y=u^{-1}v^2.
]
De fato, (v^{-1}u=(xy)^{-1}(xyx)=x), e
(u^{-1}v^2=(xyx)^{-1}(xy)^2=y).

Sob essa substituição, o relator (xyx(yxy)^{-1}) transforma-se em
[
uv^{-3}u.
]
Na apresentação (langle u,v\mid u^2=v^3angle), temos (v^{-3}=u^{-2}), logo
[
uv^{-3}u=uu^{-2}u=1.
]

Na direção inversa, o relator (u^2v^{-3}), substituindo (u=xyx) e (v=xy), é
[
(xyx)^2(xy)^{-3}.
]
Ele se reduz à identidade usando a relação de trança (xyx=yxy) e suas consequências por inversão e conjugação. O verificador executa uma busca finita por reescritas locais e registra o número de palavras exploradas.

## Abelianização

Na abelianização, a relação (u^2=v^3) fornece
[
2[u]-3[v]=0.
]
Como (gcd(2,3)=1), o quociente de (mathbb Z^2) por essa relação é isomorfo a (mathbb Z), em concordância com (H_1) do complemento de um nó.

## Relação com movimentos de Tietze

Os movimentos de Tietze permitem:
- adicionar ou remover um gerador definido por uma palavra nos demais;
- adicionar ou remover um relator que já pertence ao subgrupo normal dos relatores;
- substituir uma relação por consequência equivalente.

A mudança ((x,y)\leftrightarrow(u,v)) é invertível pelas fórmulas acima. A equivalência das apresentações, portanto, é algébrica e não depende de uma coincidência numérica de invariantes.

## Verificador e limites

`scripts/tietze_stage516.py` implementa palavras reduzidas, as substituições e uma busca por aplicações da relação de trança. Essa busca é um certificado computacional para a palavra concreta verificada, não um algoritmo geral para decidir igualdade no grupo apresentado. A prova algébrica acima explica a transformação conceitual; a CI verifica as identidades finitas codificadas.

## Bibliografia preliminar

- D. Rolfsen, *Knots and Links*, apresentações de grupos de nós.
- C. C. Adams, *The Knot Book*, grupo do trevo.
- J. H. C. Whitehead e trabalhos posteriores sobre apresentações; para Tietze, consultar fonte histórica e texto algébrico confiável.

Bibliografia preliminar; conferir edição e paginação antes de citação formal. Nenhuma alegação de originalidade ou prioridade.

## Homologação

Aguardar CI.

## Homologação

CI `49608194088` concluída com **success**; job `verify` aprovado. O verificador confirmou as substituições inversas, a transformação do relator de trança e a redução da relação na direção inversa por reescritas locais. A busca de reescrita foi finita e específica à palavra testada, conforme os limites descritos acima.
