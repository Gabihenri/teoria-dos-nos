# AH.7.555-C15 — covariância das mudanças de levantamento central

**Data:** 31/12/2026

## Objetivo

Descrever como os 16 levantamentos centrais dos geradores são transportados pela equivalência integral M2–M3, sem confundir essa ação com as mudanças de seção do fator de extensão.

## Fórmula de transporte

Na direção \(F:N_3\to N_2\), o vetor de expoentes transforma-se por

\[
v_2=P^{-1}v_3.
\]

Uma mudança de levantamento em M3 é parametrizada por \(r_3\in\mathbb F_2^4\), atuando por

\[
L_{r_3}(v_3,k)=(v_3,k+r_3^Tv_3).
\]

Para que o diagrama comute, o vetor correspondente em M2 deve ser

\[
r_2=P^T r_3\pmod 2,
\]

equivalentemente \(r_3=(P^{-1})^T r_2\pmod2\). De fato,

\[
r_2^Tv_2=(P^Tr_3)^TP^{-1}v_3=r_3^Tv_3\pmod2.
\]

Assim, \(F\circ L_{r_3}=L_{r_2}\circ F\). Como \(P\) é unimodular, a transformação induzida em \(\mathbb F_2^4\) é bijetiva e permuta os 16 levantamentos centrais.

## Verificador

Arquivo: `verificadores/ah7555_c15_lift_change_covariance.py`.

O programa verifica a fórmula para todos os 16 vetores \(r_3\), todas as tuplas admissíveis de M2 segundo AH.531 e um conjunto simétrico de palavras normais. A identidade universal decorre da conta matricial acima; a enumeração serve como teste computacional de regressão.

## Limites e estado

O resultado descreve a covariância das mudanças de levantamento central dentro do ansatz de classe dois. Não prova, por si só, equivalência de todas as extensões centrais nem determina a classe de Whitehead. A CI de AH.555 precisa concluir antes da homologação computacional.

## Próximo passo

Consolidar a correspondência entre órbitas de parâmetros e estabilizadores sob o transporte, e separar explicitamente invariantes intrínsecos de quantidades dependentes da escolha de apresentação.
