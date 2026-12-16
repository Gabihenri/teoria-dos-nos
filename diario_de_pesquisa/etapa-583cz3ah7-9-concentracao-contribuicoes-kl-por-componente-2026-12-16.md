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


## Implementação, validação e resultados

**Estado:** homologada.  
**CI final:** [49906062863 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49906062863).  
**Artefato:** `17049937399`, `borromean-stage583cz3ah7-9-kl-component-concentration`.  
**SHA-256 ZIP:** `4a721ab5699b7aaaf197f8a83ad823f9139fe6519f9e6c32eabfd25d61328700`.  
**SHA-256 JSON:** `e9eccf7a225da0d7782239b5d25c9e0d68182b874ed32dbaa38e1c60fd028b10`; o manifesto interno contém `ce4e040bf9fac3378512a1a17a89449b78e35d5d1ab1a0726dfb4423ced8246a` como SHA-256 do próprio JSON.

A CI executou os testes sintéticos, baixou o censo AH.7.1 e o artefato homologado AH.7.8, calculou a concentração e comparou, classe D8 por classe D8, todos os valores K_w(h) da AH.7.9 com a referência AH.7.8. A maior diferença observada na comparação independente local foi 2,83×10^-15 bits; o controle da CI exige diferença inferior a 10^-12 bits. As reconciliações de I(W;C|H=h) também ficaram abaixo de 10^-12 bits.

### Resultados — complemento de MI local nula

Em H={1,4}, a classe `00101101` concentra contribuição líquida de 0,009589733059 bits, mas sua massa positiva é distribuída por **20.580 componentes**:
- contribuição positiva acumulada: 0,009589733059 bits; contribuição negativa: zero;
- número efetivo de componentes, 2^H: **17.013,94**;
- maior componente: raiz 82.740, com 1,0339×10^-6 bits;
- os 100 maiores componentes somam apenas **1,0782%** da massa positiva; o maior isolado, 0,01078%.

Portanto, a contribuição desta classe não está concentrada em poucos componentes: está amplamente distribuída pelo estrato de 20.580 componentes.

Ainda em H={1,4}, a classe `00000000` contribui 0,001378621124 bits, distribuídos igualmente entre 45 componentes: número efetivo 45, e cada componente representa 2,2222% da massa positiva.

Em H={2,3}, no complemento, a única classe ocupada é `00000000`, mas sua contribuição KL é zero. A MI condicional inteira desse estrato é zero.

### Resultados — distribuição global

Em H={1,4}:
- `00000000`: K=0,185408978295 bits; 186 componentes com termos positivos; número efetivo ≈32,97; o maior componente carrega 38,18% da massa positiva e os 100 maiores, 93,02%.
- `11111111`: K=0,053924980962 bits; 143 componentes positivos; número efetivo ≈82,46; maior componente com 10,79% da massa positiva e top 100 com 90,32%.

Em H={2,3}:
- `00000000`: K=0,187487208913 bits; 186 componentes positivos; número efetivo ≈38,55; maior componente com 36,20% e top 100 com 91,42%.
- `11111111`: K=0,056459913184 bits; 143 componentes positivos; número efetivo ≈86,82; maior componente com 10,39% e top 100 com 90,06%.

Essas duas classes dominantes apresentam concentração positiva acentuada em poucos componentes, em contraste com a contribuição da classe `00101101` no complemento para H={1,4}, cuja massa positiva se distribui por dezenas de milhares de componentes.

### Resultados — grupo de MI local positiva

Nos 284 componentes deste grupo, `00000000` e `11111111` continuam dominantes. Para `00000000`, o número efetivo de componentes é ≈29,13 em H={1,4} e ≈33,44 em H={2,3}; para `11111111`, ≈82,99 e ≈87,59, respectivamente. A classe `00101101` tem contribuições líquidas muito pequenas: 6,1606×10^-6 bits em H={1,4} e 1,4134×10^-6 bits em H={2,3}. Em H={2,3}, sua massa positiva é bastante concentrada: os cinco maiores componentes reúnem 97,02% da massa positiva e o número efetivo é ≈3,62.

### Interpretação e limites

A análise responde à pergunta protocolada: a contribuição de `00101101` no complemento de MI local nula não é carregada por poucos componentes; é disseminada em 20.580 componentes, com concentração positiva muito baixa. Já as duas classes globalmente dominantes apresentam massa positiva muito mais concentrada.

As estatísticas de concentração foram aplicadas somente aos termos positivos; os termos negativos são reportados separadamente e não foram submetidos a Gini/Lorenz nem misturados com a massa positiva. Os números efetivos são medidas de entropia das contribuições positivas normalizadas, não contagens de componentes causalmente relevantes.

Tudo permanece uma descrição exata do censo empírico finito, ponderado pelas decomposições brutas. Não implica causalidade, amostragem IID, invariância topológica ou universalidade.
