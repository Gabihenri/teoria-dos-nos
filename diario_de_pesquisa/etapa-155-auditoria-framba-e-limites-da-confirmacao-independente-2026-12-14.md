# Etapa 155 — Auditoria de Framba e limites da confirmação independente — 14/12/2026

## 1. Objetivo

Examinar a dissertação de Giovanni Framba, *Equivariant concordance and 2-bridge knots* (Università di Pisa, 2022), indicada na Etapa 154 como fonte secundária que prova a fórmula de Sakuma e apresenta uma tabela de eta-polinômios até nove cruzamentos. Em paralelo, examinar a publicação posterior de Alessio Di Prisa e Giovanni Framba, *A new invariant of equivariant concordance and results on 2-bridge knots*, *Algebraic & Geometric Topology* 25 (2025), 1117–1132.

A distinção entre os dois invariantes é essencial: o artigo de 2025 calcula o polinômio do butterfly link e introduz o moth polynomial; isso não é automaticamente o eta-polinômio de Sakuma associado ao eixo fixo.

## 2. Acesso à dissertação de 2022

O registro oficial da Università di Pisa confirma:
- autor: Giovanni Framba;
- título: *Equivariant concordance and 2-bridge knots*;
- sessão de defesa: 28/10/2022;
- disponibilidade: integral;
- arquivo listado: Tesi_Framba.pdf, 4,61 MB.

O resumo institucional afirma que a dissertação:
1. estuda o eta-polinômio de nós 2-bridge;
2. apresenta uma prova da fórmula de Sakuma, que havia sido enunciada sem demonstração no artigo de 1985;
3. fornece exemplos de aplicação;
4. termina com uma tabela de eta-polinômios de nós 2-bridge até nove cruzamentos.

O endereço direto do PDF aparece no registro institucional:
https://etd.adm.unipi.it/theses/available/etd-10122022-153438/unrestricted/Tesi_Framba.pdf

Nesta sessão, a página HTML do registro foi acessível, mas a requisição do arquivo PDF retornou erro de acesso. As buscas textuais adicionais também não localizaram trechos indexados da demonstração ou da tabela. Portanto, **a dissertação foi identificada e sua descrição bibliográfica foi confirmada, mas seu conteúdo matemático não foi auditado**.

Não atribuímos a Framba qualquer correção, comentário ou concordância específica com as discrepâncias observadas em Sakuma.

## 3. Publicação posterior de Di Prisa–Framba (2025)

Foi localizado e lido o artigo:
A. Di Prisa e G. Framba, “A new invariant of equivariant concordance and results on 2-bridge knots”, *Algebraic & Geometric Topology* 25 (2025), 1117–1132, DOI 10.2140/agt.2025.25.1117.
Texto integral:
https://msp.org/agt/2025/25-2/agt-v25-n2-p12-s.pdf

O artigo contém três informações relevantes para nosso problema.

### 3.1 Convenções dos modelos I₁

Na Seção 2.3, os autores retomam os modelos de Sakuma para nós 2-bridge e escrevem \(p/q=[a_1,\ldots,a_n]\), com os coeficientes pares e não nulos. Apresentam as duas estruturas fortemente invertíveis, incluindo os modelos \(I_1\) com parâmetros \(\alpha_i,c_i\). A involução do diagrama \(I_1\) é a rotação de \(\pi\) em torno do eixo vertical.

Essa exposição posterior é compatível com a forma da Proposição 3.6 de Sakuma usada em nossas etapas anteriores. Não fornece, porém, uma identificação geométrica marcada dos eixos \(H,G\) da triangulação \(m004\).

### 3.2 O artigo distingue dois cálculos diferentes

Na Seção 3, os autores calculam o eta-function do butterfly link \(L_b(K)\) e chamam o resultado de butterfly polynomial. A Proposição 3.2 fornece uma fórmula explícita:
\[
\eta_{L_b(K)}(t)=
\sum_i c_i(t^{\sigma_i}+t^{-\sigma_i})-2\sum_i c_i,
\qquad
\sigma_i=\frac12\sum_{j=1}^{i}\alpha_j.
\]

A prova usa um domínio fundamental do recobrimento cíclico e conta cruzamentos. Esse cálculo é valioso para auditar convenções de diagramas \(I_1\), mas não pode ser confundido com a fórmula da Proposição 2.3 de Sakuma para o eta-polinômio da inversão forte. Os enlaces e as construções geométricas são diferentes.

### 3.3 Uso da Proposição 2.3 de Sakuma

Na prova da Proposição 4.2, os autores citam diretamente a Proposição 2.3 de Sakuma: se a soma dos parâmetros \(\alpha_i\) de índice ímpar é não nula, então o eta-polinômio de Sakuma não se anula.

Isso constitui uma confirmação bibliográfica independente de que a Proposição 2.3 é usada como critério de não anulação em trabalho posterior. Entretanto, o artigo não reproduz a fórmula completa de Sakuma, não recalcula os coeficientes de \(4_1\) ou \(5_2\) e não apresenta uma tabela que permita comparar os valores específicos do apêndice de 1985 com nossas substituições.

Portanto, a publicação de 2025 não resolve a discrepância algébrica localizada.

## 4. Retificação de uma suspeita levantada durante a conferência

Durante a conferência desta etapa, suspeitamos que o coeficiente de \(t^3\) do primeiro modelo de \(5_2\), \(I_1(4;-1)\), estivesse com sinal errado na Etapa 154. A expansão completa confirma o valor anterior.

Com \(c'=-1\), \(\delta=1\), \(\varepsilon=-1\), \(\alpha=4\), a Proposição 2.3 dá:
\[
\eta=D(4)-W(4)+r
=-D(1)-D(2)-D(3)+r.
\]
Para o coeficiente de \(t^3\), as contribuições em \(D(2)\) e \(D(3)\) são \(+1\) e \(-2\), respectivamente. Assim:
\[
[t^3]\eta=-(-1)=+1.
\]
Para os outros graus relevantes:
\[
[t^4]\eta=-1,\qquad [t^5]\eta=0.
\]
Logo, a tripla \((+1,-1,0)\) da Etapa 154 está correta. A suspeita de erro foi retirada; nenhuma alteração no documento da Etapa 154 é necessária.

## 5. Quadro de evidência após a consulta

| Questão | Evidência nova | Estado |
|---|---|---|
| A dissertação de Framba prova a fórmula de Sakuma? | Resumo institucional declara que sim | Confirmado bibliograficamente; prova não lida |
| A dissertação contém tabela até nove cruzamentos? | Resumo institucional declara que sim | Confirmado bibliograficamente; tabela não lida |
| Framba/Di Prisa usam a Proposição 2.3 de Sakuma? | Artigo de 2025, Proposição 4.2 | Confirmado |
| O artigo de 2025 reproduz os valores de eta de \(4_1\) e \(5_2\)? | Não; calcula butterfly polynomial e usa apenas critério de não anulação de Sakuma | Não |
| A divergência de sinal foi corrigida na literatura? | Nenhuma errata ou comparação de coeficientes foi localizada | Em aberto |
| \(H\) ou \(G\) foi identificado com \(h_1,h_2\)? | Não há mapa geométrico marcado | Em aberto |
| Qual extremo recebe \(*\)? | Sem informação nova | Em aberto |

## 6. Consequência metodológica

A fonte secundária mais promissora ainda não foi efetivamente auditada porque seu PDF não pôde ser recuperado. O artigo posterior dos mesmos autores é acessível, mas seu objeto principal é outro invariante. Não devemos usar a fórmula do butterfly polynomial como substituto da fórmula de Sakuma.

As discrepâncias identificadas nas Etapas 152 e 154 continuam sendo resultados da comparação literal entre a Proposição 2.3 e a tabela do apêndice:
- ambos os modelos de \(4_1\) divergem no coeficiente de \(t^3\);
- o primeiro modelo de \(5_2\) diverge nos graus quatro e cinco;
- os dois modelos testados de \(6_1\) coincidem nos coeficientes de grau pelo menos três.

A prova de Framba e sua tabela são agora a prioridade documental para decidir se existe uma convenção adicional ou uma correção publicada.

## 7. Resultados e classificação

- **Confirmado:** a dissertação de 2022 existe, tem acesso institucional integral declarado e seu resumo anuncia prova da fórmula e tabela até nove cruzamentos.
- **Não auditado:** conteúdo integral da dissertação, devido à falha de acesso ao PDF.
- **Confirmado:** o artigo de 2025 retoma os modelos \(I_1\), calcula o butterfly polynomial e cita a Proposição 2.3 de Sakuma para um critério de não anulação.
- **Não demonstrado:** que o artigo de 2025 valide os coeficientes específicos da tabela de Sakuma.
- **Retificação concluída:** o coeficiente \(t^3=+1\) do primeiro modelo de \(5_2\) na Etapa 154 está correto.
- **Em aberto:** origem das divergências entre a Proposição 2.3 e o apêndice.
- **Em aberto:** identificação individual de \(H,G\) com as duas inversões de Sakuma.
- **Em aberto:** puncture especial \(*\).

## 8. Próxima etapa

A Etapa 156 deve tentar recuperar a dissertação por uma rota institucional alternativa ou por contato bibliográfico, e localizar a seção da prova da fórmula e a tabela final. Se a recuperação continuar impossível, devemos reconstruir a prova publicada a partir das referências matemáticas que Framba utiliza, mantendo claro que isso não equivale a ter lido a dissertação.

Em paralelo, deve-se auditar o algoritmo de seis passos de Sakuma e a contagem de cruzamentos diretamente para os diagramas \(I_1(2;1)\), \(I_1(-2;-1)\) e \(I_1(4;-1)\), comparando os coeficientes de grau alto com os valores tabulados. Essa reconstrução deve ser independente da fórmula fechada da Proposição 2.3.

Não atribuir \(H\) ou \(G\) a \(h_1,h_2\) enquanto a divergência de eta e a identificação geométrica marcada não forem resolvidas.

## 9. Referências

- M. Sakuma, “On Strongly Invertible Knots”, *Algebraic and Topological Theories* (1985), pp. 176–196. https://math.cs.kitami-it.ac.jp/~kouno/paper/Sakuma1985.pdf
- G. Framba, *Equivariant concordance and 2-bridge knots*, dissertação de mestrado, Università di Pisa, 2022. Registro: https://etd.adm.unipi.it/theses/available/etd-10122022-153438/
- A. Di Prisa e G. Framba, “A new invariant of equivariant concordance and results on 2-bridge knots”, *Algebraic & Geometric Topology* 25 (2025), 1117–1132. https://doi.org/10.2140/agt.2025.25.1117
- Diário de pesquisa, Etapas 150–154.
