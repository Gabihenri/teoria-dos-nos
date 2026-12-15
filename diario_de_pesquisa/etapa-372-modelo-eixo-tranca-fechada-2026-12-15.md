# Etapa 372 — Modelo candidato pelo eixo de uma trança fechada — 15/12/2026

## Objetivo

Procurar uma realização concreta para os dados homológicos do eixo fixo. A construção candidata usa a trança pura
[
\beta=(\sigma_1\sigma_2^{-1})^3\in B_3
]
e seu eixo de trança.

## 1. Identificação do fecho Borromeano

Fiedler e Kurlin, *Recognizing Trace Graphs of Closed Braids*, Osaka Journal of Mathematics 47 (2010), pp. 885–909, Exemplo 6.2, afirmam explicitamente que o fecho de
[
(\sigma_1\sigma_2^{-1})^3
]
é o enlace Borromeano. O artigo também apresenta a palavra de trança e seus invariantes cíclicos na Figura 15.

Fonte:
https://livrepository.liverpool.ac.uk/3004871/1/trace-graphs-closed-braids.pdf

## 2. Verificação algébrica da palavra

A palavra tem seis eventos:
[
\sigma_1,\ \sigma_2^{-1},\ \sigma_1,\ \sigma_2^{-1},\ \sigma_1,\ \sigma_2^{-1}.
]
A permutação induzida é a identidade, portanto o fecho tem três componentes.

Rastreando as etiquetas das três cordas, os cruzamentos são:
[
+ (1,2),\quad -(1,3),\quad +(2,3),\quad
-(1,2),\quad +(1,3),\quad -(2,3).
]
Cada par aparece uma vez com sinal positivo e uma vez com sinal negativo. Assim,
[
lk(L_1,L_2)=lk(L_1,L_3)=lk(L_2,L_3)=0,
]
como esperado para os Borromeanos.

## 3. Eixo da trança

O fecho vive no toro sólido complementar ao eixo de trança. Cada componente do fecho de uma trança pura de três cordas encontra cada disco meridional do toro sólido uma vez, com orientação positiva. Portanto, para o eixo (A_{br}),
[
lk(A_{br},L_i)=+1,\qquad i=1,2,3.
]
O eixo de trança é um unknot. Logo o par candidato tem exatamente os dados da matriz de ligações da Etapa 366:
[
\Lambda=
\begin{pmatrix}
0&0&0&1\\
0&0&0&1\\
0&0&0&1\\
1&1&1&0
\end{pmatrix}.
]

## 4. Simetria combinatória da palavra

A permutação cíclica de rótulos
[
1\mapsto2\mapsto3\mapsto1
]
leva a sequência de seis eventos à mesma sequência deslocada ciclicamente por duas posições. Os sinais são preservados.

Isso é uma verificação exata de simetria combinatória da palavra de cruzamentos. Não é, por si só, uma construção de uma isometria de ordem três do par espacial formado pelo fecho e seu eixo.

## 5. O que foi e não foi identificado

A construção produz um eixo de trança candidato com:
- eixo não enodado;
- linking (+1) com cada componente Borromeano;
- a mesma matriz de ligações do eixo geométrico da pesquisa.

Mas **não provamos que (A_{br}) seja isotópico ao eixo fixo (A) da ação de ordem três estudada nas Etapas 332–362**, relativamente ao enlace Borromeano marcado. Os números de ligação e o tipo unknot do eixo não bastam para essa identificação.

Também não contamos os cruzamentos mistos (A_{br}-L_i) em um diagrama plano de quatro componentes. Os seis eventos da palavra de trança são cruzamentos entre as componentes Borromeanas, não cruzamentos com o eixo.

## 6. Próximo passo

Comparar o grupo periférico do complemento do par candidato
[
S^3\setminus(A_{br}\cup L_1\cup L_2\cup L_3)
]
com a extensão geométrica não preenchida que precisamos recuperar. A identificação deve preservar os meridianos marcados, a longitude do eixo e a ação (C_3), não apenas a matriz de ligações.

## Reprodutibilidade

- Script: `scripts/borromean_stage372_closed_braid_axis_candidate.py`
- Certificado: `certificados/borromean_stage372_closed_braid_axis_candidate.json`
- Workflow: `.github/workflows/borromean-stage372.yml`

**Classificação:** modelo candidato rigoroso para o eixo com dados homológicos corretos, sustentado pela identificação publicada do fecho Borromeano; identificação com o eixo fixo geométrico original ainda não demonstrada.

## Verificação CI

A execução [49503871960](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49503871960) terminou com `success`. O script rastreou a permutação das cordas, os seis cruzamentos assinados, os três números de ligação nulos e a simetria cíclica combinatória; o certificado JSON foi reproduzido sem diferenças.
