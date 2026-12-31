# AH.7.724 — transporte global entre planos normais e caminhos em GL⁺(2,ℝ)

**Data:** 31/12/2026  
**Branch:** main

## Objetivo

A AH.723 construiu quatro isomorfismos racionais orientados entre planos normais consecutivos. Esta etapa compõe as quatro aplicações e verifica se a identificação global conserva orientação. Também registra por que cada matriz local pode ser ligada continuamente à identidade dentro de (GL^+(2,\mathbb R)).

## Composição exata

Se (M_i) é a matriz da aplicação da fibra normal (i) para a fibra (i+1), a composição total é
[
M_{5\leftarrow1}=M_4M_3M_2M_1.
]
Para as matrizes da AH.723, o produto racional exato é
[
M_{5\leftarrow1}=
\begin{pmatrix}
-82/15&0\\
-16/5&-1
\end{pmatrix}.
]
Seu determinante é
[
\det(M_{5\leftarrow1})=82/15
=\frac1{12}\cdot\frac52\cdot\frac9{10}\cdot\frac{1312}{45}>0.
]
Portanto, a composição é um isomorfismo linear orientado entre o primeiro e o último plano normal, nas bases escolhidas.

## Caminho contínuo em GL⁺(2,ℝ)

Para qualquer matriz real (M\in GL^+(2,\mathbb R)), escreva suas colunas como (u,v). A decomposição QR orientada fornece
[
q_1=\frac{u}{\|u\|},\qquad q_2=Jq_1,
]
onde (J) é a rotação de (90^\circ). Então
[
Q=(q_1,q_2)\in SO(2),\quad
R=\begin{pmatrix}r_{11}&r_{12}\\0&r_{22}\end{pmatrix},
]
com (r_{11}=\|u\|>0), (r_{12}=q_1\cdot v) e (r_{22}=\det(M)/r_{11}>0). Assim (M=QR).

Escolha um ângulo (	heta) tal que (Q) seja a rotação de ângulo (	heta). Defina
[
Q(t)=
\begin{pmatrix}
\cos(t\theta)&-\sin(t\theta)\\
\sin(t\theta)&\cos(t\theta)
\end{pmatrix}
]
e
[
R(t)=
\begin{pmatrix}
1+t(r_{11}-1)&tr_{12}\\
0&1+t(r_{22}-1)
\end{pmatrix}.
]
Para (t\in[0,1]), as duas entradas diagonais de (R(t)) são estritamente positivas. Logo (M(t)=Q(t)R(t)) é contínuo, (M(0)=I), (M(1)=M) e (det M(t)>0) em todo o intervalo. Isso demonstra que (GL^+(2,\mathbb R)) é conexo por caminhos e que cada uma das quatro transições AH.723 admite uma deformação contínua de matrizes invertíveis orientadas até a identidade.

## Implementação

Criados:
- `scripts/audit_global_normal_plane_transport.py`
- `scripts/tests/test_global_normal_plane_transport.py`

O auditor recompõe as quatro matrizes com aritmética racional exata, calcula o produto e verifica que o determinante composto coincide com o produto dos determinantes locais e é positivo. Os testes verificam a matriz global exata e rejeitam direções locais inválidas. O workflow foi atualizado para push e pull request.

## Limites matemáticos

A conexão por caminhos em (GL^+(2,\mathbb R)) é uma afirmação sobre matrizes em coordenadas de fibras. Não fornece automaticamente um campo de seções transversais em (mathbb R^3), não controla o tamanho nem a interseção de discos transversais, e não constrói uma vizinhança tubular embutida. Tampouco prova que a deformação seja fixa na fronteira do disco do tangle.

O resultado global é uma identificação linear orientada entre os extremos do arco, acompanhada da prova de existência de caminhos nas quatro fibras coordenatizadas. A construção de um tubo PL embutido e a isotopia ambiente R1 permanecem abertas. G2 não é homologada.

## CI

Pendente de execução e inspeção dos logs.
