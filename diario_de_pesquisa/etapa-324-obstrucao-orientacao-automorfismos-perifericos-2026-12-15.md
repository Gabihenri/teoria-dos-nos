# Etapa 324 — Obstrução de orientação pelos automorfismos periféricos — 15/12/2026

## Objetivo

Combinar a inversão das longitudes da Etapa 323 com a ação em homologia do grupo de automorfismos combinatórios da triangulação semissimplicial, classificado na Etapa 298. A pergunta é restrita: alguma dessas simetrias pode preservar a classe do meridiano positivo e inverter apenas a classe longitudinal?

## Dados utilizados

A Etapa 298 classifica o grupo de automorfismos combinatórios do complexo de colagem de oito tetraedros como o grupo diedral \(D_8\), de ordem 8. Na base ordenada do toro da cúspide *knot-strand*,

[
(\mu_s,\lambda_s),
]

a imagem da ação em \(H_1(T^2;\mathbb Z)\) é exatamente

[
\{I,-I\},\qquad
I=\begin{pmatrix}1&0\\0&1\end{pmatrix},
\quad
-I=\begin{pmatrix}-1&0\\0&-1\end{pmatrix}.
]

O certificado de entrada é `certificados/borromean_semisimplicial_automorphism_group_stage298.json`.

## Teste de orientação

A Etapa 323 verificou que a longitude periférica atual é a inversa da longitude preferida de Meilhan, para cada uma das três etiquetas possíveis. Para corrigir somente essa inversão mantendo a classe do meridiano positivo, seria necessária uma ação em homologia dada por

[
\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
]

Essa matriz não pertence à imagem \(\{I,-I\}\). A identidade é a única ação que fixa \((1,0)\), a classe do meridiano positivo, e também fixa \((0,1)\), a classe longitudinal. A ação \(-I\) inverte simultaneamente as duas classes.

O verificador `scripts/borromean_stage324_peripheral_automorphism_orientation_obstruction.py` confirmou os cinco testes. A CI [49482488746](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49482488746) concluiu com sucesso.

Certificado: `certificados/borromean_stage324_peripheral_automorphism_orientation.json`.

## Conclusão

**Dentro do grupo de oito automorfismos combinatórios da triangulação especificada, não há automorfismo que preserve o meridiano positivo e inverta apenas a longitude.** A discrepância de orientação da Etapa 323 não pode ser removida por uma dessas simetrias mantendo fixa a classe meridiana.

Isso é uma obstrução homológica relativa a esse grupo de automorfismos. Não é uma obstrução a todo homeomorfismo do complemento, nem prova que não exista um mapa marcado entre a triangulação e o diagrama de Meilhan.

## Limites

1. A ação calculada é em \(H_1\) do toro da cúspide; não é uma ação calculada em palavras baseadas de \(\pi_1\).
2. O resultado cobre apenas os oito automorfismos combinatórios do complexo de colagem especificado.
3. A cúspide *knot-strand* continua sem identificação com \(m_1,m_2\) ou \(m_3\).
4. Não foi construído um caminho de basamento ambiente nem um mapa marcado das periferias.
5. A conclusão não exclui mapas que não sejam induzidos por automorfismos combinatórios desse complexo.

## Próxima etapa

Etapa 325: procurar uma marcação externa que determine simultaneamente a componente, o sentido do meridiano positivo e a orientação longitudinal. Priorizar dados geométricos verificáveis do modelo de triangulação e do diagrama publicado; se não houver dados suficientes, registrar formalmente a subdeterminação, sem inferir uma identificação a partir da compatibilidade em \(S_3\).

## Esclarecimento posterior — Etapa 327

A obstrução acima refere-se apenas a automorfismos internos da triangulação, expressos na mesma base ordenada da cúspide. Ela não deve ser interpretada como obstrução a um mapa periférico entre a cúspide e o diagrama de Meilhan.

A Etapa 327 mostrou que a base-alvo (meridiano positivo, longitude preferida orientada ao longo da componente) tem orientação oposta à base de fronteira positiva do exterior. Por isso, a matriz \(\operatorname{diag}(1,-1)\), embora não seja induzida por um automorfismo da triangulação, tem grau orientado +1 quando considerada como mapa para essa base-alvo. A inversão longitudinal da Etapa 323 é, portanto, compatível com um mapa periférico orientado.

