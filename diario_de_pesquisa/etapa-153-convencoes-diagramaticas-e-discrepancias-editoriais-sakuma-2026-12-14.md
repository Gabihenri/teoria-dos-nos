# Etapa 153 — Convenções diagramáticas e discrepâncias editoriais de Sakuma — 14/12/2026

## 1. Objetivo

Auditar as convenções da Figura 2.5, da Proposição 2.3, da Proposição 3.6, da Figura 3.2 e da nota do apêndice do artigo de Makoto Sakuma, “On Strongly Invertible Knots” (1985). O objetivo é determinar se a discrepância algébrica da Etapa 152 pode ser explicada por uma mudança legítima de convenção, sem alterar arbitrariamente os parâmetros.

## 2. Convenção de meia-volta na Figura 2.5

A Figura 2.5 contém a legenda explícita: uma caixa rotulada \(b\) representa \(b\) *right-hand half twists*. No diagrama do modelo \(I_1\), as caixas laterais estão rotuladas por \(-c_n,\ldots,-c_1\), e não por \(c_i\).

Consequência: o parâmetro \(c_i\) do símbolo \(I_1(\alpha_1,\ldots,\alpha_n;c_1,\ldots,c_n)\) entra no desenho como uma caixa de \(-c_i\) meias-voltas à direita. Assim, para \(c_1=1\), a caixa desenhada é \(-1\) meia-volta à direita.

Essa convenção já está incorporada na notação da Proposição 2.3. Ela não autoriza substituir \(c_i\) por \(-c_i\) apenas na fórmula, mantendo inalterada a identificação de \(I_1\) feita na Proposição 3.6. Uma mudança de sinal exigiria uma nova identificação do par fortemente invertível, não uma correção local informal.

## 3. Convenção dos dois modelos na Proposição 3.6

Para um 2-bridge knot de tipo \((p,q)\), Sakuma escreve:
\[
\frac pq=[a_1,\ldots,a_n],
\]
com \(a_i\) inteiros pares não nulos. Se \(q^2\not\equiv1\pmod p\), a Proposição 3.6 apresenta as duas inversões como:
\[
I_1(a_1,a_3,\ldots,a_{n-1};
a_2/2,a_4/2,\ldots,a_n/2)
\]
e
\[
I_1(-a_n,-a_{n-2},\ldots,-a_2;
-a_{n-1}/2,-a_{n-3}/2,\ldots,-a_1/2).
\]

Para \(4_1=K(5,2)\), temos \(5/2=[2,2]\), \(2^2=4\not\equiv1\pmod5\), e os modelos são:
\[
I_1(2;1),\qquad I_1(-2;-1).
\]
A correspondência dos modelos com as duas classes de inversões fortes é, portanto, explícita na proposição.

## 4. Auditoria da Figura 3.2

A Figura 3.2(1), caso \(q^2\not\equiv1\pmod p\), identifica:
- \(f\) como rotação de \(\pi\) em torno do eixo \(\gamma\);
- \(h\) como rotação de \(\pi\) em torno do eixo \(\alpha\);
- \(fh\) como rotação de \(\pi\) em torno do eixo \(\beta\).

A prova da Proposição 3.6 afirma que \(h\) e \(fh\) dão as duas inversões não equivalentes. Para o figure-eight, isso coincide estruturalmente com a descrição por um gerador periódico de ordem dois e duas inversões fortes.

Contudo, a Figura 3.2 não fornece um mapa de identificação entre os eixos \(\alpha,\beta\) e os eixos simpliciais globais \(H,F^2H\) da triangulação \(m004\). A correspondência entre os grupos é abstrata; a atribuição dos eixos individuais ainda exige conjugação marcada que preserve a orientação de \(S^3\).

## 5. Segunda discrepância editorial: \(p/q\) versus \(q/p\)

A Proposição 3.6 define a expansão contínua como \(p/q\). A nota do apêndice, por outro lado, afirma que a coluna de frações contínuas representa \(q/p\).

Para o tipo \((p,q)=(5,2)\), a linha do figure-eight apresenta \([2,2]\). Na convenção usual:
\[
[2,2]=2+\frac12=\frac52,
\]
enquanto:
\[
\frac25=\frac{1}{2+\frac12}=\frac25
\]
não é a fração contínua \([2,2]\). Portanto, o cabeçalho/nota do apêndice não coincide com a convenção explicitada na Proposição 3.6 e com o exemplo da linha \(4_1\).

A interpretação mais econômica é que a nota do apêndice contém um erro de impressão \(q/p\) no lugar de \(p/q\). Isso é uma hipótese editorial fortemente apoiada pelo confronto interno, não uma errata formal publicada pelo autor.

Essa discrepância não resolve a incompatibilidade de sinal da Proposição 2.3: corrigir \(q/p\) para \(p/q\) mantém \([2,2]\), os parâmetros \(I_1(2;1)\) e \(I_1(-2;-1)\), e a comparação algébrica da Etapa 152.

## 6. Reauditoria da divergência algébrica

A Proposição 2.3 define:
\[
c_i=2c'_i+\delta_i,\qquad
\varepsilon_i=\prod_{j=1}^i(-1)^{\delta_j},
\]
\[
D(a)=x_{-a}+x_a,\qquad
W(a)=
\begin{cases}
\sum_{k=1}^{a}D(k),&a\geq1,\\
0,&a=0,-1,\\
-\sum_{k=1}^{|a|-1}D(k),&a\leq-2,
\end{cases}
\]
com \(x_a=t^{a-1}-2t^a+t^{a+1}\), e:
\[
\eta(t)=-
\sum_i\left\{
c'_iD\left(\sum_{j=1}^{i}\varepsilon_j\alpha_j\right)
+\delta_iW\left(\varepsilon_i\sum_{j=1}^{i}\varepsilon_j\alpha_j\right)
\right\}+r(t),
\]
onde \(r(t)\) é simétrico, de grau no máximo dois, e determinado por \(\eta(1)=\eta(-1)=0\).

Para \(I_1(2;1)\), a substituição literal dá:
\[
\eta(t)=-W(2)+r(t)=-D(1)-D(2)+r(t),
\]
portanto o coeficiente de \(t^3\) é \(-1\).

O apêndice atribui ao primeiro modelo \(I_1(2;1)\) o polinômio:
\[
[2,-1,-1,1],
\]
cujo coeficiente de \(t^3\) é \(+1\).

Para \(I_1(-2;-1)\), a substituição literal dá coeficiente \(+1\), enquanto o segundo polinômio do apêndice \([-2,1,1,-1]\) tem coeficiente \(-1\).

A convenção de meia-volta da Figura 2.5 não fornece, por si, uma alteração de sinal na fórmula: os parâmetros \(c_i\) já são os parâmetros do modelo nomeado na Proposição 2.3. A divergência continua localizada entre a fórmula e a atribuição do apêndice.

## 7. Verificação cruzada adicional

O confronto com outros itens da tabela pode testar a extensão da discrepância. Para \(6_1\), a linha \([4,2]\) produz \(I_1(4;1)\); a fórmula prevê termo de grau cinco com coeficiente \(-1\), compatível com o último coeficiente \(-1\) da entrada publicada \([-2,1,0,0,1,-1]\).

Esse exemplo mostra que a fórmula não está globalmente invertendo todos os sinais em relação à tabela. Para \(5_2\), a entrada \([4,-2]\) e o modelo \(I_1(4;-1)\) merecem uma substituição independente completa antes de qualquer conclusão geral; a simples comparação de \(4_1\) não autoriza declarar que toda a tabela está errada.

Assim, a conclusão precisa permanecer restrita: há uma incompatibilidade verificável para \(4_1\) sob a leitura literal das fórmulas e atribuições impressas. Ainda não sabemos se há uma convenção local não explicitada, erro na fórmula, erro na tabela ou erro de transcrição em algum dos parâmetros.

## 8. Estado da identificação geométrica

A análise da Figura 3.2 não fornece a identificação marcada entre:
\[
H,\quad G=F^2H
\]
e os eixos \(h,fh\) do modelo racional. A equivalência orientada exige conjugador preservador da orientação de \(S^3\); a simetria que troca as duas classes no grupo completo não pode ser usada para concluir equivalência orientada.

Também não foi identificado qual extremo do tangle quociente é o puncture especial \(*\) de KWZ. Essa marcação permanece independente da questão dos sinais de \(\eta\).

## 9. Resultados e classificação

- **Confirmado na fonte primária:** a caixa \(b\) da Figura 2.5 representa \(b\) meias-voltas à direita; as caixas \(I_1\) estão rotuladas por \(-c_i\).
- **Confirmado na fonte primária:** a Proposição 3.6 usa \(p/q\), e para \(4_1\) fornece \(I_1(2;1)\) e \(I_1(-2;-1)\).
- **Confirmado na fonte primária:** a Figura 3.2 identifica \(h\) e \(fh\) como as duas inversões no caso \(q^2\not\equiv1\pmod p\).
- **Discrepância editorial fortemente indicada:** a nota do apêndice diz \(q/p\), embora a linha \(4_1\) e a Proposição 3.6 usem \([2,2]=5/2=p/q\).
- **Incompatibilidade algébrica não resolvida:** a substituição literal da Proposição 2.3 para \(I_1(2;1)\) dá coeficiente \(t^3=-1\), mas o apêndice atribui \(+1\).
- **Não demonstrado:** qual das duas inversões geométricas \(H,G\) corresponde a \(h\) ou \(fh\) no diagrama da Figura 3.2.
- **Não determinado:** o puncture especial \(*\).

## 10. Próxima etapa

A Etapa 154 deve fazer uma verificação independente da fórmula da Proposição 2.3 para uma família de exemplos 2-bridge, começando por \(4_1\), \(5_2\) e \(6_1\), com substituição simbólica integral e comparação coeficiente a coeficiente com a tabela. Em seguida, deve-se consultar a tese de 2022 sobre cálculo do \(\eta\)-polinômio de 2-bridge knots, que apresenta uma prova da fórmula de Sakuma, para verificar se a discrepância de \(4_1\) foi discutida ou corrigida.

Não atribuir \(H\) a \(h_1/h_2\) até concluir essa auditoria e construir o mapa marcado entre os modelos.

## 11. Referências

- M. Sakuma, “On Strongly Invertible Knots”, *Algebraic and Topological Theories* (1985), pp. 176–196: Figuras 2.5 e 3.2; Proposições 2.3, 3.4 e 3.6; apêndice, tabela I. https://math.cs.kitami-it.ac.jp/~kouno/paper/Sakuma1985.pdf
- “Equivariant concordance and 2-bridge knots”, tese de mestrado, Università di Pisa, 2022. Registro institucional: https://etd.adm.unipi.it/theses/available/etd-10122022-153438/
- Diário de pesquisa, Etapas 138–152.
