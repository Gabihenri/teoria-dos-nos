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
