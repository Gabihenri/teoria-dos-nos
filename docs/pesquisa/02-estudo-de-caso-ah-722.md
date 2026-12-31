# Estudo de caso: projeções entre planos normais adjacentes (AH.7.722)

## 1. Pergunta local

Considere dois segmentos consecutivos de um arco poligonal, com vetores tangentes orientados d_i,d_{i+1} em R^3. Seus planos normais são N_i=d_i^perp e N_{i+1}=d_{i+1}^perp. Uma identificação natural entre as fibras normais seria a restrição da projeção ortogonal sobre N_{i+1}. A pergunta é se essa escolha fornece, em cada junção, um isomorfismo compatível com as orientações escolhidas.

## 2. Definição do operador

Para d_{i+1} diferente de zero, a projeção ortogonal P_{i+1}:R^3 -> N_{i+1} é
$$
P_{i+1}(v)=v-\frac{v\cdot d_{i+1}}{d_{i+1}\cdot d_{i+1}}d_{i+1}.
$$
Restringimos esse operador a N_i. Escolhidas bases orientadas (n_i,m_i) e (n_{i+1},m_{i+1}), sua matriz M_i é a matriz da aplicação P_{i+1}|_{N_i}:N_i -> N_{i+1}.

Como ambos os espaços têm dimensão dois, a restrição é um isomorfismo se, e somente se, det M_i é diferente de zero. O sinal do determinante compara as orientações das bases adotadas.

## 3. Dados exatos registrados

O registro AH.7.722 informa, para a fixture espacial da AH.683,
$$
(d_1\cdot d_2,d_2\cdot d_3,d_3\cdot d_4,d_4\cdot d_5)=(0,-4,-3,-4),
$$
e as matrizes
$$
M_1=\begin{pmatrix}1/3&0\\1/6&0\end{pmatrix},\quad
M_2=\begin{pmatrix}1&1\\0&-1\end{pmatrix},
$$
$$
M_3=\begin{pmatrix}7/10&1/2\\-1/10&-1/2\end{pmatrix},\quad
M_4=\begin{pmatrix}52/45&-36/5\\-4/15&-4/5\end{pmatrix}.
$$
Os determinantes declarados no registro são
$$
(0,-1,-3/10,-128/45).
$$

## 4. Auditoria aritmética independente

A partir da quarta matriz transcrita, o determinante é
$$
\det M_4=\frac{52}{45}\left(-\frac45\right)-\left(-\frac{36}{5}\right)\left(-\frac4{15}\right)
=-\frac{208}{225}-\frac{144}{75}
=-\frac{640}{225}=-\frac{128}{45}.
$$
Portanto, o valor declarado é consistente com a matriz. A terceira matriz dá
$$
\det M_3=\frac{7}{10}\left(-\frac12\right)-\frac12\left(-\frac1{10}\right)=-\frac{3}{10}.
$$
Os quatro valores são coerentes com as matrizes transcritas.

## 5. Conclusão permitida

A primeira restrição não é um isomorfismo, pois tem determinante zero. As outras três são invertíveis e têm determinante negativo, logo invertem orientação relativamente às bases escolhidas.

Isso testa apenas a estratégia específica de usar projeções ortogonais sucessivas como identificação das fibras normais. Não demonstra a inexistência de outra identificação orientada, não constrói um tubo PL e não prova isotopia ambiente do arco.

## 6. Reprodutibilidade e origem

- Registro primário: fundamentals/ah-7-722-projecoes-ortogonais-entre-planos-normais-adjacentes-2026-12-22.md.
- Scripts associados: scripts/audit_normal_plane_orthogonal_projections.py e teste correspondente.
- Estado declarado no registro primário: CI pendente.
- Esta página é uma síntese editorial; não altera o registro cronológico original.

**Classificação:** cálculo exato transcrito do registro primário, com conclusão local sobre a estratégia de projeção. Não é um teorema sobre isotopia de arcos.
