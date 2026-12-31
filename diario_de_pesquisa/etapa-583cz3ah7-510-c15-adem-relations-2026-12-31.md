# Etapa 583-CZ.3-AH.7.510-C15 — relações de Adem e fechamento das operações de Steenrod

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7510_c15_adem_relations.py\`

## 1. Relações de Adem relevantes

Para \(a<2b\), as relações de Adem em característica dois são
\[
Sq^aSq^b=\sum_{t=0}^{\lfloor a/2\rfloor}
\binom{b-t-1}{a-2t}Sq^{a+b-t}Sq^t.
\]

Nos dois casos de menor grau:
\[
Sq^1Sq^1=0,
\qquad
Sq^1Sq^2=Sq^3.
\]
Os coeficientes binomiais são, respectivamente, \(\binom01=0\) e \(\binom11=1\).

## 2. Aplicação aos três modelos

AH.508 determinou \(Sq^1\) por Bockstein; AH.509 demonstrou que \(Sq^2\) é a operação nula em todos os graus. Portanto:
- \(Sq^1\circ Sq^1=0\), como exige Adem;
- \(Sq^1\circ Sq^2=0\);
- pela relação \(Sq^1Sq^2=Sq^3\), também \(Sq^3=0\) como operação nos grupos de cohomologia dos três modelos.

Para \(k\ge4\), operações \(Sq^k\) têm alvo acima da dimensão quatro quando aplicadas a classes de grau pelo menos \(k\), e anulam-se por instabilidade quando o grau é menor que \(k\). Logo não há outras operações positivas além de \(Sq^1\) potencialmente não nulas.

## 3. Conclusão e limite

A estrutura de operações de Steenrod efetivamente possível nos três modelos reduz-se a \(Sq^1\), cujos postos foram calculados em AH.508. Isso não determina o anel cup completo módulo dois: ainda faltam produtos entre classes que não são detectados pelos postos de \(Sq^1\), nem representantes explícitos em uma base de cohomologia.

**Demonstrado:** relações de Adem relevantes, \(Sq^1Sq^1=0\), \(Sq^3=0\), e ausência de operações \(Sq^k\) para \(k\ge2\) não nulas.

Verificador: \`verificadores/ah7510_c15_adem_relations.py\`.
