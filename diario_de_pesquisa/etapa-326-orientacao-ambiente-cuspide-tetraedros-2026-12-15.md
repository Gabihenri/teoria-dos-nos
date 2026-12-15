# Etapa 326 — Orientação ambiente e orientação da cúspide — 15/12/2026

## Objetivo

Verificar se a orientação coerente dos 24 triângulos do toro *knot-strand* é a orientação de fronteira induzida por uma orientação tridimensional dos oito tetraedros da triangulação ideal.

## Orientação dos tetraedros

A orientação de cada tetraedro foi determinada a partir das 32 identificações de faces. Em cada colagem, a orientação induzida na face de origem deve ser oposta à orientação induzida na face de destino. Fixando a orientação do tetraedro 0 como (+1), o transporte fornece:

[
(o_0,o_1,o_2,o_3,o_4,o_5,o_6,o_7)
=(+1,+1,+1,+1,+1,+1,+1,+1).
]

Todas as 32 condições são consistentes. Portanto, a triangulação admite a orientação ambiente coerente em que todos os tetraedros usam a ordem canônica positiva dos vértices.

## Orientação induzida na truncação

Na truncação do vértice ideal (v), a normal exterior do núcleo compacto aponta para o vértice removido. Ela é oposta à normal exterior da face original oposta a (v). Assim, para a orientação canônica do tetraedro, a orientação induzida no triângulo de truncação tem sinal

[
-,o_t(-1)^v
]

relativamente à ordem crescente dos outros três vértices.

O script `scripts/borromean_stage326_ambient_to_cusp_orientation.py` comparou esse sinal com a orientação coerente `face_sign` da Etapa 299, em todos os 24 triângulos. O fator de alinhamento foi constante e igual a (+1).

## Resultado

A orientação combinatória da cúspide usada na Etapa 325 coincide exatamente com a orientação de fronteira induzida pela orientação dos oito tetraedros, quando (o_0=+1).

A CI [49483409687](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49483409687) concluiu com sucesso.

Certificado: `certificados/borromean_stage326_ambient_to_cusp_orientation.json`.

## Interpretação e limite global

Combinando as Etapas 325 e 326, o emparelhamento cup

[
\langle u_\mu\smile u_\lambda,[T]\rangle=+1
]

está agora referido à orientação de fronteira do toro da cúspide induzida pela orientação tridimensional escolhida para a triangulação, e não apenas a uma orientação superficial escolhida isoladamente.

O sinal global da orientação tridimensional ainda é convencional: inverter simultaneamente os oito tetraedros inverte a orientação ambiente e a orientação da cúspide. Além disso, não há um mapa marcado que identifique essa orientação com a orientação ambiente usada no diagrama de Meilhan, nem que identifique a cúspide com uma das componentes (m_1,m_2,m_3).

## Próxima etapa

Etapa 327: comparar a orientação de fronteira do toro da cúspide com a convenção de meridiano positivo e longitude orientada ao longo da componente no complemento de enlace. Determinar se a inversão longitudinal da Etapa 323 é precisamente a correção exigida para um mapa periférico que preserve a orientação ambiente.
