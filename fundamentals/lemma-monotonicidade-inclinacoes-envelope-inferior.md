# Lema — monotonicidade das inclinações no envelope inferior afim

## Enunciado

Seja (I\subseteq\mathbb R) um intervalo e seja
[
f(x)=\min_{i\in\{1,\ldots,n\}}(b_i+m_i x)
]
o envelope inferior de uma família finita de funções afins. Se uma reta de inclinação (m_i) é minimizadora em (x_1), e uma reta de inclinação (m_j) é minimizadora em (x_2>x_1), então
[
m_i\ge m_j.
]
Em particular, ao percorrer o domínio da esquerda para a direita, as inclinações das retas ativas nunca aumentam. Após remover retas idênticas ou dominadas, o número de mudanças estritas de inclinação é no máximo (r-1), em que (r) é o número de inclinações distintas disponíveis.

## Demonstração

A hipótese de atividade em (x_1) implica
[
b_i+m_i x_1\le b_j+m_j x_1,
]
enquanto a atividade de (j) em (x_2) implica
[
b_j+m_j x_2\le b_i+m_i x_2.
]
Somando as desigualdades após reorganizar os termos, obtemos
[
(m_i-m_j)(x_2-x_1)\ge0.
]
Como (x_2-x_1>0), segue (m_i\ge m_j).

A segunda afirmação decorre de que uma sequência não crescente de inclinações distintas pode mudar no máximo (r-1) vezes.

## Aplicação ao problema de duas camadas

Em cada lado de uma transição primária de MST, a família de árvores primariamente ótimas é fixa. Cada árvore (T) fornece uma reta secundária
[
Q_T(\delta)=b_T+m_T\delta.
]
Logo, o minimizador secundário pode trocar várias vezes, mas as inclinações ativas devem ser não crescentes conforme (delta) aumenta. Esta propriedade fornece um teste estrutural independente para a saída da AH.466.

## Limites

O lema é uma afirmação geral sobre envelopes inferiores de funções afins. Sua aplicação às árvores geradoras é combinatória e não constitui invariante topológico de nós ou enlaces.
