# Etapa 323 — Orientação das longitudes preferidas de Meilhan — 15/12/2026

## Objetivo

Comparar, no grupo livre em três meridianos, as palavras periféricas da cúspide computacional (Etapa 322) com as longitudes preferidas explicitamente transcritas do Exemplo 3.6 de Meilhan (Etapa 185). A comparação deve preservar a orientação das palavras, não apenas sua classe de conjugação ou abelianização.

## Convenções

A base livre é \(m_1,m_2,m_3\). As palavras preferidas de Meilhan são:

[
\begin{aligned}
\lambda_1&=m_3^{-1}m_2m_3m_2^{-1},\\
\lambda_2&=m_1^{-1}m_3m_1m_3^{-1},\\
\lambda_3&=m_2^{-1}m_1m_2m_1^{-1}.
\end{aligned}
]

As palavras da Etapa 322, extraídas com a orientação atual dos ciclos periféricos semissimpliciais, são:

[
\begin{aligned}
\lambda_1^{\rm cusp}&=m_2m_3^{-1}m_2^{-1}m_3,\\
\lambda_2^{\rm cusp}&=m_3m_1^{-1}m_3^{-1}m_1,\\
\lambda_3^{\rm cusp}&=m_1m_2^{-1}m_1^{-1}m_2.
\end{aligned}
]

## Resultado exato

O script `scripts/borromean_stage323_preferred_longitude_orientation.py` verifica por redução livre, sem usar relações de Wirtinger, que:

[
\boxed{\lambda_i^{\rm cusp}=\lambda_i^{-1}\quad(i=1,2,3).}
]

As três igualdades são literais no grupo livre, após escrever as palavras com expoentes \(\pm1\). Nenhuma das palavras da cúspide coincide com a longitude preferida na orientação publicada; cada uma é exatamente sua inversa. As seis palavras têm soma de expoentes zero.

A CI [49482111264](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49482111264) concluiu com sucesso.

Certificado: `certificados/borromean_stage323_preferred_longitude_orientation.json`.
Verificador: `scripts/borromean_stage323_preferred_longitude_orientation.py`.

## Interpretação

A discrepância é uma inversão de orientação, não uma correção por potência meridiana: as palavras são inversas exatas. Isso é compatível com a possibilidade de que o ciclo longitudinal da cúspide esteja orientado no sentido oposto ao da componente orientada no diagrama de Meilhan.

Ainda não podemos afirmar que essa seja a explicação geométrica efetiva, pois não construímos o mapa marcado que transporta a orientação de uma componente de Meilhan para o ciclo da cúspide. Também não sabemos qual das três componentes corresponde à cúspide *knot-strand*.

## O que está e não está certificado

- **Certificado:** as três relações de inversão exata no grupo livre.
- **Certificado:** as palavras candidatas têm abelianização zero.
- **Compatível:** as palavras candidatas centralizam os meridianos correspondentes no grupo de Wirtinger (Etapa 322).
- **Não certificado:** a identificação de componente \(m_i\).
- **Não certificado:** o transporte geométrico da orientação do ciclo longitudinal.
- **Não certificado:** um isomorfismo marcado das apresentações completas.

A Etapa 295 já demonstrou que a simetria cíclica dos dados diagramáticos deixa \(m_1,m_2,m_3\) em uma única órbita. A comparação atual não quebra essa simetria.

## Próxima etapa

Etapa 324: combinar a inversão periférica da Etapa 323 com a ação do grupo de automorfismos semissimpliciais sobre \(H_1\) do toro da cúspide. O objetivo é determinar exatamente o que pode ser corrigido por uma simetria geométrica no nível homológico, sem inferir uma igualdade de palavras baseadas a partir de uma ação apenas em homologia.

## Esclarecimento posterior — Etapa 327

A inversão exata não representa uma incompatibilidade de orientação. Com a convenção de meridiano positivo da Etapa 294 e a longitude orientada ao longo da componente, a base (meridiano positivo, longitude preferida) é negativa relativamente à orientação de fronteira do exterior. A base da cúspide tem sinal positivo. Assim, manter o meridiano e inverter a longitude produz uma aplicação periférica de grau +1. Ver Etapa 327 e seu certificado.

