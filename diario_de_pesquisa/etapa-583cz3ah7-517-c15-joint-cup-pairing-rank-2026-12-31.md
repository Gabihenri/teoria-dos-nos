# Etapa 583-CZ.3-AH.7.517-C15 — posto conjunto das avaliações cup em ciclos bar

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7517_c15_joint_cup_pairing_rank.py\`

## Objetivo

Combinar os seis ciclos de comutadores da AH.484 com os ciclos Tor construídos na AH.516. Para cada ciclo \(C\), avaliamos todos os produtos dos caracteres da base AH.514:
\[
\mathcal P(C)=(\langle\chi_r\smile\chi_s,C\rangle)_{r,s}.
\]
As linhas concatenadas das matrizes formam uma matriz de emparelhamento sobre \(\mathbb F_2\).

## Método

Os ciclos de comutadores são construídos no bar normalizado a partir do caminho \([T(e_i)|T(e_j)|T(-e_i)|T(-e_j)]\), corrigido pelos termos \([T(e_i)|T(-e_i)]\) e \([T(e_j)|T(-e_j)]\), de modo que a fronteira é exatamente zero. Os ciclos Tor são reutilizados das cadeias AH.516, com fronteira \(2z\), e reduzidos módulo dois. O posto é calculado por eliminação gaussiana exata em \(\mathbb F_2\).

As dimensões esperadas são \(\dim H^2(M_i;\mathbb F_2)=6,4,4\), respectivamente, conforme AH.473.

## Interpretação

O posto da matriz de emparelhamento mede quantas combinações dos ciclos são separadas pelos produtos de duas classes de grau um. Se atingir 6, 4, 4, isso prova independência desses ciclos em \(H_2(F_2)\) e, usando as dimensões já estabelecidas, que formam uma base. Se o posto for menor, as avaliações cup de grau um não bastam para certificar a geração; será necessário acrescentar cociclos de grau dois ou ciclos adicionais.

Esta etapa não pressupõe o resultado: o posto é calculado e comparado com as dimensões UCT, com conclusão condicional ao valor obtido.

Verificador: \`verificadores/ah7517_c15_joint_cup_pairing_rank.py\`.
