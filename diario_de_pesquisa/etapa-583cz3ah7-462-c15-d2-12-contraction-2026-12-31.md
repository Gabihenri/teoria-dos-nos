# Etapa 583-CZ.3-AH.7.462-C15 — cálculo de \(d_2^{1,2}\) por contração cup com a classe de extensão

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`  
**Verificador:** \`verificadores/ah7462_c15_d2_12_contraction.py\`

## 1. Objetivo

Calculamos o diferencial
\[
d_2^{1,2}:E_2^{1,2}=H^1(C_2,\Lambda^2T_i^*)
\longrightarrow E_2^{3,1}=H^3(C_2,T_i^*),
\]
que permaneceu aberto na AH.7.461-C15.

## 2. Fórmula cohomológica

A extensão de Bieberbach é representada pela classe \(a_i=r_i^2\in H^2(C_2,T_i)\). O diferencial \(d_2\) é dado pelo produto cup com essa classe, seguido da contração equivariante
\[
\Lambda^2T_i^*\otimes T_i\longrightarrow T_i^*.
\]
Se \(f\in\ker(I+\Lambda^2H_i^T)\) representa uma classe de \(H^1(C_2,\Lambda^2T_i^*)\), então
\[
\boxed{d_2^{1,2}([f])=[\iota_{a_i}f]\in
\frac{\ker(I+H_i^T)}{(H_i^T-I)T_i^*}.}
\]
A convenção de contração é
\[
\iota_a(e_j^*\wedge e_k^*)=e_j^*(a)e_k^*-e_k^*(a)e_j^*.
\]
O verificador testa explicitamente que as relações \((\Lambda^2H_i^T-I)T_i^*\) do grupo de origem são enviadas para a rede de cobordos \((H_i^T-I)T_i^*\) do alvo. Assim, a aplicação está bem definida nos quocientes integrais.

## 3. Grupos de origem e destino

Os cálculos por Smith confirmam:
\[
\begin{array}{c|c|c}
&E_2^{1,2}&E_2^{3,1}\\ \hline
M_1&(\mathbb Z/2)^4&(\mathbb Z/2)^2\\
M_2&(\mathbb Z/2)^2&\mathbb Z/2\\
M_3&(\mathbb Z/2)^2&\mathbb Z/2
\end{array}
\]

## 4. Imagens das contrações

Na base exterior ordenada
\[
(e_1^*\wedge e_2^*,e_1^*\wedge e_3^*,e_1^*\wedge e_4^*,
e_2^*\wedge e_3^*,e_2^*\wedge e_4^*,e_3^*\wedge e_4^*),
\]
bases integrais de \(\ker(I+\Lambda^2H_i^T)\) obtidas por Smith produzem as seguintes contrações:

\[
\begin{array}{c|c|c}
&\text{contrações geradoras}&\text{imagem no alvo}\\ \hline
M_1&(0,0,0,0),(0,0,0,0),(0,-1,0,0),(-1,0,0,0)&(\mathbb Z/2)^2\\
M_2&(3,0,0,0),(0,0,0,1),(-1,0,0,0),(0,0,0,0)&\mathbb Z/2\\
M_3&(0,0,0,0),(0,0,0,1),(0,0,0,0),(1,0,0,0)&\mathbb Z/2
\end{array}
\]
As classes indicadas geram todo o alvo correspondente. A verificação usa as formas normais de Smith das redes de cobordos e conta exatamente a ordem do subgrupo gerado pelas imagens.

Portanto,
\[
\boxed{d_2^{1,2}\text{ é sobrejetivo em }M_1,M_2,M_3.}
\]
Em particular,
\[
E_3^{3,1}=0
\]
nos três casos: todo o termo \(E_2^{3,1}\), não nulo na AH.7.461, é eliminado pela imagem de \(d_2^{1,2}\).

## 5. Consequências e limites

O resultado fecha o diferencial que permanecia em aberto e mostra que a diferença entre os três alvos \(E_2^{3,1}\) é acompanhada por uma sobrejetividade em cada caso. Não determina, por si só, todos os outros diferenciais, extensões aditivas ou produtos cup integrais. A página \(E_3\) não deve ser identificada com a cohomologia final.

**Demonstrado:** fórmula cup-contração; boa definição nos quocientes; sobrejetividade de \(d_2^{1,2}\) nos três casos; \(E_3^{3,1}=0\).

**Em aberto:** demais diferenciais, extensões aditivas e anel integral completo. Não se faz alegação de originalidade ou prioridade.
