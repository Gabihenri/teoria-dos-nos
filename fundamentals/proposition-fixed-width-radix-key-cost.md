# Proposição — custo mínimo de chaves na codificação radix observada

## Modelo de custo

Considere o suporte conjunto finito de pares inteiros \((X,Y)\), com
\(0\le X\le M_X\), \(0\le Y\le M_Y\). Em codificação de largura fixa, as chaves bivariadas exigem
\[
b_{\rm bi}=\lceil\log_2(M_X+1)\rceil+
\lceil\log_2(M_Y+1)\rceil
\]
bits por par. A codificação radix \(n=X+B Y\), com \(B=M_X+1\), tem
\(0\le n\le M_X+B M_Y\), e exige
\[
b_{\rm rad}=\lceil\log_2(M_X+B M_Y+1)\rceil
\]
bits por chave. Os coeficientes/multiplicidades e metadados de classe são mantidos idênticos e não entram nesta comparação.

## Instância AH.492

O censo encontrou \(M_X=M_Y=9\), \(B=10\) e expoente máximo \(93\). Portanto:
\[
b_{\rm bi}=4+4=8,\qquad b_{\rm rad}=\lceil\log_2 94\rceil=7.
\]
Para 348 chaves de suporte, a codificação radix economiza exatamente 348 bits (43,5 bytes) no modelo fixo de chaves, antes de alinhamento, cabeçalhos ou custos de serialização.

## Limitações

Isto não demonstra redução de 1 bit em JSON, CSV, banco de dados ou arquivo comprimido; tais formatos têm overheads próprios. Também não reduz o número de registros nem os dados de multiplicidade. É uma comparação idealizada e explícita de largura fixa das chaves, válida para os limites observados.