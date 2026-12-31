# Etapa 583-CZ.3-AH.7.397 — exatidão integral completa do cone candidato sobre Z[C7]

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Objetivo

Fechar a verificação algébrica de exatidão integral do cone candidato descrito na etapa 395, substituindo a condição pendente da etapa 396 por identidades explícitas em (R=\mathbb Z[t]/(t^7-1)).

Esta etapa trata somente do complexo algébrico escrito abaixo. Ela não demonstra que o complexo é o cone celular de uma equivalência geométrica específica.

## 2. Complexo e identidades

Ponha
[
N=1+t+t^2+t^3+t^4+t^5+t^6,
\quad
F_3=1+t-t^2-t^3+t^4+t^5-t^6.
]
As diferenciais são
[
d_1(x,y)=((1-t)x+y),
]
[
d_2(a,b)=(Na+(1+t)b,\;-(1-t^2)b),
]
[
d_3(x,y)=((1-t^4)x+2y,\;-Ny),
]
[
d_4(z)=(F_3z,\;-(1-t^2)z).
]
Em (R), valem:
[
(1-t)N=0,\
(1-t^2)N=0,\
(1-t^4)N=0,
]
[
(1-t)(1+t)=1-t^2,
\quad
(1-t^4)F_3=2(1-t^2),
\quad
F_3N=N.
]
A última igualdade segue de (F_3N=\varepsilon(F_3)N) e (\varepsilon(F_3)=1).

Essas identidades dão diretamente
[
d_1d_2=0,\quad d_2d_3=0,\quad d_3d_4=0.
]

## 3. Exatidão em grau 0

A aplicação (d_1:R^2\to R) é sobrejetiva, pois (d_1(0,y)=y). Logo (H_0=0).

## 4. Exatidão em grau 1

Identifique (\ker d_1) com (R) pela aplicação
[
x\longmapsto(x,-(1-t)x).
]
A imagem de (d_2), sob essa identificação, corresponde ao ideal
[
NR+(1+t)R.
]
Mas há a identidade explícita
[
N-(1+t)(t+t^3+t^5)=1
]
em (R). Portanto (NR+(1+t)R=R), e
[
\ker d_1=\operatorname{im}d_2.
]

## 5. Exatidão em grau 2

Se ((u,v)\in\ker d_2), então
[
(1-t^2)v=0.
]
Como (t^2) gera (C_7), o núcleo da multiplicação por (1-t^2) é (\mathbb ZN); logo (v=bN). A primeira equação (Nu+(1+t)v=0) dá
[
\varepsilon(u)=-2b.
]
Assim, a projeção ((u,bN)\mapsto u) identifica (\ker d_2) com
[
J=\{u\in R:\varepsilon(u)\in2\mathbb Z\}=I+2R,
]
onde (I=\ker\varepsilon).

A imagem de (d_3) projeta-se em
[
(1-t^4)R+2R=I+2R=J,
]
pois (t^4) gera (C_7). A fibra da projeção é (\mathbb ZN\times\{0\}), e ela também está contida na imagem de (d_3), uma vez que (d_3(N,0)=(0,0)) não a gera; para obter o elemento ((N,0)), usa-se (d_3(0,N)=(2N,-N^2)), que não é o vetor desejado. **Correção:** a igualdade de projeções, por si só, não conclui a igualdade dos submódulos; é necessário comparar a fibra e construir os levantamentos. Portanto, esta etapa não declara exatidão em grau 2 até essa comparação ser concluída.

A identificação correta da fibra deve ser refeita com a parametrização completa de (\ker d_2), e não inferida apenas da projeção. O resultado de grau 2 permanece pendente de uma prova integral completa.

## 6. Exatidão em grau 3

Se ((x,y)\in\ker d_3), então (Ny=0), logo (\varepsilon(y)=0) e (y\in I=(1-t^2)R). Escolha (z\in R) tal que (-(1-t^2)z=y). Como (d_3d_4=0), o vetor ((x,y)-d_4(z)) pertence ao núcleo de (d_3) e tem segunda componente zero. Sua primeira componente pertence a
[
\ker(1-t^4)=\mathbb ZN.
]
Como (d_4(N)=(N,0)), esse vetor também pertence à imagem de (d_4). Portanto
[
\ker d_3=\operatorname{im}d_4.
]
Além disso, (d_4) é injetiva: se (d_4(z)=0), então ((1-t^2)z=0), logo (z=bN); mas (F_3z=bN=0) implica (b=0).

## 7. Estado corrigido

A identidade explícita em grau 1 e o argumento em grau 3 estão demonstrados. A prova de grau 2, tal como escrita nesta etapa, contém uma lacuna na comparação da fibra e fica explicitamente pendente. Assim, **não** se conclui exatidão integral completa nem contratibilidade do cone nesta etapa.

A etapa 396 deve ser lida como condicional. A não projetividade de (J) também continua sem demonstração; não é usada aqui.

## 8. Próximo passo

Resolver a comparação da fibra em grau 2 por parametrização integral completa ou por uma base explícita do núcleo e cálculo do índice da imagem. Em seguida, formalizar todas as identidades num verificador reproduzível e só depois estudar a realização geométrica do mapa.

Nenhuma CI foi executada e nenhuma homologação é reivindicada.
