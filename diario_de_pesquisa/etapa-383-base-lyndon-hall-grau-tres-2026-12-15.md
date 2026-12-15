# Etapa 383 — Base de Lyndon–Hall em grau 3 — 15/12/2026

## Objetivo

Expressar as classes cúbicas de Magnus da etapa 382 em uma base integral explícita da álgebra de Lie livre de grau 3 sobre três geradores, e comparar os submódulos gerados pelas duas triplas de relatores.

## Base

Usamos a ordem alfabética \(0<1<2\), correspondente a \(m_1,m_2,m_3\). As oito palavras de Lyndon de comprimento 3 são
\[
001,002,011,012,021,022,112,122.
\]
Cada palavra recebe sua bracketing padrão: para palavra não trivial, fatoramos pelo seu sufixo próprio de Lyndon mais longo e tomamos o colchete dos bracketings dos dois fatores. As coordenadas são obtidas por eliminação gaussiana exata sobre \(\mathbb Q\) na realização associativa não comutativa.

## Coordenadas obtidas

Na ordem da base acima, as coordenadas não nulas são:
\[
R_1=e_{012},\quad R_2=e_{021},\quad R_3=-e_{012}-e_{021};
\]
\[
r_1=-e_{012},\quad r_2=-e_{021},\quad r_3=e_{012}+e_{021}.
\]

Assim, as duas triplas geram exatamente a mesma rede:
\[
\mathbb Z e_{012}\oplus\mathbb Z e_{021}.
\]
Ela tem posto 2 e é primitiva no reticulado integral de posto 8 da componente de grau 3. Cada relator correspondente difere apenas pelo sinal nessa componente inicial.

## Conclusão e limites

A comparação de grau 3 confirma, agora em coordenadas de uma base integral explícita, que as duas apresentações geram a mesma rede de classes iniciais. Isso não prova igualdade dos fechos normais, equivalência Andrews–Curtis, isomorfismo dos grupos completos ou equivalência periférica.

O script usa expansão de Magnus truncada, bracketings padrão de Lyndon e eliminação gaussiana racional exata; o certificado fixa todas as coordenadas e a rede resultante.
