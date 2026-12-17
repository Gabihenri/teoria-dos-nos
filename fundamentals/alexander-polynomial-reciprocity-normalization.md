# Simetria do polinômio de Alexander: prova determinantal

## 1. Hipóteses

Seja (F) uma superfície de Seifert conexa e orientável de gênero (g), com uma componente de bordo. Escolha uma base integral de (H_1(F;mathbb Z)), de posto (2g), e matriz de Seifert (Vin M_{2g}(mathbb Z)).

Defina
[
D_V(t)=det(V-tV^T).
]

A matriz antissimétrica (V-V^T) representa, a menos da convenção global de sinal, a forma de interseção algébrica em (H_1(F;mathbb Z)). Para uma superfície conexa com uma componente de bordo, essa forma é unimodular simplética. Em particular,
[
D_V(1)=det(V-V^T)=1.
]

## 2. Relação de reciprocidade

Começamos diretamente:
[
D_V(t^{-1})=det(V-t^{-1}V^T).
]
Como a matriz tem dimensão (2g), podemos retirar (t^{-1}) de cada uma das (2g) linhas:
[
D_V(t^{-1})=t^{-2g}det(tV-V^T).
]
Agora,
[
tV-V^T=-(V^T-tV).
]
O fator (-1) em dimensão par não altera o determinante. Além disso,
[
det(V^T-tV)=det((V-tV^T)^T)=D_V(t).
]
Portanto,
[
oxed{D_V(t^{-1})=t^{-2g}D_V(t).}
]

Multiplicando por (t^{-g}), obtemos o representante simétrico:
[
oxed{Delta_K(t)=t^{-g}D_V(t),qquad
Delta_K(t^{-1})=Delta_K(t).}
]

A igualdade (Delta_K(1)=1) segue de (D_V(1)=1).

## 3. O que foi provado e o que depende da topologia

A relação de reciprocidade é uma identidade determinantal, dada a dimensão par (2g). A avaliação (D_V(1)=1) usa a unimodularidade da forma de interseção da superfície de Seifert.

A independência do resultado em relação à superfície (F) continua dependendo do teorema topológico de equivalência-S. A identidade acima, por si só, não prova que duas superfícies distintas geram matrizes equivalentes-S.

## 4. Consequência para o cálculo do tréfoil

Para a matriz já registrada
[
V=egin{pmatrix}1&0\-1&1end{pmatrix},
]
temos (g=1) e
[
D_V(t)=t^2-t+1.
]
Logo,
[
t^{-1}D_V(t)=t-1+t^{-1},
]
que é simétrico sob (tleftrightarrow t^{-1}) e vale 1 em (t=1).

## 5. Estatuto

**Demonstrado:** reciprocidade exata (D_V(t^{-1})=t^{-2g}D_V(t)), simetrização por (t^{-g}), e normalização em (t=1), sob as hipóteses indicadas.

**Pendente:** prova topológica completa de equivalência-S e auditoria bibliográfica das convenções. Nenhuma alegação de novidade.
