# AH.7.723 — projeções oblíquas orientadas entre planos normais adjacentes

**Data:** 31/12/2026  
**Branch:** main

## Objetivo

A AH.722 mostrou que a projeção ortogonal sucessiva entre os planos normais do arco R1 falha como identificação orientada global: a primeira restrição perde posto e as outras três invertem orientação. Esta etapa testa projeções oblíquas ao longo de direções racionais escolhidas individualmente em cada junção.

## Definição

Se (N_i=d_i^\perp) e (N_{i+1}=d_{i+1}^\perp), escolha uma direção (r_i\in\mathbb Q^3) tal que
[
r_i\cdot d_i\ne0,\qquad r_i\cdot d_{i+1}\ne0.
]
A projeção paralela a (r_i) sobre (N_{i+1}) é
[
P_i(v)=v-\frac{v\cdot d_{i+1}}{r_i\cdot d_{i+1}}r_i.
]
A segunda condição torna a projeção bem definida. A primeira garante que sua restrição a (N_i) é injetiva: o núcleo da projeção em (mathbb R^3) é (\operatorname{span}(r_i)), e (r_i\notin N_i). Como ambos os planos têm dimensão dois, a restrição é um isomorfismo.

## Escolhas racionais e certificados

Para as quatro junções, foram escolhidas:
[
r_1=(1,0,0),\
r_2=(0,1,1),\
r_3=(0,0,1),\
r_4=(1,0,0).
]
Os produtos com os tangentes fonte e alvo são:
[
(r_i\cdot d_i)=(1/2,-2,-1,2),
]
[
(r_i\cdot d_{i+1})=(2,-1,-1,1/2).
]
Todos são não nulos.

Nas bases normais orientadas da AH.720, as matrizes das quatro restrições são:
[
M_1=\begin{pmatrix}1/3&0\\1/6&1/4\end{pmatrix},\quad
M_2=\begin{pmatrix}0&5\\-1/2&1\end{pmatrix},
]
[
M_3=\begin{pmatrix}-9/10&9/2\\-1/10&-1/2\end{pmatrix},\quad
M_4=\begin{pmatrix}328/45&0\\172/45&4\end{pmatrix}.
]
Seus determinantes são:
[
\det M_i=\left(\frac1{12},\frac52,\frac9{10},\frac{1312}{45}\right)>0.
]

Logo, as quatro projeções oblíquas são isomorfismos de planos normais e preservam a orientação induzida pelas bases da AH.720.

## Implementação

Criados:
- `scripts/audit_normal_plane_oblique_projections.py`
- `scripts/tests/test_normal_plane_oblique_projections.py`

O auditor usa aritmética racional exata e verifica:
1. uma direção por junção;
2. (r_i\cdot d_i\ne0) e (r_i\cdot d_{i+1}\ne0);
3. a matriz (2\times2) da restrição;
4. determinante não nulo e positivo.

Os testes incluem as quatro aplicações válidas, direção contida no plano normal fonte, direção paralela ao plano normal alvo e quantidade insuficiente de direções. Workflow atualizado para push e pull request.

## Interpretação e limites

A projeção oblíqua fornece, em cada junção, uma identificação linear racional, invertível e orientada entre os dois planos normais. Isso corrige as duas falhas específicas detectadas na AH.722.

Ainda não se demonstrou que essas quatro identificações possam ser realizadas por um único campo transversal contínuo ao longo do arco, nem que seções transversais coladas formem um tubo PL embutido. As projeções são mapas lineares entre planos distintos, não uma construção de vizinhança nem uma isotopia ambiente. A extensão com fronteira fixa e a homologação de G2 continuam abertas.

## CI

CI Verify oriented tangle transcription, execução 53027981852, job 164197119770: 228 testes, OK, success.
