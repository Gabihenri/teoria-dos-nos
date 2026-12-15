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
