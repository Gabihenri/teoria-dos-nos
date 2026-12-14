# Etapa 70 — Significado do slope racional e questão aberta em KWZ22 — 14/12/2026

**Estado:** identificada a distinção conceitual central que impede interpretar diretamente a diferença \(0\leftrightarrow4\) como longitude versus slope da componente racional. KWZ22 formula explicitamente essa questão como problema em aberto.

## 1. Resultado textual decisivo em KWZ22

Em *Khovanov homology and strong inversions*, §3:
- Theorem 3.1 afirma que, para uma inversão forte, o invariante tem a forma
  \[
  \widetilde{\mathrm{Kh}}(T_{K,h})=r_1(k)\cup s_{2n_1}(\infty)\cup\cdots\cup s_{2n_N}(\infty).
  \]
- Theorem 3.2 prova computacionalmente que, para nós com até nove cruzamentos, \(k\) é divisível por 4 e cada \(n_i=2\).
- A Tabela 1 registra para \(4_1\) o slope \(k=0\) e \(N=2\) componentes especiais.
- Logo depois, os autores observam expressamente que o slope \(k\) da componente racional pode não coincidir com o slope da longitude racional do nó e formulam Question 3.4: qual é o significado geométrico/topológico desse slope e ele é sempre divisível por 4?

Isso impede interpretar \(k\) como a própria longitude racional. O enquadramento preferido do tangle é definido em §1 por condições de fechamento: \(\tau(0)\) corresponde à cirurgia pela longitude de Seifert e \(\tau(\infty)\) é o unknot. Mas o slope \(k\) da curva \(r_1(k)\) no invariante é outro dado, que os autores dizem não ter interpretação geométrica conhecida no artigo.

## 2. Comparação correta com KWZ24

Em *Thin links and Conway spheres*:
- §7.6 descreve \(T_{4_1}\) como tangle cujo duplo recobrimento ramificado é o exterior do figure-eight; \(\infty\)-fechadura é o unknot.
- A Tabela 1 registra a componente racional \(r_1(4)\) para \(T_{4_1}\), além de duas componentes especiais \(s_4(\infty)\).
- O mesmo §7.6 afirma que as componentes racionais dos invariantes HFT e Khovanov têm o mesmo slope.

Portanto, temos dois dados publicados:
- KWZ22: tangle preferido associado à inversão forte do figure-eight, \(r_1(0)\), com duas componentes especiais;
- KWZ24: tangle \(T_{4_1}\), \(r_1(4)\), com duas componentes especiais.

A igualdade do tipo e do número das componentes especiais não prova que as marcações de fronteira sejam as mesmas. A diferença pode estar na identificação da fronteira, mas não se pode deduzir isso apenas dos números.

## 3. Matriz candidata, apenas condicional

Na convenção usada em KWZ24, a matriz
\[
A=\begin{pmatrix}1&0\\4&1\end{pmatrix}
\]
atua sobre o vetor de slope \((q,p)\) e envia \(p/q\) a \(p/q+4\). Assim, \(0\mapsto4\) e \(\infty\mapsto\infty\).

Isso mostra que existe uma classe de mapeamento da esfera quatro-pontuada que realiza exatamente a transformação numérica observada, preservando o slope \(\infty\). É apenas uma candidata algébrica. Não há ainda demonstração de que essa seja a mudança de marcação entre os modelos dos dois artigos, nem identificação dos arcos que ela leva uns aos outros.

## 4. Correção necessária às etapas anteriores

A etapa 69 dizia corretamente que o representante preferido de KWZ22 é normalizado pelas fechaduras 0 e \(\infty\), mas a comparação pode induzir a leitura errada de que \(k=0\) significa que a componente racional é a longitude. Isso é falso como interpretação geral: KWZ22 destaca precisamente que o slope da componente racional pode diferir da longitude racional. A questão 3.4 permanece explicitamente aberta no artigo.

Também não devemos tratar a diferença 0 versus 4 como um simples erro de enquadramento já explicado. O que temos é:
1. um parâmetro \(k\) do invariante de KWZ22, sem interpretação geométrica conhecida ali;
2. um slope 4 na marcação usada em KWZ24;
3. uma transformação modular candidata que leva 0 a 4 e fixa \(\infty\), sem prova de que corresponda à mudança real entre as marcações.

## 5. Próxima investigação

A próxima fonte prioritária é o banco KWZ21a citado pela Tabela 1 de KWZ24. Ele contém as palavras kht++ e orientações de tangle que produzem os dados absolutos. Devemos:
1. recuperar a apresentação geométrica completa do exemplo \(T_{4_1}\), não apenas sua palavra Morse e orientação superior;
2. reconstruir a marcação da fronteira e os arcos de referência que determinam \(0,\infty\);
3. comparar esses arcos com a parametrização de KWZ22 e a Figura 13 de KWZ24;
4. testar a matriz candidata \(A\) nos quatro punctures e nos arcos, não apenas nos slopes;
5. manter a identificação das duas inversões fortes separada dessa comparação de marcações.

## 6. Fontes primárias

- Kotelskiy, Watson e Zibrowius, *Khovanov homology and strong inversions*, Open Book Series 5 (2022), §§1–3, Theorems 3.1–3.2, Table 1, Question 3.4. DOI 10.2140/obs.2022.5.223. https://msp.org/obs/2022/5-1/obs-v5-n1-p10-p.pdf
- Kotelskiy, Watson e Zibrowius, *Thin links and Conway spheres*, Compositio Math. 160 (2024), §7.6, Table 1 e referências KWZ21a. DOI 10.1112/S0010437X24007152. https://www.cambridge.org/core/journals/compositio-mathematica/article/thin-links-and-conway-spheres/7E6B29AF00C22F45123EED9AE7F1EEA8
- Banco KWZ21a: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres.html

## 7. Classificação

- **Fato confirmado:** KWZ22 Table 1 dá \(k=0\) e \(N=2\) para \(4_1\).
- **Fato confirmado:** KWZ22 Theorem 3.2 estabelece divisibilidade por 4 para \(k\) nos nós tabulados até nove cruzamentos.
- **Fato confirmado:** KWZ22 Question 3.4 pergunta pelo significado geométrico/topológico de \(k\) e se a divisibilidade por 4 vale sempre.
- **Fato confirmado:** KWZ24 Table 1 dá \(r_1(4)\) para \(T_{4_1}\).
- **Fato confirmado:** \(A=\begin{pmatrix}1&0\\4&1\end{pmatrix}\) leva \(0\) a \(4\) e fixa \(\infty\), na convenção de slope \(p/q\).
- **Não demonstrado:** que \(A\) seja a mudança de marcação entre KWZ22 e KWZ24.
- **Não demonstrado:** que \(k\) seja uma longitude ou um slope cirúrgico.
- **Não demonstrado:** correspondência entre o modelo marcado de KWZ21a e os arcos das figuras de KWZ22/KWZ24.

Pesquisa em andamento; sem alegação de originalidade ou prioridade. Esta etapa pertence exclusivamente ao estudo de teoria dos nós.
