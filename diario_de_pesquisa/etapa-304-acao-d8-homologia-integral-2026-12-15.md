# Etapa 304 — Ação de D8 na homologia integral — 15/12/2026

## Objetivo
Derivar a ação dos oito automorfismos combinatórios sobre H0, H1 e H2 diretamente dos mapas integrais de cadeias e comparar com a ação periférica previamente calculada.

## Base integral de H1
Usam-se os ciclos (mu_s, lambda_s) e as cocadeias integrais (u_mu, u_lambda). A matriz de períodos foi recalculada:
\[
\begin{pmatrix}
u_\mu(\mu_s)&u_\mu(\lambda_s)\\
u_\lambda(\mu_s)&u_\lambda(\lambda_s)
\end{pmatrix}
=I_2.
\]
As cocadeias são cociclos integrais (verificação em todas as 24 faces) e a Etapa 303 provou que H1 é livre de posto 2. Portanto, os ciclos formam uma base integral de H1.

## Resultados por grau
- H0 = Z: todos os oito automorfismos agem pela identidade, pois a superfície é conexa.
- H1 = Z^2: na base ordenada (mu_s, lambda_s), os índices canônicos 0, 1, 6 e 7 agem por I2; os índices 2, 3, 4 e 5 agem por -I2.
- H2 = Z: a cadeia fundamental, soma dos 24 triângulos já orientados coerentemente, é fixa pelos oito automorfismos. Todos têm grau superficial +1.

## Representação
A ação em H1 foi verificada como homomorfismo para todos os 64 pares da tabela de multiplicação:
\[
\rho(D_8)=\{I_2,-I_2\}\cong C_2.
\]
O núcleo tem ordem 4 e índices [0,1,6,7]. É o subgrupo cíclico C4=<r>, com gerador rotacional de índice 6. A reflexão de índice 2 age por -I2.

Logo:
\[
D_8/\ker\rho\cong C_2.
\]
A homologia não distingue os quatro elementos do núcleo e identifica os quatro elementos restantes numa única ação -I2.

## Interpretação geométrica cuidadosa
A ação -I2 inverte simultaneamente os dois ciclos de uma base do toro, mas tem determinante +1. Assim, preserva a orientação da superfície e não é uma reversão da orientação do toro.

## Reprodutibilidade
Verificador: scripts/borromean_semisimplicial_homology_action.py.

Workflow [49474478961](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49474478961): success. O log confirma identidade em H0, quatro matrizes I2 e quatro -I2 em H1, imagem C2, núcleo de ordem 4, lei de representação nos 64 produtos e cadeia fundamental de H2 fixa.

## Limites
A base (mu_s,lambda_s) é combinatória e periférica da cúspide strand. Não há identificação com os meridianos nomeados m1,m2,m3 de Meilhan. Tampouco se afirma que os oito automorfismos esgotem homeomorfismos ou isometrias hiperbólicas do complemento.

## Próxima etapa
Etapa 305: estudar a ação do núcleo C4 em nível mais fino que a homologia, procurando invariantes celulares ou de cadeias que distingam seus quatro elementos. Em paralelo, determinar se a ação -I2 de uma reflexão possui representante geometricamente realizado na estrutura de triangulação, sem confundir automorfismo simplicial com isometria hiperbólica.
