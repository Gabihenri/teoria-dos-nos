# Etapa 583-CZ.3-AH.7.3 — perfil por classe D8 dos componentes com MI local positiva

**Data:** 16/12/2026  
**Estado:** protocolo e implementação preparados; CI e resultados empíricos pendentes.

## Pergunta

Os 284 componentes com MI local positiva identificados em AH.7.1/AH.7.2 concentram-se em classes específicas de palavras D8 e holonomia? A partição entre componentes com MI positiva e os demais revela diferenças por classe que a MI global oculta?

## Procedimento

1. Fixar como entrada o artefato AH.7.1 homologado, run 49803451685, artifact 17008002286.
2. Recalcular MI local com o mesmo limiar estritamente numérico de AH.7.2: MI > 10^-15 bits.
3. Agregar separadamente as matrizes 30×2 dos componentes com MI positiva e dos demais componentes, incluindo componentes sem C8 na partição complementar.
4. Reconciliar célula a célula: matriz positiva + matriz complementar = matriz global, sem arredondamentos.
5. Validar a ordem das 30 classes D8 pela marginal de linhas contra o histograma de proveniência, reconstruindo as classes canônicas sob D8.
6. Para cada classe, registrar contagens das duas holonomias, participação no total da classe e diferença entre as frações de holonomia quadrática nos dois grupos.
7. Registrar MI dos dois grupos e global separadamente. Não somar MI de grupos: informação mútua é não linear e não aditiva.
8. Produzir perfil das 60 células e ranking dos 20 componentes com maior MI local.

## Critérios

- Todos os 35.294 componentes devem ser processados.
- A soma das duas matrizes de grupo deve reproduzir exatamente as 60 células globais.
- Marginais D8 devem reconciliar com o histograma de proveniência.
- Controles sintéticos devem verificar a partição, a MI positiva, a reconstrução das 60 células e a rejeição de entradas inconsistentes.
- O workflow deve baixar o artefato homologado por run ID fixo, sem repetir o censo integral.

## Limites interpretativos

A partição é definida pela MI empírica local nesta matriz finita e rotulada. Os grupos não são amostras aleatórias nem IID. Diferenças por classe são descritivas, sem p-valores, causalidade ou alegação de invariância topológica. As MIs dos grupos não são parcelas aditivas da MI global.

## Arquivos

- scripts/analyze_stage583cz3ah7_3_positive_mi_profile.py
- scripts/tests/test_stage583cz3ah7_3_positive_mi_profile.py
- .github/workflows/verify-stage583cz3ah7-3.yml
