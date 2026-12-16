# Etapa 583-CZ.3-AH.7.13 — recorrência interclasses de componentes dominantes

**Data:** 16/12/2026  
**Estado:** protocolo registrado; implementação e CI pendentes.

## Motivação

AH.7.12 identificou recorrências aparentes de algumas raízes entre os dez maiores componentes de discrepância direcional em diferentes classes D8, incluindo 82674, 175358, 332438 e 545423. A AH.7.13 verifica a frequência dessa recorrência em todo o conjunto de classes disponíveis e se ela persiste entre grupos e sinais.

## Unidade de análise e universo

A unidade é a combinação (grupo, classe D8, sinal, direção da discrepância). A entrada é o artefato homologado AH.7.12, que contém os dez maiores componentes por direção, ordenados por massa de discrepância e desempate determinístico por component_root.

- Grupo primário: global.
- Análises de sensibilidade: grupo de MI local positiva e complemento de MI local nula. O grupo positivo é subconjunto do global; portanto, sua concordância não será tratada como replicação independente.
- Sinais: contribuições KL positivas e contribuições KL negativas em módulo, mantidas separadas.
- Direções: excesso relativo em H={1,4} e em H={2,3}, mantidas separadas.
- Classe elegível: vetor de discrepância direcional definido e com suporte não vazio.

## Estatísticas de recorrência

Para cada combinação de grupo/sinal/direção:
1. Contar, por raiz, o número de classes elegíveis em que aparece no top-1, top-5 e top-10.
2. Calcular frequência relativa sobre o número de classes elegíveis, número de classes distintas e posição média/mediana quando aparece no top-10.
3. Listar raízes recorrentes em pelo menos duas classes, preservando a tabela completa de frequência.
4. Calcular Jaccard entre os conjuntos top-10 de cada par de classes e resumir média, mediana, mínimo e máximo; registrar pares e classes comparadas.
5. Reportar por classe o suporte direcional, participação do top-1/top-5/top-10 e raízes selecionadas.

O desempate de massas iguais segue o component_root crescente, como no artefato AH.7.12. A estatística é de recorrência dos rankings publicados, não uma medida de significância. O artefato AH.7.12 contém apenas os dez primeiros componentes; a análise não extrapola para posições inferiores.

## Controles

- Entrada imutável: artefato AH.7.12, run 49907830471, artifact 17050577051.
- Conferir SHA-256 do JSON com o manifesto incluído no ZIP.
- Não recomputar nem alterar os perfis AH.7.12.
- Testes sintéticos: raiz repetida em várias classes; conjuntos top-10 idênticos, disjuntos e parcialmente sobrepostos; classes com suporte vazio; classes não definidas; empate no top-k com ordenação determinística; troca de nomes de grupos sem alterar métricas internas.
- Verificar que a soma de frequências por raiz não excede o número de classes elegíveis em cada corte.
- Verificar que Jaccard está em [0,1] e é simétrico.

## Limites de interpretação

A recorrência de uma raiz nos rankings pode refletir características da decomposição bruta, estrutura dos estratos ou composição do censo. Não demonstra mecanismo causal, independência, significância estatística, invariância topológica ou universalidade. Como os grupos global e MI local positiva são aninhados, concordância entre eles é análise de sensibilidade, não replicação independente. O limite top-10 impede inferir ausência de recorrência fora desse corte.


## Implementação e homologação

**CI final:** [49908566904 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49908566904).  
**Artefato:** `17050436602`, `borromean-stage583cz3ah7-13-interclass-dominant-recurrence`.  
**SHA-256 ZIP:** `82add9da44e2880a5d8094399d229e25864de9b62c10e7b691d7c7a7a9f9a595`.  
**SHA-256 JSON:** `cc77968ce06604724bfedbd9e044629ec8ae18fe020dd70f37c41b25a00e9e1d`, conferido com o manifesto interno.

Cinco testes sintéticos passaram. A CI validou o manifesto do artefato AH.7.12 antes de calcular a recorrência. Duas execuções iniciais falharam por defeitos no caminho/escape da checagem SHA do workflow; ambos foram corrigidos. A execução final passou em todos os passos, incluindo testes, verificação do digest, cálculo e upload.

## Resultados — grupo global, contribuições positivas

Há 15 classes elegíveis em cada direção, gerando 105 pares de classes para Jaccard top-10.

### Direção de excesso H={1,4}

- Raiz **82674**: top-1 em 9/15 classes (60%); top-10 em 9/15.
- Raiz **175358**: top-1 em 5/15 (33,3%); top-10 em 5/15.
- Raiz **545423**: top-1 em 1/15; top-10 em 3/15.
- Raiz **332438**: top-5 e top-10 em 5/15 classes; posição média 2,0 quando aparece.
- Jaccard top-10 entre classes: média **0,28967**, mediana **0**, mínimo 0 e máximo 1.

### Direção de excesso H={2,3}

- Raízes **175358** e **545423**: cada uma top-1 em 5/15 classes (33,3%).
- Raiz **82674**: top-1 em 3/15 (20%).
- Raiz **332438**: top-5/top-10 em 8/15 (53,3%).
- Jaccard top-10 entre classes: média **0,25779**, mediana **0,09091**, mínimo 0 e máximo 1.

Há, portanto, um núcleo de raízes que reaparece em direções opostas: 82674, 175358, 545423 e 332438. Mas as posições relativas variam. A raiz 82674 domina sobretudo na direção H={1,4}; 175358 e 545423 têm presença mais equilibrada ou maior na direção H={2,3}; 332438 aparece frequentemente no top-5 sem ser top-1.

## Resultados — contribuições negativas em módulo

Somente três classes são elegíveis em cada direção no grupo global, logo as frequências têm resolução baixa e não devem ser comparadas diretamente às 15 classes positivas.

- Direção H={1,4}: raízes top-1 175358, 348646 e 566960, uma vez cada; Jaccard médio entre os três pares = 0.
- Direção H={2,3}: raiz 186237 top-1 em 2/3 classes; raiz 545423 em 1/3; Jaccard médio = 0,33333, mediana 0.

A recorrência dos termos negativos tem outro conjunto de raízes dominantes, em vez de simplesmente repetir o padrão dos termos positivos.

## Estratos e controles

O grupo de MI local positiva reproduz os mesmos rankings de raízes do grupo global nos cortes observados. Como os 284 componentes desse grupo são subconjunto do global e as raízes dominantes concentram as maiores discrepâncias, isso é uma análise de sensibilidade aninhada, não uma validação independente.

No complemento de MI local nula, nenhuma combinação sinal/direção possui suporte comum positivo entre holonomias; portanto, não há classes elegíveis para recorrência interclasses. O resultado correto é ausência de comparação definida, não recorrência zero.

## Síntese da AH.7.13

1. A recorrência interclasses existe: 82674, 175358, 545423 e 332438 reaparecem em rankings top-10 de várias classes.
2. A recorrência não equivale a um conjunto top-10 estável. A mediana do Jaccard é zero na direção H={1,4} e apenas 0,09091 na direção H={2,3}; a sobreposição varia fortemente entre pares.
3. A dominância é direcional: 82674 lidera H={1,4}; 175358 e 545423 repartem a liderança em H={2,3}.
4. Os termos negativos em módulo apresentam outra família de raízes dominantes e apenas três classes elegíveis.
5. O grupo de MI local positiva replica o padrão global, mas é aninhado; o complemento de MI local nula não oferece suporte comum para esta comparação.

O achado é uma regularidade descritiva dos rankings do censo finito, truncados em top-10. Não demonstra mecanismo topológico comum, causalidade, significância estatística, IID ou universalidade. Uma investigação posterior pode testar se a recorrência está associada a atributos estruturais das próprias componentes, desde que esses atributos sejam definidos independentemente dos rankings e submetidos a auditoria.

## Retificação interpretativa — AH.7.17

A auditoria AH.7.17 demonstrou que todos os componentes da mesma classe exata têm a mesma matriz C8 30×2 e que, em todas as listas top-10, os membros selecionados de uma classe são apenas o prefixo de menores raízes DSU. Portanto, as frequências top-1/top-5/top-10 por raiz registradas aqui são resultados do desempate determinístico após truncamento, não evidência de dominância individual entre componentes isomorfos. Os cálculos originais permanecem reproduzíveis, mas sua interpretação por raiz fica substituída. A unidade correta passa a ser a classe exata de isomorfismo; ver AH.7.17 e AH.7.18.
