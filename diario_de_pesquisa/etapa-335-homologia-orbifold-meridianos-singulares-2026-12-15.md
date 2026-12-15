# Etapa 335 — Homologia do orbifold e meridianos singulares — 15/12/2026

## Resultado

A verificação matemática da CI [49488203003](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49488203003) passou. O certificado está em:

`certificados/borromean_stage335_orbifold_homology_and_singular_meridians.json`.

Seja \(G=\pi_1(M)\) o grupo do complemento hiperbólico de Borromean, com:

[
H_1(M;\mathbb Z)\cong\mathbb Z^3
=\langle[m_1],[m_2],[m_3]\rangle.
]

A simetria \(C_3\) permuta ciclicamente os três meridianos. Pela Etapa 334, a extensão orbifold é split:

[
\Gamma=G\rtimes C_3.
]

## 0. Grupo orbifold e volume exato

Na base semissimplicial reduzida, o grupo orbifold é o produto semidireto

[
\Pi=G\rtimes_\sigma C_3,
]

com gerador de simetria \(t\), relação \(t^3=1\) e conjugação

[
\begin{aligned}
tg_{68}t^{-1}&=g_{68}^{-1}g_{665}g_{668},\\
tg_{665}t^{-1}&=g_{68}^{-1}g_{665},\\
tg_{668}t^{-1}&=g_{665}^{-1}.
\end{aligned}
]

Os dois relatores de \(G\) são os dois relatores distintos da apresentação reduzida da Etapa 318. O elemento \(t\) é o gerador de isotropia de ordem três.

A única cúspide do quociente tem grupo periférico \(\mathbb Z^2\), sem isotropia na extremidade. O meridiano-longitude marcado pode ser escolhido como \((m_1,\lambda_1^{-1})\); as outras duas marcações são conjugadas ciclicamente por \(t\).

O centralizador de \(t\) tem estrutura \(C_3\times\mathbb Z\): a parte infinita é o grupo cíclico de translações ao longo do eixo singular. Seu gerador primitivo \(h\) ainda não foi expresso como palavra nos geradores \(g_{68},g_{665},g_{668}\).

Como o complemento Borromeano se decompõe em dois octaedros ideais regulares, seu volume é \(2v_8\), onde \(v_8\) é o volume do octaedro ideal regular. O quociente orbifold tem grau três, portanto

[
\boxed{\operatorname{Vol}(M/C_3)=\frac{2v_8}{3}.}
]

A verificação correspondente está em certificados/borromean_stage335_orbifold_group_and_volume.json, com script scripts/borromean_stage335_orbifold_group_and_volume.py. A CI completa da Etapa 335 executou os dois verificadores com sucesso.

## 1. Coinvariantes da ação em homologia

A abelianização do produto semidireto é:

[
\Gamma_{\mathrm{ab}}
\cong H_1(G;\mathbb Z)_{C_3}\oplus(C_3)_{\mathrm{ab}}.
]

O módulo de coinvariantes é:

[
\frac{\mathbb Z^3}
{\langle m_2-m_1,\ m_3-m_2,\ m_1-m_3\rangle}
\cong\mathbb Z.
]

As relações identificam as três classes meridianas. O cálculo dos divisores determinantes e dos fatores de Smith foi feito exatamente no verificador.

Como o fator cíclico permanece independente e tem ordem três:

[
\boxed{H_1^{\mathrm{orb}}(\mathcal O;\mathbb Z)
\cong\Gamma_{\mathrm{ab}}
\cong\mathbb Z\oplus\mathbb Z/3.}
]

O gerador livre é a classe comum dos três meridianos; o gerador de torção é a classe do elemento de simetria \(t\), com \(3t=0\).

## 2. Cúspida do quociente

As três cúspides são permutadas transitivamente. O quociente tem uma única cúspide, com seção transversal toroidal, e não há locus singular na extremidade cuspídea.

## 3. Restrição sobre os meridianos singulares

Todo estabilizador não trivial da ação \(C_3\) tem ordem três. Um gerador de isotropia projeta-se não trivialmente no quociente \(C_3\); caso contrário, pertenceria ao grupo hiperbólico torsion-free \(G\), o que é impossível.

Como o gerador de isotropia tem ordem três, sua classe na abelianização é de torção. A projeção \(\Gamma_{\mathrm{ab}}\to C_3\) identifica essa torção com o fator \(\mathbb Z/3\). Portanto, cada gerador local de isotropia representa uma das classes:

[
\boxed{+[t]\quad\text{ou}\quad-[t].}
]

Essa conclusão não determina quantas componentes tem o enlace geodésico singular: componentes diferentes podem ter classes conjugadas ou não, e a abelianização não distingue tais possibilidades.

## 4. O que foi e não foi determinado

**Demonstrado:**
- \(H_1^{\mathrm{orb}}\cong\mathbb Z\oplus\mathbb Z/3\);
- a órbita das três cúspides produz uma cúspide toroidal;
- cada gerador local de isotropia de ordem três tem classe de torção não nula, igual a \(\pm[t]\).

**Em aberto:**
- número de componentes do enlace singular;
- classes de conjugação dos estabilizadores;
- tipo de nó/enlace e números de ligação;
- apresentação mais explícita do grupo orbifold.

## Próxima etapa

Etapa 336: estudar a classificação de conjugação dos elementos de ordem três em \(\Gamma=G\rtimes C_3\). Em particular, reduzir a questão a cociclos não abelianos para a ação \(\sigma\), determinar quais classes correspondem a eixos geodésicos distintos e verificar se a topologia do quociente impõe restrições ao número de componentes singulares. Não deduzir esse número apenas de \(H_1^{\mathrm{orb}}\).
