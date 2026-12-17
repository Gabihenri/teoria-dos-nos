# Etapa 583-CZ.3-AH.7.496 — generalização para codificação mista de múltiplas coordenadas

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Motivação
A AH.495 formaliza a injetividade de \(x+By\) sob a restrição \(0\le x<B\). A pergunta seguinte é se a construção se estende a vetores de dimensão arbitrária com limites coordenados conhecidos.

## Resultado matemático
Para limites \(0\le x_i\le M_i\), a codificação posicional de base mista com radices \(r_i=M_i+1\) é bijetiva entre a caixa finita e os inteiros de zero até \(\prod_i r_i-1\). A demonstração usa divisão euclidiana sucessiva e contagem de cardinalidades.

## Verificação computacional
O verificador implementa codificação e decodificação genéricas, valida limites e testa reconstrução exata em caixas pequenas e não uniformes, inclusive dimensão 1 e dimensões maiores. Os testes devem verificar unicidade dos códigos no domínio enumerado, intervalo do código e rejeição de vetor fora dos limites.

## Metadados obrigatórios
A reversibilidade depende da ordem das coordenadas e da sequência de limites/radices. Esses dados devem acompanhar o inteiro codificado. Uma mudança no esquema exige versionamento; não é permitido inferir limites ausentes.

## Estado
Teorema demonstrado analiticamente neste registro. Verificação de implementação e CI pendentes. Não homologar até execução bem-sucedida e inspeção dos resultados.

## Limites de interpretação
A generalização é uma técnica de codificação de vetores inteiros finitos. Não implica compressão: o inteiro codificado pode exigir tantos ou mais bits que a representação original, dependendo dos limites e do formato. Não é, por si, um invariante de nó ou link.
