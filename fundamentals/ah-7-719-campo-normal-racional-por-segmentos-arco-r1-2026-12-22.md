# AH.7.719 — campo normal racional por segmentos no arco R1

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

Construir direções normais não nulas, com coordenadas racionais, para cada segmento do arco espacial final da AH.683. Além da ortogonalidade exata, verifica-se compatibilidade de orientação entre segmentos adjacentes.

## Construção

Seja (e_3=(0,0,1)) a direção vertical de referência e (d_i=p_i-p_{i-1}) o vetor tangente do segmento (i). Define-se
[
n_i=e_3-\frac{e_3\cdot d_i}{d_i\cdot d_i}d_i.
]
É a projeção ortogonal de (e_3) no plano perpendicular a (d_i). Como os dados são racionais, todos os (n_i) são racionais.

Para os cinco segmentos:
[
egin{aligned}
d_1&=(1/2,1/2,1),&
d_2&=(2,-2,0),\
d_3&=(-2,0,-1),&
d_4&=(2,2,-1),\
d_5&=(1/2,-1,3),
end{aligned}
]
obtemos:
[
egin{aligned}
n_1&=(-1/3,-1/3,1/3),\
n_2&=(0,0,1),\
n_3&=(-2/5,0,4/5),\
n_4&=(2/9,2/9,8/9),\
n_5&=(-6/41,12/41,5/41).
end{aligned}
]

## Certificados exatos

A ortogonalidade é:
[
n_i\cdot d_i=0,qquad i=1,\ldots,5.
]

As normas quadradas são:
[
\left(\frac13,\ 1,\ \frac45,\ \frac89,\ \frac{25}{41}\right),
]
todas estritamente positivas.

Os produtos escalares adjacentes são:
[
n_1\cdot n_2=\frac13,\quad
n_2\cdot n_3=\frac45,\quad
n_3\cdot n_4=\frac{28}{45},\quad
n_4\cdot n_5=\frac{52}{369}.
]
Todos são positivos. Portanto, a interpolação linear convexa entre (n_i) e (n_{i+1}) nunca passa pelo vetor zero: se ((1-t)n_i+tn_{i+1}=0), os dois vetores seriam antiparalelos e seu produto escalar seria negativo.

## Implementação

Criados:
- `scripts/audit_r1_piecewise_normal_field.py`
- `scripts/tests/test_r1_piecewise_normal_field.py`

O auditor verifica aritmética racional, segmentos não degenerados, projeção normal não nula, ortogonalidade exata e positividade dos produtos escalares adjacentes. O workflow de CI foi atualizado para push e pull request.

## Interpretação e limites

Foi construído um campo de direções normais por segmentos, sem zeros, com compatibilidade de orientação nas junções. A interpolação não nula entre direções adjacentes fornece uma compatibilidade vetorial elementar.

Isso **não** constrói ainda uma trivialização normal PL completa em uma vizinhança tridimensional, discos transversais efetivamente colados, nem um tubo embutido de raio uniforme. Em particular, não demonstra que vizinhanças tubulares de segmentos não se intersectem globalmente, não certifica uma bola comum com fronteira fixa e não fornece isotopia ambiente. A AH.707 permanece reaberta; G2 não homologada.

## CI

CI Verify oriented tangle transcription, execução 51083121002, job 157733163702: 217 testes, OK, success.
