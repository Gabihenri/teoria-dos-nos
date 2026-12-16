# Etapa 583-CZ.3-AH.7.9 — concentração das contribuições KL por componente

**Data:** 16/12/2026  
**Estado:** protocolo registrado; implementação e CI pendentes.

## Motivação

AH.7.8 identificou as classes D8 que mais contribuem para I(W;C|H=h), mas a contribuição agregada por classe pode esconder a distribuição espacial dessas contribuições entre os componentes. A próxima etapa deve verificar se a informação associada às classes dominantes é distribuída por muitos componentes ou concentrada em um conjunto pequeno.

## Unidade e decomposição

Para cada grupo (global, 284 componentes com MI local positiva e complemento de MI local nula), holonomia h e classe D8 w, calcular a contribuição célula a célula:

k(w,c,h) = p(w,c|h) log₂[n(w,c,h) N_h / (n(w,h)n(c,h))].

A soma sobre c reproduz K_w(h), contribuição KL não negativa da classe w. Os termos k(w,c,h) individuais podem ser positivos, negativos ou zero.

## Estatísticas por classe D8

Reportar:
- K_w(h), soma líquida de todas as células;
- soma das contribuições positivas e soma das negativas, separadamente;
- número de componentes com contribuição positiva, negativa e não nula;
- participação dos 1, 5, 10, 25 e 100 maiores componentes na soma positiva, quando existirem;
- entropia e número efetivo de componentes da distribuição normalizada das contribuições positivas, N_eff=2^{H};
- maior contribuição positiva individual, menor contribuição negativa e suas frações da soma positiva/negativa.

Não calcular Gini, Lorenz ou concentração convencional sobre a soma líquida assinada, pois os termos têm sinais diferentes. A concentração será calculada apenas sobre a massa positiva, explicitando que a massa negativa é uma compensação separada. Se não houver massa positiva, reportar N_eff como nulo.

## Controles

- Reutilizar o censo AH.7.1 fixado (run 49803451685, artifact 17008002286).
- Reproduzir as somas K_w(h) da AH.7.8 com resíduo absoluto inferior a 10^-12 bits.
- Reproduzir I(W;C|H=h) e a soma ponderada de AH.7.7 em cada grupo.
- Testar casos com contribuições positivas e negativas entre componentes, componentes de contribuição zero e holonomia ausente.
- Reconciliar a soma das contribuições por classe e holonomia com a MI condicional total.

## Pergunta científica descritiva

Verificar se as classes `00000000`, `11111111` (dominantes globalmente) e `00101101` (dominante no complemento para H={1,4}) têm perfis distintos de concentração entre componentes. Em particular, testar se a contribuição de `00101101` se distribui por milhares de componentes ou se alguns poucos componentes carregam parcela desproporcional da informação positiva.

## Limites

Trata-se de decomposição exata da distribuição empírica finita ponderada pelas contagens brutas. A concentração das contribuições não representa causalidade nem relevância topológica individual dos componentes. Não implica IID, invariância ou universalidade.
