# Etapa 342 — Apresentação de Reidemeister–Schreier do núcleo — 15/12/2026

## Objetivo

Construir uma apresentação finita explícita do subgrupo
\[
K=\ker(G\longrightarrow V_4),\qquad [G:K]=4,
\]
ao qual a Etapa 341 reduziu toda classe de \(H^1(C_3,G)\).

Escrevemos \(a=g_{68}, b=g_{665}, c=g_{668}\). Pelo certificado equivariante da Etapa 337, as imagens são
\[
a\mapsto m_3,\qquad b\mapsto m_1,\qquad c\mapsto m_3.
\]
Identificamos \(V_4\cong\mathbb F_2^2\) pela base \((m_1,m_2)\), com \(m_3=m_1+m_2\). Logo os vetores de \(a,b,c\) são, respectivamente, \((1,1),(1,0),(1,1)\).

## Transversal e geradores

Escolhemos a transversal
\[
T=\{1,b,c,bc\},
\]
representando os quatro elementos de \(V_4\). O método de Reidemeister–Schreier fornece os geradores não triviais
\[
s(t,x)=t x\overline{tx}^{-1},
\]
para \(t\in T\), \(x\in\{a,b,c\}\). Após descartar os laços triviais, obtemos nove geradores, como previsto pelo posto de Schreier:
\[
1+[G:K](3-1)=1+4\cdot2=9.
\]

O verificador constrói cada palavra literalmente no grupo livre e mantém a correspondência entre cada aresta de Schreier e seu gerador.

## Relatores

Para cada um dos dois relatores \(A,B\) da apresentação de \(G\) e cada representante \(t\in T\), reescrevemos
\[
tAt^{-1},\qquad tBt^{-1}
\]
no alfabeto de Schreier. Resultam oito relatores. Cada reescrita termina no coset identidade, e a apresentação é a apresentação de Reidemeister–Schreier de \(K\).

## Ação induzida

Aplicamos a substituição \(\sigma\) às nove palavras de Schreier e reescrevemos cada imagem no alfabeto dos nove geradores. Todas as imagens retornam ao coset identidade, verificando computacionalmente que os geradores transformados pertencem a \(K\).

A ação ambiental já preserva o relator normal de \(G\) (Etapa 340) e preserva \(K\), por ser o núcleo de um quociente equivariante. Ainda assim, o certificado explícito de combinações dos oito relatores de Schreier que demonstra a preservação da apresentação reescrita fica como obrigação técnica separada; não se declara esse certificado concluído nesta etapa.


## Apresentação alternativa na base meridiana

Um segundo verificador independente, scripts/borromean_stage342_reidemeister_schreier_kernel_presentation.py, usa a transversal mais direta

\[
T'=\{1,m_1,m_2,m_3\},
\]

que é preservada pela ação cíclica. Seus nove geradores são indexados por \(s_{ij}\), com \(i,j\in\{1,2,3\}\), e têm a forma

\[
s_{ij}=m_i m_j m_{i\oplus j}^{-1},
\]

onde \(m_0=1\) e o índice \(i\oplus j\) é a multiplicação no grupo de Klein. Os oito relatores são as reescritas de \(tR_2t^{-1}\) e \(tR_3t^{-1}\) para os quatro cosets.

Nessa base, a ação induzida fica especialmente simples:

\[
\boxed{\sigma(s_{ij})=s_{i+1,j+1}},
\]

com índices cíclicos \(1\to2\to3\to1\). Os nove geradores se dividem em três órbitas de comprimento três:
\[
(s_{11},s_{22},s_{33}),\quad
(s_{12},s_{23},s_{31}),\quad
(s_{13},s_{21},s_{32}).
\]

O verificador expande cada relator de Schreier de volta ao grupo livre e confirma a igualdade literal com o conjugado correspondente do relator original. Essa base meridiana e a base em Tietze acima são duas apresentações exatas do mesmo subgrupo \(K\), com vantagens diferentes: a primeira simplifica a ação de \(C_3\); a segunda mantém os geradores próximos da apresentação reduzida original.

## Resultado e limites

Obtivemos uma apresentação finita com nove geradores e oito relatores, além das imagens explícitas dos nove geradores pela simetria. Isto torna concreta a redução da Etapa 341 e prepara o cálculo da norma
\[
g\sigma(g)\sigma^2(g)=1
\]
em \(K\).

Não foi classificado \(H^1(C_3,K)\), nem \(H^1(C_3,G)\). A apresentação de Schreier é um avanço estrutural, não uma solução da equação de cociclo.

## Reprodutibilidade

O script \texttt{scripts/borromean_stage342_reidemeister_schreier_kernel.py} reconstrói o quociente, a transversal, os geradores, os oito relatores e a reescrita das imagens de \(\sigma\) a partir dos certificados das Etapas 329, 332 e 337.

**Classificação:** construção algébrica exata e reproduzível; certificado independente de preservação dos relatores de Schreier e classificação de cociclos permanecem em aberto. Nenhuma alegação de originalidade ou prioridade.
