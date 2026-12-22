# AH.7.711 — o arco do fator intervalo é um arco padrão na 3-bola PL

**Data:** 22/12/2026  
**Branch:** main

## Teorema

Se (P) é um intervalo PL e (Ccong_{mathrm{PL}}S^1), então o par
[
(|P*C|,|P|)
]
é PL-homeomorfo ao par ((B^3,Delta)), onde (Delta) é um diâmetro de (B^3). Em particular, o caminho (P) é um arco próprio não-entalhado na 3-bola abstrata (P*C).

## Prova

Identifique (P) PL com o cone (cS^0), mantendo os dois vértices de (S^0) como extremos de (P), e identifique (C) PL com (S^1). Pela associatividade do join,
[
P*Ccong_{mathrm{PL}}(cS^0)*S^1
cong_{mathrm{PL}}c(S^0*S^1).
]
O join (S^0*S^1) é a suspensão de (S^1), portanto uma 2-esfera PL. Sob a identificação padrão da suspensão com (S^2), os dois pontos de (S^0) são os polos norte e sul.

A cópia de (P=cS^0) dentro de (c(S^0*S^1)) é o cone sobre esses dois polos: a união dos dois segmentos que ligam o vértice do cone aos polos. Na bola (cS^2), essa união é um diâmetro PL. Logo o par é PL-homeomorfo a ((B^3,Delta)). (square)

## Consequências

1. O arco marcado do modelo combinatório AH.7.685 é abstratamente não-entalhado.
2. Existe uma realização PL do par como uma 3-bola contendo um arco padrão.
3. Qualquer obstrução observada nas coordenadas da fixture AH.7.707 pertence à realização geométrica escolhida, não ao tipo PL abstrato do par.
4. O resultado fornece uma rota matemática para construir uma realização espacial válida: transportar uma triangulação PL de ((B^3,Delta)) para o complexo join, com subdivisões compatíveis se necessário.

## Limite essencial

Este teorema não fornece as coordenadas racionais de uma realização linear dos 15 tetraedros originais, nem identifica a bola padrão com a região espacial concreta da AH.684. Não certifica que a fixture anterior seja um embedding — ela foi rejeitada. A construção de um mapa PL explícito, com triangulações geométricas e transporte do arco marcado, continua pendente. Portanto, não conclui por si só a isotopia ambiente da configuração R1 concreta e não homologa G2.

## Natureza do resultado

Prova matemática abstrata, independente de CI. A validade da prova depende apenas das propriedades padrão do join PL, da associatividade do join e da identificação (S^0*S^1cong_{mathrm{PL}}S^2).
