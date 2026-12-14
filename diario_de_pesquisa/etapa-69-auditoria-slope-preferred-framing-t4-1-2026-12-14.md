# Etapa 69 — Auditoria do slope e do enquadramento preferido de \(T_{4_1}\) — 14/12/2026

**Estado:** revisão da discrepância entre \(k=0\) em KWZ22 e \(r_1(4)\) em KWZ24. A etapa 68 comparou os valores sem explicitar uma diferença essencial de enquadramento. A comparação direta fica suspensa.

## 1. O que KWZ22 efetivamente fixa

Em *Khovanov homology and strong inversions*, §1, os autores distinguem:
- equivalência de tangles quocientes, que fixa a fronteira apenas como conjunto;
- tangle enquadrado (*framed tangle*), que fixa a fronteira ponto a ponto.

Os autores escolhem um representante preferido para cada inversão forte: a 0-fechadura deve corresponder à cirurgia pela longitude de Seifert, e a \(\infty\)-fechadura deve ser o unknot (equivalentemente, a cirurgia de slope infinito, que devolve \(S^3\)). Essa escolha fixa o enquadramento do tangle.

No §3, Theorem 3.1, o invariante de Khovanov desse representante tem a forma
\[
\widetilde{\mathrm{Kh}}(T_{K,h})=
r_1(k)\cup \underbrace{s_2(\infty)\cup\cdots\cup s_2(\infty)}_{n},
\qquad k\in4\mathbb Z.
\]
A Table 1 dá para \(4_1^\star\) o valor \(k=0\) e \(n=2\). O asterisco indica que as duas inversões fortes têm o mesmo invariante não graduado. Os autores dizem expressamente que o slope da componente racional não precisa coincidir com o slope da longitude racional e deixam como Questão 3.3 a interpretação geométrica/topológica desse inteiro.

## 2. O que KWZ24 fixa para \(T_{4_1}\)

Em *Thin links and Conway spheres*, §7.6, os autores dizem que o exterior do figure-eight é o duplo recobrimento ramificado de um tangle \(T_{4_1}\), e que a \(\infty\)-fechadura é o unknot. Também dizem que escolher a outra inversão forte produz o tangle espelhado.

A Tabela 1 de KWZ24 registra:
\[
\widetilde{\mathrm{Kh}}(T_{4_1})=
s_4(\infty):\delta_-^3+\delta_-^4
\quad\text{e}\quad
r_1(4):\delta_-^3.
\]
A passagem de \(s_2\) em KWZ22 para \(s_4\) em KWZ24 é compatível com a convenção de agrupar o par de componentes especiais conjugadas; não resolve, por si só, o slope racional.

O ponto documental decisivo: §7.6 de KWZ24 afirma a propriedade cap-trivial (\(\infty\)-fechadura unknot), mas não afirma que o tangle apresentado está no representante preferido de KWZ22, isto é, não identifica explicitamente a 0-fechadura com a longitude de Seifert.

## 3. Conclusão corrigida sobre \(0\) versus \(4\)

Não se deve dizer que os dois números são o mesmo parâmetro sem uma identificação marcada da fronteira. KWZ22 fixa um enquadramento preferido; KWZ24, na descrição de \(T_{4_1}\), só explicita a condição cap-trivial. Como a equivalência de tangles não enquadrados permite mudanças na identificação da fronteira, as duas apresentações podem representar o mesmo exterior ramificado sem serem o mesmo tangle enquadrado.

Uma mudança de enquadramento pode agir por um elemento do grupo modular da esfera com quatro punctures e deslocar o slope racional. Na coordenada usual \(s\), uma translação \(s\mapsto s+4\) levaria 0 a 4. Isso é uma **possibilidade condicional**, não uma identificação demonstrada do mapa que relaciona os diagramas publicados.

Assim:
- **Confirmado:** KWZ22, representante preferido, \(k=0\) para \(4_1^\star\).
- **Confirmado:** KWZ24, tangle cap-trivial \(T_{4_1}\), componente racional \(r_1(4)\).
- **Confirmado:** KWZ22 separa equivalência não enquadrada e tangle enquadrado.
- **Confirmado:** KWZ24 não declara em §7.6 que sua marcação é a marcação preferida de KWZ22.
- **Não demonstrado:** que a diferença seja exatamente uma translação \(s\mapsto s+4\).
- **Não demonstrado:** qual mapa de fronteira transforma a marcação de KWZ24 na marcação preferida de KWZ22.
- **Não demonstrado:** correspondência entre a palavra kht++ de \(T_{4_1}\) e a inversão numerada \(4_1^1\) ou \(4_1^2\).

## 4. Próximo teste matemático/documental

1. Recuperar o diagrama enquadrado de \(T_{4_1}\) usado no banco KWZ21a e identificar no bordo os arcos que representam meridiano e longitude de Seifert no duplo recobrimento.
2. Calcular qual fechamento racional corresponde à longitude de Seifert nessa marcação.
3. Comparar com a marcação preferida de KWZ22. Se a mudança for uma translação de quatro unidades, escrever a matriz em uma convenção declarada e verificar seu efeito sobre os slopes e sobre a orientação.
4. Só então identificar a inversão forte e reutilizar essa marcação na construção de \(T_b\).

## 5. Fontes primárias

- Kotelskiy, Watson e Zibrowius, *Khovanov homology and strong inversions*, Open Book Series 5 (2022), §§1 e 3, especialmente Theorem 3.1, Table 1 e Question 3.3. DOI 10.2140/obs.2022.5.223. https://msp.org/obs/2022/5-1/obs-v5-n1-p10-p.pdf
- Kotelskiy, Watson e Zibrowius, *Thin links and Conway spheres*, Compositio Math. 160 (2024), §7.6 e Table 1. DOI 10.1112/S0010437X24007152. https://arxiv.org/abs/2105.06308

## 6. Correção do registro anterior

A etapa 68 tratou a discrepância \(0\leftrightarrow4\) como se ambos fossem automaticamente o mesmo slope em uma mesma marcação. Essa formulação foi excessiva. A conclusão correta é que há duas descrições com condições de enquadramento explicitadas de modo diferente; a relação entre as marcações ainda precisa ser construída. A hipótese de re-enquadramento por quatro unidades permanece apenas como teste.

Pesquisa em andamento; sem alegação de originalidade ou prioridade. Esta etapa pertence exclusivamente ao estudo de teoria dos nós.
