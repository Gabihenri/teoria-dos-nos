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

O maior expoente é 23 e o menor é -25; a amplitude em A é 48. Como a relação entre bracket e Jones usa (A=t^{-1/4}) e a multiplicação por uma monômia determinada pelo writhe apenas desloca expoentes, a amplitude em (t) do Jones com normalização de link de Díaz–Manchón (valor do unknot $-t^{-1/2}-t^{1/2}$) é 12:
[
operatorname{span}(V)=48/4=12.
]
A amplitude é independente da orientação escolhida.

## O que está e não está calculado

**Calculado exatamente:** o bracket completo, com coeficientes inteiros, a partir da fórmula fechada publicada.

**Dedução:** o span do Jones com normalização de link é 12; dividindo pelo fator do unknot, o Jones de nó normalizado com valor 1 no unknot tem span 11.

## Orientação, writhe e Jones completo

Landvoy, Seção 3, Figura 7 e Lema 3.1, descreve orientações admissíveis e fornece, para três caixas,
[
w=alpha_1alpha_2c_1-alpha_2alpha_3c_2+alpha_1alpha_3c_3.
]
Para as três entradas ímpares ((-3,5,7)), escolhemos a orientação admissível ((+1,-1,-1)), resultando em
[
w=3-5-7=-9.
]
A normalização é ((-A)^{-3w}langle Dangle), com (A=t^{-1/4}). Como a fonte Díaz–Manchón usa (langle\bigcirc\rangle=\delta=-A^{-2}-A^2), seu Jones de link é (delta) vezes o Jones de nó normalizado para (V_1(\bigcirc)=1).

O quociente exato do bracket por (delta), seguido da normalização pelo writhe, fornece:
[
oxed{
egin{aligned}
V_1(t)={}&t^{-1}-t^{-2}+2t^{-3}-t^{-4}+t^{-5}\
&-t^{-7}+t^{-8}-2t^{-9}+t^{-10}-t^{-11}+t^{-12}.
end{aligned}}
]
Não há termo em (t^{-6}). Esta é a convenção (V_1(\bigcirc)=1), usual para o Jones de nós.

Na convenção de Díaz–Manchón, (V=-(t^{-1/2}+t^{1/2})V_1), que tem span 12; (V_1) tem span 11. As duas convenções descrevem o mesmo invariante, diferindo pelo fator atribuído ao unknot.

**Calculado exatamente:** bracket completo, writhe pela fórmula publicada e Jones normalizado completo. O verificador executa a divisão Laurent exata e exige que todos os expoentes de (A), após a normalização, sejam múltiplos de 4.

## Reprodutibilidade

O script `scripts/verify_pretzel_kauffman_bracket.py` implementa aritmética de Laurent com dicionários de inteiros, sem dependências simbólicas externas. Os testes verificam os inteiros quânticos pequenos, o resultado completo, o span e a simetria de espelhamento dos expoentes.
