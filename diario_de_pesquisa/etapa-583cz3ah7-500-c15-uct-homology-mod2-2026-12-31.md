# Etapa 583-CZ.3-AH.7.500-C15 — decomposição UCT de \(H_2(M_i;\mathbb F_2)\)

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7500_c15_uct_homology_mod2.py\`

## 1. Sequência exata universal

A UCT para homologia, com coeficientes em \(\mathbb F_2\), fornece
\[
0\longrightarrow H_2(M_i;\mathbb Z)\otimes\mathbb F_2
\longrightarrow H_2(M_i;\mathbb F_2)
\longrightarrow \operatorname{Tor}_1^\mathbb Z(H_1(M_i;\mathbb Z),\mathbb F_2)
\longrightarrow0.
\]
Como os grupos integrais já foram determinados, as dimensões são:
\[
\dim H_2(M_1;\mathbb F_2)=
(2+2)+2=6,
\]
\[
\dim H_2(M_2;\mathbb F_2)=
(2+1)+1=4,\qquad
\dim H_2(M_3;\mathbb F_2)=4.
\]

## 2. O que os seis ciclos integrais podem detectar

As reduções dos ciclos bar integrais pertencem à imagem
\[
H_2(M_i;\mathbb Z)\otimes\mathbb F_2
\hookrightarrow H_2(M_i;\mathbb F_2),
\]
cuja dimensão é 4 em M1 e 3 em M2/M3. Há ainda um quociente UCT de dimensão 2 em M1 e dimensão 1 em M2/M3, vindo de \(\operatorname{Tor}(H_1,\mathbb F_2)\).

Logo, mesmo que os seis ciclos bar gerassem toda a imagem da redução integral, eles não poderiam, por si sós, gerar \(H_2(M_i;\mathbb F_2)\). São necessários representantes adicionais para a contribuição Tor, que não são reduções de ciclos integrais.

## 3. Consequência para AH.499

As seis avaliações pares da AH.484 provam apenas que o produto reduzido tem avaliação zero nos seis ciclos integrais listados. Não provam que a classe global em \(H^2(M_i;\mathbb F_2)\) é zero. A lacuna não é uma falha numérica: é exatamente a contribuição \(\operatorname{Tor}(H_1,\mathbb F_2)\) que a UCT acrescenta.

## 4. Próximo requisito

Para determinar a classe global, construir representantes explícitos dos geradores da contribuição Tor (por cadeias com fronteira duas vezes um ciclo integral de \(H_1\)) e calcular neles o cociclo cup. Depois, completar uma base de \(H_2(M_i;\mathbb F_2)\) e comparar as avaliações.

**Demonstrado:** decomposição e dimensões UCT; limite lógico das avaliações de AH.484.

**Em aberto:** representantes concretos dos geradores Tor e avaliação do cup neles.
