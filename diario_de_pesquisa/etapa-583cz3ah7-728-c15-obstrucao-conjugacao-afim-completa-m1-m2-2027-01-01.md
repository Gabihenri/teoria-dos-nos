# AH.7.728-C15 — obstrução à conjugação afim completa M1–M2

**Data:** 2027-01-01  
**Estado:** identidade algébrica exata; CI dedicada aguardando execução.

## Problema

A AH.727 excluiu uma conjugação linear integral com origem fixa. Nesta etapa permitimos uma translação arbitrária no toro. Uma conjugação afim teria a forma
\[
F(x)=Px+\beta,\qquad P\in GL(4,\mathbb Z),\quad \beta\in\mathbb R^4/\mathbb Z^4.
\]
Independentemente de \(\beta\), a parte linear deve satisfazer \(PH_1=H_2P\).

## Solução completa do intertwining linear

Escrevendo \(P=(p_{ij})\), a solução inteira geral de \(PH_1=H_2P\) é
\[
P=\begin{pmatrix}
2u&2t-2w&0&0\\
b-s&-q+3c&b&c\\
A&3w&A+3u&t\\
s&q&0&0
\end{pmatrix},
\qquad A,b,c,u,w,t,s,q\in\mathbb Z.
\]
A parametrização resulta da resolução das equações lineares e das condições de integralidade: as entradas livres correspondentes satisfazem \(p_{31}=A\), \(p_{32}=3w\), \(p_{33}=A+3u\), e as demais relações exibidas.

O determinante fatoriza exatamente:
\[
\det P=2(-Ac+bt-3cu)(qu-st+sw).
\]
Em particular, \(\det P\) é par para toda solução inteira.

## Conclusão

Não existe \(P\in GL(4,\mathbb Z)\) que satisfaça \(PH_1=H_2P\). Logo, **não existe conjugação afim entre as ações de toro M1 e M2**, qualquer que seja o vetor de translação \(\beta\). O termo afim não pode corrigir a ausência de uma parte linear unimodular.

A identidade do determinante é algébrica e exata. O verificador testa a parametrização e a fatoração em uma caixa finita de parâmetros; a conclusão universal decorre da fatoração simbólica apresentada, não da amostragem.

## Limites

O resultado compara apenas as ações afins de toro especificadas. Não prova que os grupos cristalográficos correspondentes sejam abstratamente não isomorfos, não classifica conjugação entre M1 e M3 e não identifica o espaço de colagem C15 com qualquer modelo M_i. Não resolve \(Wh(C_{15})\).

## Reprodutibilidade

- Verificador: `verificadores/ah7728_c15_full_affine_intertwiner_obstruction_m1_m2.py`.
- Workflow: `.github/workflows/ah7728-c15-full-affine-intertwiner-obstruction.yml`.
- CI: aguardando execução observável.
