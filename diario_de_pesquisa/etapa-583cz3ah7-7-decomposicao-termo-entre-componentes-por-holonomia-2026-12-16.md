# Etapa 583-CZ.3-AH.7.7 — decomposição do termo entre componentes por classe de holonomia

**Data:** 16/12/2026  
**Estado:** pergunta e protocolo registrados; implementação e CI pendentes.

## Motivação

AH.7.6 mostrou que o termo de correção entre componentes I(W;C)−I(W;C|H) é negativo na matriz global e no estrato de MI local positiva, mas positivo no complemento de MI local nula. O termo I(W;C|H) é uma média ponderada das associações entre classe D8 e identidade do componente dentro de cada classe de holonomia. A próxima etapa deve identificar quanto cada holonomia contribui para essa média e se o sinal da correção é sustentado pelas duas classes ou dominado por uma delas.

## Variáveis e cálculos

Para cada distribuição (global, 284 componentes com MI local positiva e 20.625 componentes do complemento), calcular:

1. P(H={1,4}) e P(H={2,3}) pelas contagens brutas;
2. I(W;C | H={1,4}) e I(W;C | H={2,3});
3. contribuições ponderadas P(H=h) I(W;C | H=h), cuja soma deve reproduzir I(W;C|H) da AH.7.6;
4. entropia H(C|H=h) e número de componentes efetivamente presentes em cada estrato;
5. distribuições marginais P(W|H=h) e top classes D8 por massa;
6. termo de correção I(W;C)−Σ_h P(h)I(W;C|H=h), reconciliado com AH.7.6.

## Verificações

- Reutilizar o mesmo censo AH.7.1 (run 49803451685, artifact 17008002286).
- Reconciliar as 60 células globais e os estratos de componentes com AH.7.6.
- Exigir soma das contribuições ponderadas igual a I(W;C|H), tolerância 10^-12 bits.
- Exigir reprodução do termo entre componentes AH.7.6, tolerância 10^-12 bits.
- Executar controles sintéticos com H ausente em um dos estratos e com associação W-C assimétrica entre holonomias.

## Hipótese descritiva a testar

No complemento AH.7.5, os 20.580 componentes da classe D8 `00101101` suportam apenas H={1,4}, enquanto os 45 componentes `00000000` suportam ambas as holonomias. A decomposição por H deve quantificar como essa assimetria se manifesta em I(W;C|H), sem pressupor que a contribuição de cada holonomia seja causal ou topologicamente fundamental.

## Limites

É uma decomposição exata da distribuição empírica finita ponderada por decomposições brutas. Não implica causalidade, independência IID, invariância topológica ou universalidade.
