# Etapa AH.7.652-C15 — estabilizador afim exato do conjunto de vértices comuns

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente pela CI.

## Objetivo
Determinar o estabilizador afim do conjunto finito dos 67 vértices comuns analisados em AH.640–AH.649, em coordenadas adaptadas racionais. Diferentemente de AH.651, não se limita a uma lista escolhida de matrizes.

## Método
Seja \(X\) o conjunto dos 67 pontos e \(c\) seu centroide exato. Definimos \(Y=X-c\) e a matriz de covariância \(C=\sum_{y\in Y} yy^T\). Uma transformação afim bijetiva de \(X\) fixa o centroide e sua parte linear preserva a métrica racional definida por \(C^{-1}\). Assim, imagens de uma base de quatro vetores centrados devem satisfazer as restrições exatas de produtos internos. O verificador enumera as imagens ordenadas compatíveis, reconstrói a única aplicação linear determinada pela base e confere a imagem de todo o conjunto.

## Resultado
A CI **53081988894**, job **164373657610**, terminou com sucesso. Logs:
- 67 vértices comuns;
- centroide \((105/134,-151/134,-295/134,69/134)\);
- base independente encontrada nos índices \((0,1,3,6)\);
- exatamente uma transformação linear reconstruída que preserva o conjunto;
- matriz resultante: identidade \(I_4\).

**Conclusão homologada:** o estabilizador afim do conjunto finito dos 67 vértices comuns, nas coordenadas racionais adaptadas usadas pelo verificador, é trivial.

## Limites
A afirmação refere-se a automorfismos afins do conjunto finito de pontos. Não classifica homeomorfismos não lineares do espaço ambiente, não demonstra equivalência ou não-equivalência topológica global dos arranjos, e não substitui uma análise de face-posets ou de colagens. O argumento computacional é exaustivo para a classe afim porque todo automorfismo afim induz uma permutação do conjunto centrado, preserva a métrica de covariância e, portanto, aparece na enumeração de imagens da base.
