# Etapa 583-CZ.3-AH.7.301 — compensação pela fibra da união total

**Data:** 17/12/2026  
**Branch:** \`main\`

## 1. Pergunta

Na AH.7.300 provamos que, quando uma fibra dupla
\[
\Phi^{-1}(Y)=\{S,S\cup\{i\}\}
\]
tem um par \(C_4\) inteiramente dentro de seu cover mínimo \(S\), a fibra da união total \(U\) tem pelo menos quatro representantes.

Isso ainda não controla quantas fibras duplas distintas podem ser compensadas pela mesma fibra superior. Nesta etapa, fortalecemos o lema e medimos essa multiplicidade em 5×5.

## 2. Lema reforçado: a fibra total tem pelo menos seis representantes

**Proposição.** Sob as hipóteses acima, se existem \(a,b\in S\) com
\[
|B_a\cap B_b|\geq2,
\]
então
\[
\boxed{|\Phi^{-1}(U)|\geq6.}
\]

### Prova

Como \(S\) é uma cobertura inclusion-minimal de \(Y\), cada gerador \(B_j\), \(j\in S\), possui um elemento privado. Os dois elementos distintos de \(B_a\cap B_b\), junto com os elementos privados de \(B_a,B_b\) e dos demais geradores de \(S\), dão
\[
|Y|\geq |S|+2.
\]

Defina
\[
X=U\setminus Y,\quad R=[m]\setminus(S\cup\{i\}),\quad
C_j=B_j\setminus Y\quad(j\in R).
\]
Como \(B_i\subseteq Y\), os \(C_j\) cobrem \(X\). Nenhum \(C_j\) é vazio: se \(B_j\subseteq Y\), então \(S\cup\{j\}\) seria uma terceira representação de \(Y\).

Escrevendo \(q=|X|\) e \(r=|R|\), temos
\[
r=m-|S|-1>m-|Y|=q.
\]
Além disso, \(q\geq1\), pois \(R\) não é vazio e todos os \(C_j\) são não vazios.

**Lema auxiliar de coberturas.** Se \(r>q\geq1\) conjuntos não vazios cobrem um conjunto \(X\) de \(q\) elementos, então existem pelo menos três subfamílias distintas que ainda cobrem \(X\).

Para provar, tome uma subfamília inclusion-minimal \(J\). Cada membro de \(J\) tem um elemento privado distinto; logo \(|J|\leq q<r\). Se houver pelo menos dois índices fora de \(J\), então \(J\) e suas duas extensões individuais já dão três coberturas. Caso exista exatamente um índice externo \(k\), então \(|J|=q=r-1\). Os \(q\) elementos privados de \(J\) esgotam \(X\), de modo que cada membro de \(J\) é exatamente seu singleton privado. Como \(C_k\neq\varnothing\), podemos substituir o singleton correspondente a qualquer \(x\in C_k\) por \(C_k\), obtendo uma terceira cobertura distinta.

Assim, existem três subfamílias distintas \(T_1,T_2,T_3\subseteq R\) que cobrem \(X\). Para cada uma,
\[
\Phi(S\cup T_\ell)=U
\quad\text{e}\quad
\Phi(S\cup T_\ell\cup\{i\})=U,
\]
pois \(S\) cobre \(Y\) e \(B_i\subseteq Y\). São seis subconjuntos distintos. Portanto \(|\Phi^{-1}(U)|\geq6\). \(\square\)

### Consequência para a energia

Se \(n_U=|\Phi^{-1}(U)|\), a contribuição dessa única fibra para \(P\) satisfaz
\[
(n_U-1)(n_U-3)\geq(6-1)(6-3)=15.
\]
O lema garante, portanto, uma reserva de energia de pelo menos 15 sempre que houver uma fibra dupla com \(C_4\) interno ao seu cover mínimo.

Isso não prova que essa reserva compensa todas as fibras duplas da família: várias fibras duplas podem compartilhar a mesma fibra total. Essa multiplicidade é o objeto do censo seguinte.

## 3. Censo exato de multiconjuntos 5×5

Enumeramos os
\[
\binom{31+5-1}{5}=324.632
\]
multiconjuntos de cinco geradores não vazios no universo de cinco elementos. A enumeração por multiconjuntos é suficiente porque permutar os índices preserva as multiplicidades das fibras, a conectividade, a cobertura e a existência de \(C_4\).

Entre eles, 246.239 são conectados, cobridores e têm \(C_4\).

Resultados para famílias que possuem ao menos uma fibra dupla cujo cover mínimo contém um par \(C_4\):

| Estatística | Resultado |
|---|---:|
| Famílias com pelo menos uma dessas fibras duplas | 11.085 |
| Incidências totais de fibras duplas desse tipo | 12.150 |
| Menor tamanho observado da fibra total | **6** |
| Maior número dessas fibras duplas numa família | 4 |
| Menor \(P_U-D_{\mathrm{int}}\) observado | **14** |

Aqui \(D_{\mathrm{int}}\) é o número de fibras duplas com \(C_4\) dentro do cover mínimo, e
\[
P_U=(n_U-1)(n_U-3)
\]
é somente a contribuição da fibra da união total para \(P\).

Distribuição do tamanho \(n_U\) da fibra total nas 11.085 famílias:

| \(n_U\) | Famílias |
|---:|---:|
| 6 | 810 |
| 10 | 2.520 |
| 12 | 1.800 |
| 14 | 375 |
| 15 | 450 |
| 16 | 1.480 |
| 17 | 290 |
| 18 | 1.500 |
| 19 | 480 |
| 20 | 720 |
| 21 | 270 |
| 22 | 150 |
| 23 | 150 |
| 24 | 90 |

No censo 5×5, a contribuição da fibra total excede o número de fibras duplas internas em todas as famílias da subclasse; a menor folga é 14. Trata-se de uma verificação finita exata, não de uma prova em dimensão arbitrária.

## 4. O que ainda não foi resolvido

A fibra total compensa a subclasse das fibras duplas com \(C_4\) interno ao cover mínimo no censo 5×5. Porém, três obstáculos permanecem:

1. fibras duplas com \(C_4\) envolvendo o índice redundante \(i\);
2. fibras duplas com \(C_4\) envolvendo índices externos a \(S\cup\{i\}\);
3. multiplicidade de associações quando várias fibras duplas apontam para a mesma fibra grande, possivelmente diferente da fibra total.

Não somamos \(P_U\) repetidamente: em cada família, a contribuição da fibra total foi contabilizada uma única vez.

## 5. Artefatos e reprodutibilidade

- \`scripts/verify_stage583cz3ah7_301_top_fibre_compensation.py\`
- \`scripts/tests/test_stage583cz3ah7_301_top_fibre_compensation.py\`
- \`.github/workflows/verify-stage583cz3ah7-301.yml\`

O script enumera os 324.632 multiconjuntos, calcula as fibras exatas, identifica certificados de fibras duplas, conta os pares \(C_4\) internos aos covers mínimos e registra a multiplicidade em relação à fibra total.

## 6. Estado científico

**Provado:** uma fibra dupla com \(C_4\) dentro do cover mínimo força \(|\Phi^{-1}(U)|\geq6\), e portanto contribuição \(P_U\geq15\).

**Computacionalmente exato:** censo 5×5 dos 324.632 multiconjuntos; 11.085 famílias na subclasse; 12.150 incidências; \(P_U-D_{\mathrm{int}}\geq14\) em todas elas.

**Em aberto:** obter controle global que inclua as outras posições de \(C_4\), sem contar repetidamente uma mesma fibra grande; provar \(P\geq D\) e, separadamente, a conjectura principal \(\mu\leq2^{m-1}\) em dimensão arbitrária.

## 7. CI e homologação

A CI [\`50019193204\`](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50019193204) concluiu com sucesso: o censo exato 5×5 e os testes unitários passaram. A execução usou o commit \`940ae50f80e52ddcd268d5631634d973b84beea5\`, que já continha o verificador e os testes; os commits posteriores registraram o diário e o índice, sem alterar o código auditado.
