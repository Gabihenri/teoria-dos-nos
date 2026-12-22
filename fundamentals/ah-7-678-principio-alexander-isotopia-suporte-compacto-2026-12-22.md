# AH.7.678 — princípio de Alexander para isotopias com suporte compacto

**Data:** 22/12/2026  
**Branch:** main  
**Natureza:** resultado teórico; ainda sem certificado computacional de um patch concreto.

## Problema

AH.676–AH.677 fornecem isotopias ambientais explícitas, mas as transformações não têm suporte compacto. Para relacionar movimentos locais de Reidemeister à isotopia ambiente relativa ao exterior, precisamos de um mecanismo que mantenha fixa toda a região fora de uma bola ou disco de suporte.

## Teorema (forma radial do truque de Alexander)

Seja (B\subset\mathbb R^3) a bola unitária fechada e seja
[
h:B\longrightarrow B
]
um homeomorfismo que fixa pontualmente a fronteira (\partial B). Estenda-se (h) por identidade fora de (B). Para (t\in(0,1]), defina
[
H_t(x)=
\begin{cases}
t\,h(x/t),&\|x\|\le t,\\
x,&\|x\|\ge t,
\end{cases}
\qquad H_0(x)=x.
]

Então:
1. (H_t) é contínua na interface (\|x\|=t), pois (h(u)=u) para (u\in\partial B).
2. (H_t) é um homeomorfismo: no interior da bola de raio (t), é conjugada por dilatação a (h); fora dela, é identidade. A inversa é dada pela mesma fórmula com (h^{-1}).
3. (H_0=\mathrm{id}) e (H_1=h).
4. Cada (H_t) fixa ponto a ponto (\mathbb R^3\setminus\operatorname{int}(B)). Portanto, a isotopia tem suporte contido em (B).
5. A continuidade conjunta em ((t,x)), inclusive em (t=0), segue de (h(B)=B): para (\|x\|\le t), tanto (x) quanto (t h(x/t)) têm norma no máximo (t), logo (\|H_t(x)-x\|\le 2t).

Assim, (H_t) é uma isotopia ambiente com suporte compacto.

## Consequência para tangles

Se um movimento local puder ser representado por um homeomorfismo (h) de uma bola que fixa sua fronteira ponto a ponto, o teorema produz uma isotopia ambiente que não altera o exterior da bola. A construção é exatamente relativa à fronteira do suporte.

## Limite essencial

O teorema **não constrói** o homeomorfismo local (h) para R1, R2 ou R3, nem prova que os patches geométricos já implementados satisfazem as hipóteses. Essa é a próxima obrigação: fornecer, para cada movimento, uma extensão (h) explícita e verificar que é homeomorfismo da bola, fixa a fronteira e leva o patch inicial ao final.

Também não se deve confundir um homeomorfismo de diagramas no disco com um homeomorfismo espacial da bola. A extensão 3D precisa ser demonstrada separadamente.

## Classificação

Teorema geral demonstrado sob a hipótese explícita de homeomorfismo da bola fixando a fronteira. Não é ainda um certificado de isotopia para nenhum dos patches R1/R2/R3 existentes. Nenhuma nova homologação computacional é reivindicada. G2 permanece sem homologação.
