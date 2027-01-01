# AH.7.638-C15 — comparação exata dos *scaffolds* de normais

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente (CI `53077161415`, job `164358130972`).

## Objetivo

Identificar exatamente a diferença entre o *scaffold* padrão de M3 e o *scaffold* de M2 transportado para coordenadas M3, sem confundir igualdade de direções com igualdade de níveis ou equivalência topológica.

## Método

Para a mudança (y=Px), cada normal (n) transforma-se em (P^{-T}n). Foram comparados, módulo troca de sinal, os conjuntos finitos formados pelos quatro normais coordenados e pelas quatro linhas de H2/H3. A comparação usa aritmética inteira/racional exata.

A matriz obtida é
[
P^{-T}=
\begin{pmatrix}
1&-3&-3&0\\
0&1&0&0\\
0&-2&-1&0\\
-1&-1&1&1
\end{pmatrix}.
]

## Resultado

A CI confirmou:
- 6 direções não orientadas distintas no *scaffold* transportado;
- 6 direções não orientadas distintas no *scaffold* padrão M3;
- exatamente **1 direção comum**;
- 5 direções exclusivas do *scaffold* transportado;
- 5 direções exclusivas do *scaffold* padrão M3.

A única direção comum, módulo sinal, é ((0,0,0,1)). As cinco direções exclusivas de cada conjunto foram impressas e verificadas pela CI; portanto, os dois conjuntos não são iguais.

## Interpretação e limites

O resultado fornece a explicação algébrica exata para a discrepância de AH.636: os *scaffolds* usam conjuntos de direções essencialmente distintos, apesar da conjugação integral dos dados afins M2–M3. AH.637 mostrou que, ao transportar o *scaffold* de M2 por (P^{-T}), a enumeração recupera exatamente os 1.086 segmentos transportados.

**Verificado computacionalmente:** comparação dos conjuntos de direções não orientadas, com interseção de cardinalidade 1.

**Não inferido:** coincidência dos níveis/offsets, igualdade de arranjos após alguma identificação adicional, equivalência das estruturas de faces ou equivalência topológica global no toro. Essas questões exigem análises próprias.
