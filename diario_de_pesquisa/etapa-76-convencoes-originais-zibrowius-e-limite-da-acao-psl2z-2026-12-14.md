# Etapa 76 — Convenções originais de Zibrowius e limite da ação PSL(2,Z) — 14/12/2026

## 1. Fonte primária recuperada

Foi localizada a referência citada como Zib23b em *Thin links and Conway spheres*:

Claudius Zibrowius, *On symmetries of peculiar modules, or δ-graded link Floer homology is mutation invariant*, Journal of the European Mathematical Society 25 (2023), 2949–3006, DOI 10.4171/JEMS/1201. Versão preliminar: arXiv:1909.04267.

Fontes:
- https://doi.org/10.4171/JEMS/1201
- https://arxiv.org/abs/1909.04267
- https://arxiv.org/pdf/1909.04267

## 2. Definição da parametrização

Na seção 1, Zibrowius define uma parametrização da fronteira por um círculo orientado S¹ que passa pelos quatro endpoints. Escolhe-se um endpoint distinguido, denominado primeiro endpoint. A partir dele, seguindo a orientação de S¹, numeram-se os quatro endpoints e os quatro arcos consecutivos recebem os nomes a,b,c,d (ou s1,s2,s3,s4).

Na Figura 6 do artigo, os endpoints aparecem:
- 1 no alto à esquerda;
- 2 embaixo à esquerda;
- 3 embaixo à direita;
- 4 no alto à direita.

Os arcos são a à esquerda, b embaixo, c à direita e d em cima. Logo, a orientação do círculo de parametrização, nessa figura, percorre a sequência 1→2→3→4→1. Essa orientação é dado da parametrização; não deve ser confundida automaticamente com a orientação positiva induzida por dx∧dy em um retângulo plano.

## 3. Observação 3.2: ação e geradores

A Observação 3.2 afirma que a ação natural de SL(2,Z) em R²\\Z² induz uma ação no quatro-punctured sphere. Os geradores indicados são:
\[
M_1=\begin{pmatrix}1&0\\1&1\end{pmatrix},
\qquad
M_2=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
\]
Eles induzem os half-twists \tau_1 e \tau_2, respectivamente, ilustrados na Figura 17.

O texto identifica esses half-twists com os geradores do grupo de tranças B_3 que fixa o puncture correspondente ao primeiro tangle end. Também explica que PSL(2,Z) é isomorfo a B_3 modulo o centro, gerado pelo full twist das três strands.

## 4. Ação explícita sobre slopes

Adotando a convenção já usada neste estudo, em que o slope p/q é representado pelo vetor coluna (q,p), a ação é:
\[
M_1(q,p)^T=(q,p+q)^T
\quad\Rightarrow\quad
p/q\longmapsto(p+q)/q=p/q+1,
\]
e
\[
M_2(q,p)^T=(q+p,p)^T
\quad\Rightarrow\quad
p/q\longmapsto p/(q+p).
\]
Portanto:
\[
\boxed{\tau_1(s)=s+1,\qquad \tau_2(s)=\frac{s}{1+s}.}
\]
As fórmulas são consequências algébricas diretas das matrizes publicadas. Os casos de denominador zero são interpretados em QP¹ por continuidade/projetivização.

## 5. Identificação condicional com os endpoints kht++

A apresentação retangular reconstruída do kht++ tem endpoints:
- T0: superior esquerdo;
- T1: superior direito;
- B0: inferior esquerdo;
- B1: inferior direito.

Se a identificação geométrica do retângulo com a Figura 6 de Zibrowius for a usual, então:
\[
T_0\leftrightarrow1,\quad B_0\leftrightarrow2,\quad
B_1\leftrightarrow3,\quad T_1\leftrightarrow4.
\]
Sob essa identificação, os emparelhamentos reconstruídos na Etapa 73 ficam:
- T4_1: (1,4) e (2,3);
- T_b: (1,2) e (4,3).

Isso coincide com os dois padrões horizontal/vertical ilustrados nas parametrizações padrão do artigo de Zibrowius. A correspondência é, contudo, condicional: ainda precisamos verificar que a figura/entrada atlas de kht++ usa exatamente a mesma orientação de S¹ e a mesma escolha do primeiro endpoint.

## 6. Limite crucial: puncture distinguido

A ação PSL(2,Z) da Observação 3.2 é descrita com o primeiro puncture fixado. Já a rotação de pi/2 mencionada na seção 7.8 de *Thin links and Conway spheres* é uma operação geométrica sobre um dos tangles antes da soma. A rotação pode transportar o endpoint distinguido para outro endpoint.

Consequentemente, não se pode simplesmente atribuir M1, M2, ou um produto deles à rotação sem:
1. identificar qual endpoint do diagrama é o primeiro/destacado;
2. acompanhar esse endpoint durante a rotação;
3. especificar a reidentificação da fronteira após a rotação;
4. expressar a reidentificação na mesma parametrização orientada a,b,c,d.

Se o puncture distinguido mudar, primeiro é necessário compor com uma mudança de marcação que retorne ao chart escolhido. Essa mudança pode alterar a expressão matricial.

## 7. Consequência para o problema 0 versus 4

As matrizes M1 e M2 agora fornecem geradores geometricamente interpretados e suas ações em slopes. Elas não explicam, por si só, a discrepância entre r(0) no KWZ22 e r(4) no KWZ24 para T4_1. O candidato s↦s+4 é M1⁴ na convenção atual, mas não há evidência que a mudança de apresentação entre os dois trabalhos seja exatamente quatro half-twists positivos \tau_1. Essa hipótese permanece não demonstrada.

## 8. Classificação

- **Fonte primária localizada:** Zibrowius, Observação 3.2 e Figura 17.
- **Demonstrado a partir das matrizes:** \tau_1(s)=s+1 e \tau_2(s)=s/(1+s), com vetor (q,p).
- **Identificação condicional:** endpoints do retângulo kht++ com os labels 1,2,3,4 da Figura 6.
- **Não determinado:** qual endpoint é o primeiro/destacado nos dados específicos T4_1 e T_b do atlas.
- **Não determinado:** expressão matricial da rotação de pi/2 da seção 7.8.
- **Não demonstrado:** que o deslocamento 0→4 corresponda a M1⁴.

A próxima etapa deve auditar os arquivos KWZ21a/atlas e a orientação do tangle para confirmar ou rejeitar a identificação condicional, em vez de inferir a marcação apenas pelos emparelhamentos.
