# Etapa 583-CZ.3-AH.7.439-C15 — obstrução exata após ajustes por raízes da unidade

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`  
**Verificador:** `verificadores/ah7439_c15_root_twist_lifts.py`

> **Desambiguação editorial:** já existe no repositório um AH.7.439, de 17/12/2026, sobre resíduos normalizados por componentes. Este registro usa o qualificador **C15** e não altera nem substitui a etapa anterior. A identificação documental inclui código qualificado, título, data e caminho.

## 1. Objetivo

A AH.7.438-C15 mostrou que os alvos puros
[
(1,1,1,\eta_2),\qquad (1,1,u_5,1)
]
não têm levantamentos integrais em (R=\mathbb Z[t]/(t^{15}-1)). Restava saber se a obstrução poderia ser removida multiplicando cada componente ciclotômica por uma raiz da unidade.

Nesta etapa são examinadas **todas** as escolhas independentes de raízes da unidade nos quatro componentes racionais. O teste é exato, não numérico.

## 2. Conjunto completo de ajustes de torção

A decomposição racional usa os fatores de condutores (d=1,3,5,15):
[
\mathbb Q[C_{15}]\cong
\mathbb Q\times\mathbb Q(\zeta_3)\times
\mathbb Q(\zeta_5)\times\mathbb Q(\zeta_{15}).
]
As raízes da unidade em cada campo são, respectivamente,
[
\mu_2=\{\pm1\},\quad
\mu_6=\{\pm\zeta_3^k:0\le k<3\},\quad
\mu_{10}=\{\pm\zeta_5^k:0\le k<5\},\quad
\mu_{30}=\{\pm\zeta_{15}^k:0\le k<15\}.
]
Logo há
[
2\cdot6\cdot10\cdot30=3600
]
tuplas de ajustes independentes.

Para a direção (eta_2), o alvo ajustado é
[
(\epsilon_1,\epsilon_3\zeta_3^{k_3},
\epsilon_5\zeta_5^{k_5},
\epsilon_{15}\zeta_{15}^{k_{15}}\eta_2).
]
Para a direção (u_5), é
[
(\epsilon_1,\epsilon_3\zeta_3^{k_3},
\epsilon_5\zeta_5^{k_5}u_5,
\epsilon_{15}\zeta_{15}^{k_{15}}).
]
Aqui cada (epsilon_d\in\{\pm1\}) e cada expoente percorre um sistema completo de resíduos módulo (d). O conjunto é uma sobreaproximação segura: inclui também escolhas que talvez não sejam compatíveis entre si numa colagem específica. Se nem essa família ampliada admite levantamento integral, tampouco o admite qualquer subconjunto compatível.

## 3. Matriz integral de avaliação

Para (P(t)=\sum_{j=0}^{14}c_jt^j), com (c_j\in\mathbb Z), consideramos o vetor de restos de (P) módulo
[
(\Phi_1,\Phi_3,\Phi_5,\Phi_{15})
]
nas bases de potências de cada quociente. A matriz (M\in M_{15}(\mathbb Z)) do mapa de avaliação tem
[
\boxed{\det M=30375=3^5\cdot5^3.}
]
Portanto cada tupla de componentes tem um único representante racional de grau menor que 15. Ela possui levantamento em (R) se, e somente se, os 15 coeficientes desse representante são inteiros.

O verificador constrói (M) a partir dos polinômios ciclotômicos, calcula o determinante por eliminação de Bareiss e inverte (M) com aritmética exata em (mathbb Q). Não há aproximações de ponto flutuante.

## 4. Enumeração exata — direção (eta_2)

Foram examinadas as 3600 tuplas de raízes da unidade. Para cada uma, resolveu-se o sistema linear racional correspondente ao alvo ajustado.

O denominador comum mínimo dos 15 coeficientes do representante racional distribuiu-se assim:
[
\begin{array}{c|r}
\text{denominador}&\text{número de tuplas}\\\hline
3&300\\
15&3300
\end{array}
]
Nenhum dos 3600 representantes tem todos os coeficientes inteiros. Logo:
[
\boxed{\text{não existe levantamento integral de }\eta_2
\text{ mesmo após qualquer ajuste independente por raízes da unidade.}}
]

## 5. Enumeração exata — direção (u_5)

A enumeração das 3600 tuplas para o alvo com (u_5) no componente de condutor 5 produziu:
[
\begin{array}{c|r}
\text{denominador}&\text{número de tuplas}\\\hline
15&3600
\end{array}
]
Novamente, nenhum representante racional é integral:
[
\boxed{\text{não existe levantamento integral de }u_5
\text{ mesmo após qualquer ajuste independente por raízes da unidade.}}
]

## 6. Consequência para a rede global de unidades

A obstrução da AH.7.438-C15 não era um artefato de uma escolha particular de sinais ou de geradores das raízes da unidade. A AH.7.439-C15 prova que as duas direções puras (eta_2) e (u_5) não podem ser isoladas em seus fatores, nem mesmo permitindo torção arbitrária nos outros fatores e no fator selecionado.

Isso **não** prova que as classes de (eta_2) ou (u_5) estejam ausentes da imagem de (K_1(R)) ou de (operatorname{Wh}(C_{15})). Levantamentos globais podem envolver produtos mistos de várias unidades reais, em vez de uma única direção isolada. A direção (eta_4) continua a ter o levantamento integral unitário (U_4=\eta_4-N), estabelecido nas AH.7.436–438-C15.

O problema passa a ser determinar o sub-reticulado de combinações
[
\eta_2^a\eta_4^b u_5^c
]
que admite levantamentos integrais, com ajustes de raízes da unidade. A enumeração desta etapa não determina ainda esse sub-reticulado, nem prova que qualquer levantamento integral encontrado para uma combinação seja automaticamente uma unidade: a inversibilidade deve ser verificada separadamente.

## 7. Verificação computacional

Arquivo: `verificadores/ah7439_c15_root_twist_lifts.py`.

Execução local no ambiente de trabalho, com Python e biblioteca padrão:
- determinante da matriz de avaliação: (30375);
- direção (eta_2): 3600 tuplas, 0 levantamentos integrais;
- direção (u_5): 3600 tuplas, 0 levantamentos integrais;
- todos os cálculos feitos com frações exatas.

**Classificação:** resultado verificado computacionalmente por enumeração exaustiva finita e álgebra racional exata. A prova de que a enumeração cobre todas as raízes da unidade decorre das descrições explícitas dos grupos (mu_2,mu_6,mu_{10},mu_{30}). Não se declara CI remota aprovada nesta etapa; foi adicionado workflow específico para execução independente.

## 8. Limitações e próximos passos

1. Determinar o reticulado de expoentes ((a,b,c)\in\mathbb Z^3) cujas combinações de unidades reais admitem levantamento integral após torções.
2. Construir os levantamentos correspondentes e testar suas normas/determinantes de multiplicação para decidir quais são unidades de (R).
3. Calcular o índice do reticulado obtido na rede de unidades real e relacioná-lo com a imagem em (K_1(R)).
4. Só então extrair coordenadas integrais da torção residual e comparar os multiplicadores (a=1,4,11,14).

A classe residual de (F_3^{(4)}) permanece não trivial e de ordem infinita, conforme AH.7.432. A presente etapa não altera esse resultado e não declara resolvida a torção de (C_{15}).

## Referências e encadeamento

- AH.7.405–406 — unidade residual e avaliações ciclotômicas.
- AH.7.434–436 — unidades reais e base integral de (E(K^+)/\{\pm1\}).
- AH.7.437–438-C15 — identificação da direção (eta_4) e obstrução aos levantamentos puros de (eta_2,u_5).
- Verificador: `verificadores/ah7439_c15_root_twist_lifts.py`.
- Davis–Kirk, *Lecture Notes in Algebraic Topology*, seção 11.6: https://webhomes.maths.ed.ac.uk/~v1ranick/papers/davkir.pdf.

Não se faz alegação de originalidade ou prioridade.
