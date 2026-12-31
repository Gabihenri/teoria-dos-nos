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


## 4. Resultado do posto conjunto (execução CI 53054292319)

A eliminação gaussiana em \(\mathbb F_2\) produziu:
\[
\operatorname{rank}P_{M1}=5,\qquad
\operatorname{rank}P_{M2}=2,\qquad
\operatorname{rank}P_{M3}=2.
\]
As dimensões UCT de \(H_2(F_2)\) são \(6,4,4\), respectivamente. Portanto, os produtos de duas classes de grau um detectam subespaços de dimensões 5, 2 e 2 no espaço dual dos ciclos testados, mas **não** separam todas as dimensões de \(H_2(F_2)\). Em particular, o posto não é a dimensão do subespaço de ciclos gerado, e os ciclos com linhas nulas podem ser não triviais, apenas invisíveis aos produtos \(H^1\smile H^1\).

A conclusão correta é que o emparelhamento cup de grau um não basta para certificar uma base de \(H_2(F_2)\). Faltam classes/cociclos de grau dois ou operações adicionais para detectar as direções restantes. Este é um resultado negativo informativo, não uma falha da CI.
