# Cálculo exato do bracket de Kauffman de P(-3,5,7)

## Fonte e fórmula

R. Díaz e P. M. G. Manchón, “Pretzel knots up to nine crossings”, arXiv:2011.09943 (2020), Seção 2, Teorema 1. A fonte define (delta=-A^{-2}-A^2) e
[
langle P(a_1,ldots,a_n)angle
=prod_{i=1}^n(A^{a_i}delta+[a_i])
+(delta^2-1)prod_{i=1}^n[a_i],
]
onde
[
[a]=A^{-2operatorname{sgn}(a)-3a}
sum_{i=1}^{|a|}(-1)^{a+i}A^{4ioperatorname{sgn}(a)}
quad(a
e0),qquad [0]=0.
]
A fonte também fixa a relação com Jones: (V(L)=(-A)^{-3w(D)}langle Dangle), após (A=t^{-1/4}), para diagrama orientado (D) de writhe (w(D)).

## Especialização

Para as três entradas:
[
[-3]=A^7-A^3+A^{-1},
]
[
[5]=A^3-A^{-1}+A^{-5}-A^{-9}+A^{-13},
]
[
[7]=A^5-A+A^{-3}-A^{-7}+A^{-11}-A^{-15}+A^{-19}.
]

Substituindo na fórmula do Teorema 1 e simplificando exatamente:
[
oxed{
egin{aligned}
langle P(-3,5,7)angle={}&A^{23}-A^{11}-A^7-A^{-1}\
&+A^{-5}+A^{-13}+A^{-17}+A^{-25}.
end{aligned}}
]

O maior expoente é 23 e o menor é -25; a amplitude em A é 48. Como a relação entre bracket e Jones usa (A=t^{-1/4}) e a multiplicação por uma monômia determinada pelo writhe apenas desloca expoentes, a amplitude em (t) é 12:
[
operatorname{span}(V)=48/4=12.
]
A amplitude é independente da orientação escolhida.

## O que está e não está calculado

**Calculado exatamente:** o bracket completo, com coeficientes inteiros, a partir da fórmula fechada publicada.

**Dedução:** o span do Jones normalizado é 12, portanto o Jones não pode ser o polinômio constante 1.

**Pendente:** fixar uma orientação explícita do diagrama padrão e calcular o writhe correspondente para escrever o Jones normalizado completo em potências de (t). O bracket não deve ser rotulado como Jones normalizado.

## Reprodutibilidade

O script `scripts/verify_pretzel_kauffman_bracket.py` implementa aritmética de Laurent com dicionários de inteiros, sem dependências simbólicas externas. Os testes verificam os inteiros quânticos pequenos, o resultado completo, o span e a simetria de espelhamento dos expoentes.
