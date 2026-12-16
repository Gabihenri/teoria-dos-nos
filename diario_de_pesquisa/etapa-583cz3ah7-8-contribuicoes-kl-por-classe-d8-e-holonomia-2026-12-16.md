# Etapa 583-CZ.3-AH.7.8 — contribuições KL por classe D8 e holonomia

**Data:** 16/12/2026  
**Estado:** protocolo registrado; implementação e CI pendentes.

## Motivação

AH.7.7 mostrou que, no complemento de MI local nula, I(W;C|H={2,3})=0 porque todos os 357.076.620 registros desse estrato estão na classe D8 `00000000`, embora distribuídos por 45 componentes. Já H={1,4} contém duas classes D8 no complemento e sustenta integralmente I(W;C|H)=0,006208019795 bits. A próxima pergunta é identificar quais classes D8 produzem as contribuições positivas e negativas que se somam à MI condicional em cada holonomia.

## Cálculo

Para cada grupo (global, MI local positiva e complemento) e cada holonomia h, construir a matriz de contagens n(w,c|h). Decompor a informação mútua em contribuições por classe D8:

K_w(h) = Σ_c p(w,c|h) log₂[n(w,c,h) N_h / (n(w,h)n(c,h))].

A soma em w deve reproduzir I(W;C|H=h). As contribuições individuais podem ser negativas; não devem ser truncadas nem interpretadas isoladamente como probabilidades. Reportar por classe D8: contagem, massa condicional, número de componentes com presença, K_w(h), participação no total condicional quando o denominador não for zero. Reportar também as classes ordenadas por contribuição positiva, negativa e valor absoluto.

## Controles

- Reutilizar o censo AH.7.1 fixado (run 49803451685, artifact 17008002286).
- Reconciliar as 60 células globais e reproduzir os resultados AH.7.6/AH.7.7 para cada grupo.
- Exigir soma de K_w(h) igual a I(W;C|H=h) com resíduo absoluto inferior a 10^-12 bits.
- Incluir teste sintético com contribuição negativa de uma linha e MI total não negativa.
- Incluir teste para holonomia ausente, sem divisão por zero.
- Preservar classes com contagem zero fora das tabelas de suporte; não atribuir contribuição artificial.

## Questão descritiva específica

No complemento AH.7.5, verificar numericamente se a classe `00101101` produz a contribuição dominante em H={1,4}, enquanto `00000000` compensa parcialmente essa contribuição; confirmar que H={2,3}, com apenas `00000000`, tem K_w=0. A hipótese é baseada nas assinaturas de suporte já homologadas, mas os valores KL devem ser calculados e auditados nesta etapa.

## Limites

Contribuições KL são uma decomposição algébrica da MI condicional na distribuição empírica finita ponderada pelas decomposições brutas. Valores negativos são admissíveis. Não inferir causalidade, mecanismo topológico, independência IID ou invariância do enlace.


## Correção conceitual incorporada durante a auditoria

A especificação inicial dizia que as contribuições agregadas por classe D8 poderiam ser negativas. Isso é matematicamente incorreto para a agregação por W: para cada classe w,

K_w(h) = p(w|h) D_KL(P(C|W=w,H=h) || P(C|H=h)) ≥ 0.

Logo, cada contribuição agregada por D8 é não negativa. Os termos assinados são as contribuições célula a célula (w,c), e podem ser negativos; sua soma sobre c para uma classe w é a KL não negativa acima. A implementação foi corrigida para reportar, para cada D8, a contribuição agregada não negativa e também os totais de células positivas/negativas e suas somas assinadas. O teste sintético agora verifica explicitamente uma célula negativa compensada por outra positiva, sem exigir uma contribuição D8 negativa. Essa correção substitui a exigência inicial impossível.
