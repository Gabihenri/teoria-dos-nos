# Etapa 583-CZ.3-AH.7.12 — concentração da redistribuição no suporte comum

**Data:** 16/12/2026  
**Estado:** protocolo registrado; implementação e CI pendentes.

## Motivação

AH.7.11 mostrou que, para D8 `00101101`, a divergência positiva global é composta por suporte exclusivo (TV 0,45802) e redistribuição no suporte comum (TV 0,33880). Ao condicionar aos 38 componentes compartilhados, a correlação ordinal de Spearman é 0,999, mas a TV condicional permanece 0,26304. O próximo passo é localizar onde, dentro do suporte comum, essa redistribuição se concentra e em qual direção os pesos relativos se deslocam.

## Definição

Para cada grupo, classe D8 e sinal, tomar os vetores positivos (ou negativos em módulo) das duas holonomias, normalizá-los globalmente e restringir ao suporte comum não nulo. Renormalizar cada vetor pela sua própria massa no suporte comum, obtendo distribuições condicionais p' e q'.

Definir:
- discrepância direcional `delta_c = p'_c - q'_c`;
- atribuição simétrica de TV por componente `d_c = |delta_c|/2`, cuja soma é `TV_I`;
- excesso direcional de H={1,4}: `max(delta_c,0)`; excesso direcional de H={2,3}: `max(-delta_c,0)`; cada soma direcional, separadamente, é igual a `TV_I`;
- log-razão `r_c = log2(p'_c/q'_c)`.

Separar componentes com delta positivo (maior peso relativo em H={1,4}) e negativo (maior peso relativo em H={2,3}). A concentração de cada direção usa o excesso não dividido por dois; a atribuição simétrica por componente usa `d_c`.

## Métricas

- Suporte comum e massa condicional de cada holonomia antes da renormalização.
- TV condicional, sobreposição condicional, Bhattacharyya e cosseno.
- Número de componentes com delta positivo, negativo e exatamente nulo.
- Massa de discrepância direcional, participação top-1, top-5, top-10 e entropia da distribuição de discrepância; número efetivo de componentes `2^H`.
- Extremos e quantis ponderados da log-razão `r_c`, usando `d_c` como peso.
- Componentes de maior discrepância absoluta, identificados por `component_root`, sem expor interpretação individual além do caráter descritivo.

Aplicar as métricas de concentração somente às massas não negativas `d_c`; não usar Gini/Lorenz em valores assinados.

## Casos prioritários

1. D8 `00101101`, grupo global e MI local positiva, separando contribuições positivas e negativas em módulo.
2. D8 `00000000` e `11111111` como controles de suportes coincidentes e TV condicional baixa.
3. Complemento de MI local nula: se uma holonomia não tem massa positiva, registrar ausência de suporte comum e devolver null para métricas condicionais.

## Controles

- Censo AH.7.1 fixo (run 49803451685, artifact 17008002286).
- Reconciliar TV condicional com AH.7.11 dentro de 10^-12.
- Reconciliar contribuições KL por classe/holonomia com AH.7.8 dentro de 10^-12.
- Testes sintéticos: discrepância nula, discrepância concentrada em um componente, discrepância uniforme, sinais opostos, suporte comum vazio, vetor nulo e simetria ao trocar holonomias (as direções positivas/negativas devem trocar).
- Recalcular métricas de AH.7.10 e AH.7.11 a partir dos mesmos vetores, sem modificar definições.

## Limites

Análise determinística de redistribuição em uma população empírica finita ponderada por decomposições brutas. Não é inferência IID, teste de significância, causalidade ou invariância topológica.
