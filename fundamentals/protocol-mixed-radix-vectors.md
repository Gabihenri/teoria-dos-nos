# Protocolo — codificação mista sem perda para vetores finitos

## Definição
Seja um vetor de inteiros não negativos \(\mathbf{x}=(x_0,\ldots,x_{k-1})\), com limites conhecidos \(0\le x_i\le M_i\). Defina os radices \(r_i=M_i+1\) e a codificação
\[
N=x_0+r_0x_1+r_0r_1x_2+\cdots+
\left(\prod_{j=0}^{k-2}r_j\right)x_{k-1}.
\]
Equivalentemente, é uma representação posicional de base mista.

## Teorema
A aplicação é uma bijeção entre o produto cartesiano
\[
D=\prod_{i=0}^{k-1}\{0,1,\ldots,M_i\}
\]
e os inteiros \(\{0,1,\ldots,\prod_i r_i-1\}\).

## Demonstração
A divisão euclidiana sucessiva recupera
\[
x_0=N\bmod r_0,\quad N_1=\lfloor N/r_0\rfloor,
\]
e repete o processo para \(r_1,\ldots,r_{k-2}\); o último quociente é \(x_{k-1}\). Como cada resto é único e está no intervalo permitido, o vetor é recuperado unicamente. O número de vetores no domínio é \(\prod_i r_i\), igual ao número de inteiros no contradomínio indicado. A injetividade e a igualdade de cardinalidades dão a bijeção.

## Limites e metadados
A ordem das coordenadas e todos os limites \(M_i\) integram o esquema. O decodificador deve receber a mesma sequência de radices. Alterar ordem ou limite sem versionar o esquema invalida a interpretação, mesmo que o inteiro codificado permaneça igual.

## Relação com AH.495
Para \(k=2\), \(M_0=9\), \(M_1=9\), obtém-se \(r_0=10\) e \(N=x_0+10x_1\), exatamente a codificação radix investigada na AH.492–AH.495.

## Escopo
O teorema é matemático para caixas finitas com limites conhecidos. A verificação computacional da etapa testa implementações e casos finitos; não substitui a demonstração. Não afirma compressão, redução de suporte, equivalência topológica ou invariância de nós.
