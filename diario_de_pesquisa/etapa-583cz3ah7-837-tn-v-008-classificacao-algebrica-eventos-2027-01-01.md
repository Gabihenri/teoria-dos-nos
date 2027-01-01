# AH.7.837 — classificação algébrica dos eventos de segmentos

**Data:** 01/01/2027  
**Escopo:** Teoria dos Nós; TN-V-008, continuação da AH.836.  
**Estado:** classificador exato implementado; compatibilidade global de eventos simultâneos e levantamento espacial permanecem pendentes.

## 1. Objetivo

Classificar cada raiz algébrica dos determinantes de orientação da candidata PL, distinguindo interseção própria no instante crítico, contato colinear/tangencial e evento que não produz interseção entre os segmentos finitos.

## 2. Certificação exata dos sinais

Para uma raiz isolada de um polinômio-fonte, os outros três determinantes são avaliados no mesmo número algébrico. O algoritmo usa máximo divisor comum dos polinômios para detectar zeros compartilhados, intervalos racionais isolantes para separar raízes distintas e avaliação intervalar racional por Horner, refinando o intervalo até certificar sinal estritamente positivo ou negativo.

Nenhuma avaliação usa ponto flutuante. Se não for possível certificar um sinal, o verificador falha explicitamente.

## 3. Classes registradas

- proper-intersection-at-event: os quatro sinais alternam estritamente, logo os interiores dos dois segmentos se cruzam.
- collinear-or-tangent-contact: ao menos um determinante adicional zera no mesmo instante algébrico.
- no-finite-segment-intersection: os segmentos não satisfazem o critério de interseção própria naquele instante.

A classe colinear/tangencial é conservadora: distinguir tangência de sobreposição colinear exige análise adicional dos parâmetros ao longo das retas.

## 4. Limites

A classificação é local a cada par de segmentos. Um mesmo instante pode envolver mais de um par, e a compatibilidade global deve ser verificada agrupando raízes algébricas iguais, não apenas intervalos aproximados. Ainda não se certifica a ordem de alturas A>B>C durante todo o movimento nem uma isotopia ambiente.

## 5. Próxima etapa

AH.838: agrupar eventos simultâneos por igualdade algébrica exata, reconstruir o grafo de incidência no instante crítico e testar se os eventos locais são compatíveis com uma deformação regular do sistema completo.


## Retificação metodológica após CI — 01/01/2027

A CI `53192304982` terminou com sucesso e classificou 214 registros de raízes. A inspeção do próprio critério revelou uma ressalva essencial: como cada registro é construído a partir da raiz de um dos quatro determinantes, esse determinante necessariamente zera no instante considerado. Logo, a presença de um zero não prova contato colinear ou tangência dos segmentos finitos. O rótulo foi corrigido para `orientation-zero-event-needs-finite-segment-test`. A saída da CI anterior não deve ser interpretada como 214 contatos geométricos. A classificação de incidência efetiva permanece pendente e será tratada na AH.839.


## 6. CI da retificação confirmada — 01/01/2027

A execução `53192620454` (run #3) terminou com **success**. Foram reclassificados 214 registros, todos rotulados `orientation-zero-event-needs-finite-segment-test`. O resultado confirma a retificação metodológica: raízes de determinantes são eventos candidatos, não contatos geométricos automaticamente.
