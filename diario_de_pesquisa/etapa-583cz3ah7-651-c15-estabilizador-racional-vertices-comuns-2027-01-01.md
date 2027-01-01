# Etapa AH.7.651-C15 — estabilizador racional finito dos vértices comuns

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente pela CI.

## Objetivo
Ampliar a investigação de AH.650 além das 384 isometrias coordenadas do hipercubo adaptado, testando uma família explícita de sete aplicações lineares invertíveis sobre \(\mathbb Q^4\). O conjunto considerado é o dos 67 vértices comuns do recorte finito comparado em AH.640–AH.649, com a função de diferença assinada \(\Delta\).

## Família testada
Identidade; escala racional diagonal; reflexão; transposição de coordenadas; cisalhamento com coeficiente 1/2; cisalhamento triangular racional; e transformação triangular racional com diagonal não unitária. Todas as matrizes têm determinante não nulo.

## Resultado
A execução CI **53081214881**, job **164371148690**, terminou com sucesso. Para cada uma das sete matrizes, o script calculou a imagem exata dos 67 vértices, sem arredondamento:

- identidade: preserva o conjunto ponto a ponto e preserva \(\Delta\);
- as outras seis aplicações: não preservam o conjunto dos 67 vértices;
- estabilizador do conjunto dentro da família testada: somente identidade;
- estabilizador da rotulagem \(\Delta\) dentro da família testada: somente identidade.

## Interpretação e limites
O resultado é uma ampliação finita e explícita da constatação de AH.650. Ele não demonstra que o estabilizador seja trivial em todo \(GL(4,\mathbb Q)\), nem classifica todas as transformações afins racionais possíveis. Tampouco implica não-equivalência topológica dos objetos globais: a análise incide apenas sobre o conjunto finito de vértices comuns e sua função \(\Delta\).

**Conclusão:** AH.651-C15 homologada computacionalmente, restrita à família racional de sete matrizes especificada no verificador.
