# Etapa 187 — Comutação entre meridianos e longitudes dos borromeanos — 14/12/2026

## 1. Objetivo

Verificar, no grupo do complemento dos borromeanos, que cada meridiano comuta com a longitude da mesma componente:
\[
[m_i,\lambda_i]=1,\qquad i=1,2,3,
\]
adotando a convenção \([x,y]=xyx^{-1}y^{-1}\) e as palavras periféricas fixadas nas Etapas 185–186.

## 2. Palavras periféricas e relatores

As palavras de longitude são:
\[
\begin{aligned}
\lambda_1&=m_3^{-1}m_2m_3m_2^{-1},\\
\lambda_2&=m_1^{-1}m_3m_1m_3^{-1},\\
\lambda_3&=m_2^{-1}m_1m_2m_1^{-1}.
\end{aligned}
\]
Defina \(g_i=\lambda_i^{-1}\). Explicitamente:
\[
\begin{aligned}
g_1&=m_2m_3^{-1}m_2^{-1}m_3,\\
g_2&=m_3m_1^{-1}m_3^{-1}m_1,\\
g_3&=m_1m_2^{-1}m_1^{-1}m_2.
\end{aligned}
\]
Os relatores da apresentação reduzida da Etapa 186 são exatamente:
\[
R_i=g_i m_i g_i^{-1}m_i^{-1},\qquad i=1,2,3.
\]
Em particular:
\[
\begin{aligned}
R_1&=(m_2m_3^{-1}m_2^{-1}m_3)m_1
(m_3^{-1}m_2m_3m_2^{-1})m_1^{-1},\\
R_2&=(m_3m_1^{-1}m_3^{-1}m_1)m_2
(m_1^{-1}m_3m_1m_3^{-1})m_2^{-1},\\
R_3&=(m_1m_2^{-1}m_1^{-1}m_2)m_3
(m_2^{-1}m_1m_2m_1^{-1})m_3^{-1}.
\end{aligned}
\]

## 3. Demonstração da comutação

Como \(g_i=\lambda_i^{-1}\), temos:
\[
\begin{aligned}
[m_i,\lambda_i]
&=m_i g_i^{-1}m_i^{-1}g_i\\
&=g_i^{-1}(g_i m_i g_i^{-1}m_i^{-1})g_i\\
&=g_i^{-1}R_i g_i.
\end{aligned}
\]
No grupo apresentado, cada \(R_i=1\). Logo:
\[
\boxed{[m_i,\lambda_i]=1\quad (i=1,2,3).}
\]
A demonstração não afirma que o comutador seja a palavra vazia no grupo livre. Ele é um conjugado do relator correspondente e, portanto, representa a identidade no quociente definido pelas relações de Wirtinger.

## 4. Verificação computacional exata

O script scripts/borromean_peripheral_commutation.py codifica palavras como listas de geradores com expoentes \(+1\) ou \(-1\), reduz apenas cancelamentos adjacentes e verifica, para os três índices:
\[
[m_i,\lambda_i]=g_i^{-1}R_i g_i
\]
como identidade literal de palavras livres após a substituição das expressões definidoras. Também verifica \(g_i=\lambda_i^{-1}\) e a correspondência dos relatores com a Etapa 186.

Essa checagem é algébrica e exata; não usa aproximações numéricas. A interpretação dos relatores como relações do grupo vem da apresentação de Wirtinger derivada do diagrama.

## 5. Interpretação topológica

Cada componente do enlace possui um toro de fronteira. O meridiano e a longitude preferida são curvas nesse toro; suas classes fundamentais comutam porque o grupo fundamental do toro é
\[
\pi_1(T^2)\cong\mathbb Z^2.
\]
A demonstração acima mostra como essa comutação aparece concretamente na apresentação do grupo escolhida, com as palavras periféricas fixadas.

A longitude preferida é escolhida com número de enlace próprio zero. A palavra usada depende do diagrama, dos caminhos de base e das convenções de orientação. Não se deve transferir uma palavra literal entre apresentações sem transportar essas escolhas.

## 6. O que foi demonstrado e o que não foi

- **Demonstrado algebricamente:** os três comutadores são conjugados dos relatores \(R_i\), portanto são triviais no grupo apresentado.
- **Verificado computacionalmente:** as três identidades de palavras e as inversões \(g_i=\lambda_i^{-1}\).
- **Interpretação topológica:** meridiano e longitude pertencem ao grupo periférico abeliano \(\pi_1(T^2)\).
- **Não demonstrado nesta etapa:** que o par periférico completo classifique o enlace ou que as palavras escolhidas sejam invariantes sem as escolhas de basamento. Isso exigiria uma discussão própria de sistemas periféricos e equivalências de grupos de enlaces.

## 7. Referências

- J.-B. Meilhan, “Linking number and Milnor invariants”, arXiv:1812.03319, Exemplo 3.6, apresentação e longitudes dos borromeanos: https://arxiv.org/abs/1812.03319.
- D. Rolfsen, *Knots and Links*, capítulo sobre grupos de enlaces e periferia.
- C. Livingston, *Knot Theory*, capítulos sobre grupos e meridianos/longitudes.

Bibliografia preliminar e não exaustiva.

## 8. Próxima etapa

Etapa 188 — estudar o subgrupo periférico de cada componente, sua imagem no abelianizado e a distinção entre longitude preferida, longitude não enquadrada e meridiano; estabelecer precisamente quais dados sobrevivem ao passar a \(G/G_q\).
