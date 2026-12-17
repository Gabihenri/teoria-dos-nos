# Etapa 583-CZ.3-AH.7.295 — classificação dos perfis de fibras extremais em 5×5

**Data:** 17/12/2026  
**Branch:** \`main\`

## 1. Pergunta

Na etapa anterior, o censo identificou 315 multiconjuntos conectados e cobridores com \(C_4\) para os quais \(\mu=16\). Agora classificamos o perfil das fibras da aplicação
\[
\Phi:\mathcal P([5])\longrightarrow\mathcal P([5]),\qquad
\Phi(S)=\bigcup_{i\in S}B_i.
\]

Para cada família, sejam:
- \(s_1\): número de fibras de cardinalidade exatamente 1;
- \(s_{\ge2}\): número de fibras de cardinalidade pelo menos 2;
- \(L\): maior cardinalidade de uma fibra.

## 2. Partição exata dos 315 casos extremais

O censo completo dos 246.239 multiconjuntos com \(C_4\) confirma que o máximo de \(\mu\) é 16 e ocorre em 315 famílias. Os perfis extremais particionam-se exatamente assim:

| \(s_1\) | \(s_{\ge2}\) | \(L\) | Famílias |
|---:|---:|---:|---:|
| 15 | 1 | 17 | 65 |
| 14 | 2 | 9 | 140 |
| 12 | 4 | 5 | 90 |
| 8 | 8 | 3 | 20 |
| **Total** | | | **315** |

A soma dos números de fibras é sempre 16. A soma das cardinalidades de todas as fibras é sempre 32, pois existem \(2^5\) subfamílias. Consequentemente, o excesso total
\[
\sum_{Y:\Phi^{-1}(Y)\ne\varnothing}
(|\Phi^{-1}(Y)|-1)=32-16=16
\]
é fixo, mas pode distribuir-se de formas muito diferentes.

## 3. Histograma completo de \(\mu\)

Para referência e reprodutibilidade, a distribuição exata entre todas as famílias conectadas, cobridoras e com \(C_4\) é:

| \(\mu\) | Famílias |
|---:|---:|
| 2 | 1 |
| 3 | 115 |
| 4 | 1.740 |
| 5 | 9.325 |
| 6 | 25.460 |
| 7 | 42.351 |
| 8 | 47.860 |
| 9 | 44.850 |
| 10 | 34.125 |
| 11 | 21.935 |
| 12 | 11.022 |
| 13 | 5.160 |
| 14 | 1.740 |
| 15 | 240 |
| 16 | 315 |
| **Total** | **246.239** |

## 4. Consequência para a estratégia de prova

A distribuição exclui duas simplificações excessivas:

1. Não é verdade que toda família extremal tenha uma única fibra muito grande: em 20 casos, há oito fibras não triviais e cada fibra tem tamanho no máximo 3.
2. Não é verdade que as colisões extremas sejam sempre concentradas em poucas uniões: os quatro perfis têm estruturas bastante diferentes.

Uma prova geral precisará controlar a soma dos excessos das fibras, e não apenas a maior fibra nem a quantidade de fibras não triviais.

Identidade exata:
\[
2^m-\mu=\sum_{Y\in\operatorname{Im}\Phi}
\bigl(|\Phi^{-1}(Y)|-1\bigr).
\]
No caso \(m=5,\mu=16\), esse excesso vale 16.

Esta identidade é contábil, não uma prova do limite conjecturado. O desafio continua sendo mostrar que a presença de \(C_4\), junto com conectividade e cobertura, força excesso de pelo menos \(2^{m-1}\).

## 5. Implementação e validação

- \`scripts/verify_stage583cz3ah7_295_m5_fibre_profiles.py\`
- \`scripts/tests/test_stage583cz3ah7_295_m5_fibre_profiles.py\`
- \`.github/workflows/verify-stage583cz3ah7-295.yml\`

O verificador enumera todos os multiconjuntos de cinco geradores não vazios, calcula as fibras por máscaras de união e confirma tanto o histograma integral de \(\mu\) quanto a partição dos 315 casos extremais.

## 6. Estado científico

**Exato por enumeração:** histograma completo de \(\mu\) para os 246.239 casos; classificação dos 315 extremizadores em quatro perfis de fibras.

**Identidade geral:** o déficit \(2^m-\mu\) é a soma dos excessos de cardinalidade das fibras não vazias.

**Em aberto:** obter uma estimativa inferior estrutural para esse excesso a partir de \(C_4\), conectividade e cobertura, em dimensão arbitrária. Nenhuma prova geral foi estabelecida nesta etapa.

## 7. CI e homologação

A execução [\`50015863027\`](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50015863027) foi concluída com sucesso. O censo completo, o histograma de \(\mu\), a partição dos 315 extremizadores e os testes unitários foram aprovados. Isso homologa a reprodutibilidade computacional dos dados desta etapa, não a conjectura em dimensão arbitrária.
