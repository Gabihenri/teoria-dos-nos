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


## Implementação e homologação

**CI final:** [49907830471 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49907830471).  
**Artefato:** `17050577051`, `borromean-stage583cz3ah7-12-common-support-concentration`.  
**SHA-256 ZIP:** `24d44907706a8ab6b4ebcaf62f2d54409c1177e8951f6326d723717133af3d81`.  
**SHA-256 JSON:** `f4552b80adc613089b15331ab1e310050ad9be9698fd17dfbd8464f651f5a8b8`, conferido com o manifesto interno.

Seis testes sintéticos passaram. A CI recalculou o censo fixo AH.7.1 e reconciliou todas as TVs condicionais com AH.7.11, além das massas direcionais positivas e negativas, dentro de 10^-12.

## Resultados

### D8 `00101101`, grupo global — contribuições positivas

O suporte comum tem 38 componentes. A discrepância condicional total é TV=0,26304135.

- Em 36 componentes, o peso condicional é maior em H={1,4}; em apenas 2, é maior em H={2,3}. As massas direcionais totais são iguais à TV, como exige a identidade de duas distribuições normalizadas.
- Direção H={1,4}: a discrepância está distribuída por 36 componentes, mas os cinco maiores concentram 48,83%; o maior componente é a raiz 175358, com 42,23% da massa direcional; número efetivo de componentes (2^H=15,41).
- Direção H={2,3}: a discrepância ocorre em somente 2 componentes; o maior concentra 60,11%; número efetivo (2^H=1,96).
- Quantis ponderados da log-razão (r_c=log_2(p'_c/q'_c)), ponderados por (|p'_c-q'_c|/2): q10=-2,02635; mediana=-0,37272; q90=2,40927.

A discrepância condicional é, portanto, direcionalmente assimétrica em número de componentes e concentração, embora as massas agregadas dos dois sentidos coincidam necessariamente.

### D8 `00101101`, grupo de MI local positiva

TV condicional=0,27024271, nos mesmos 38 componentes comuns.
- H={1,4} excede H={2,3} em 36 componentes; os cinco maiores concentram 52,29%, e o maior (raiz 175358) responde por 46,14%.
- H={2,3} excede H={1,4} em 2 componentes; o maior concentra 71,65%.
- Números efetivos de componentes: 13,53 e 1,82, respectivamente.

O padrão direcional do grupo global persiste no estrato de MI local positiva.

### Contribuições negativas em módulo — D8 `00101101`

- Grupo global: 105 componentes comuns, TV condicional=0,01943486. A discrepância distribui-se em 70 componentes na direção H={1,4} e 35 na direção H={2,3}; top-5 shares de 10,16% e 14,29%; números efetivos 63,85 e 35,00.
- Grupo de MI local positiva: TV condicional=0,03315690, com a mesma contagem direcional (70 e 35); top-5 shares de 7,68% e 14,29%; números efetivos 69,80 e 35,00.

Ao contrário do perfil positivo, a redistribuição negativa é muito mais espalhada.

### Classes de controle

- `00000000`, global: TV condicional positiva=0,04353699. A direção H={1,4} excede em 36 componentes (top-1=45,62%); H={2,3} excede em 150 componentes (top-1=1,11%).
- `11111111`, global: TV condicional positiva=0,02039127. A direção H={1,4} excede em 3 componentes (top-1=46,89%); H={2,3} excede em 140 componentes (top-1=0,99%).
- Complemento de MI local nula: para as classes prioritárias, não há suporte comum positivo entre holonomias, porque H={2,3} tem vetor nulo. As métricas condicionais permanecem null.

## Síntese

A AH.7.12 localiza a redistribuição que AH.7.11 havia isolado:
1. Para `00101101` positiva, a diferença de pesos dentro dos 38 componentes compartilhados é assimétrica: H={1,4} tem excesso em 36 componentes, enquanto H={2,3} tem excesso em apenas 2. O lado H={2,3} é muito mais concentrado.
2. Para os termos negativos em módulo, a discrepância é menor e distribuída por dezenas de componentes em ambas as direções.
3. A raiz 175358 aparece como maior discrepância positiva de H={1,4} em mais de uma classe prioritária. Isso motiva verificar, em uma etapa posterior, a recorrência de componentes entre classes, sem presumir que exista um mecanismo comum.

As contagens e concentrações descrevem somente o censo empírico finito. Não são probabilidades de ocorrência, inferência IID, testes de significância, efeitos causais ou invariantes topológicos.
