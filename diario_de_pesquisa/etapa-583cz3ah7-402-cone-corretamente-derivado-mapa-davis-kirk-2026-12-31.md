# Etapa 583-CZ.3-AH.7.402 — cone corretamente derivado do mapa Davis–Kirk

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Objetivo

Derivar o cone de mapeamento a partir do mapa celular da etapa 401, usando exatamente as identificações de anéis e as diferenciais da seção 11.6 de Davis–Kirk. Não reutilizar o cone candidato das etapas 395–398.

## 2. Complexos na identificação comum de anéis

A referência identifica o anel do domínio por (g\mapsto t^a), e o anel do contradomínio por (g'\mapsto t), com (a=2). Para (p=7), (q=1), (q'=2), (r=1), (r'=4), os complexos livres são:
[
C_*:\quad 0\to\Lambda\xrightarrow{t^2-1}\Lambda
\xrightarrow{N}\Lambda\xrightarrow{t^2-1}\Lambda\to0,
]
[
D_*:\quad 0\to\Lambda\xrightarrow{t-1}\Lambda
\xrightarrow{N}\Lambda\xrightarrow{t^4-1}\Lambda\to0,
]
onde (Lambda=\mathbb Z[t]/(t^7-1)) e (N=1+t+\cdots+t^6). A ordem das diferenciais é (d_3,d_2,d_1).

## 3. Mapa celular

Da etapa 401, derivada das equações (11.8)–(11.10) de Davis–Kirk:
[
F_0=1,\quad
F_1=1+t^4+t+t^5,\quad
F_2=F_1,\quad
F_3=t-t^3+t^5.
]
As equações de cadeia são:
[
(t^4-1)F_1=t^2-1,
]
[
NF_2=F_1N=4N,
]
[
(t-1)F_3=(t^2-1)F_2.
]
A augmentation de (F_3) é 1, compatível com grau (+1).

## 4. Derivação do cone

Adotamos a convenção homológica
[
\operatorname{Cone}(f)_n=D_n\oplus C_{n-1},\qquad
d_{\operatorname{Cone}}(y,x)=(d_Dy+f(x),-d_Cx).
]
Nas bases celulares ordenadas ((D_n,C_{n-1})), as diferenciais são:
[
d_1^{\rm cone}=\begin{pmatrix}t^4-1&1\end{pmatrix},
]
[
d_2^{\rm cone}=\begin{pmatrix}
N&F_1\\
0&-(t^2-1)
\end{pmatrix},
]
[
d_3^{\rm cone}=\begin{pmatrix}
t-1&F_2\\
0&-N
\end{pmatrix},
]
[
d_4^{\rm cone}=\begin{pmatrix}
F_3\\
-(t^2-1)
\end{pmatrix}.
]

As composições nulas seguem das equações de cadeia:
- (d_1d_2=0), pois ((t^4-1)N=0) e ((t^4-1)F_1=t^2-1);
- (d_2d_3=0), pois ((t-1)N=0), (NF_2=F_1N) e ((t^2-1)N=0);
- (d_3d_4=0), pois ((t-1)F_3=(t^2-1)F_2) e (N(t^2-1)=0).

## 5. Diferença em relação ao cone anterior

O cone das etapas 395–398 tinha, entre outros termos, (d_1=(1-t,1)), (F_1=1+t), termo superior (1-t^4) em (d_3) e (F_2=2). Esses dados pertenciam a outra apresentação formal e não são as matrizes do cone obtido do mapa Davis–Kirk na identificação comum de anéis desta etapa.

Assim, a exatidão demonstrada para o cone anterior não é transferida automaticamente ao cone atual. A prova de exatidão/contratibilidade do cone atual deve ser feita ou deduzida da equivalência homotópica celular efetiva, preservando as bases.

## 6. Consequência e próximo passo

O Teorema 11.35 de Davis–Kirk fornece a existência de uma equivalência homotópica com a ação (g\mapsto(g')^2) e grau (+1). O mapa de cadeias da etapa 401 é a representação celular correspondente nas identificações explicitadas. Portanto, seu cone é acíclico e, como complexo finito de módulos livres sobre (Lambda), a aciclicidade e a projetividade dos termos permitem cisão sucessiva e contratibilidade (Lambda)-linear.

O cálculo da torção de Whitehead requer agora extrair a classe de torsão deste cone **com suas bases e convenção fixadas**. A contratibilidade, sozinha, não fornece o valor da classe.

## 7. Estado epistemológico

- Mapa celular e convenções de Davis–Kirk: fundamentados na fonte e aplicados ao exemplo.
- Cone atual: derivado explicitamente da definição de cone.
- Composições consecutivas nulas: deduzidas das equações de cadeia.
- Acyclicidade do cone: decorre da equivalência homotópica efetiva.
- Contração explícita e classe em (\operatorname{Wh}(C_7)): ainda não calculadas.
- Nenhuma CI foi executada nesta etapa.

## Referência

James F. Davis e Paul Kirk, *Lecture Notes in Algebraic Topology*, seção 11.6, Teorema 11.35 e equações (11.7)–(11.10), pp. 350–352. https://webhomes.maths.ed.ac.uk/~v1ranick/papers/davkir.pdf
