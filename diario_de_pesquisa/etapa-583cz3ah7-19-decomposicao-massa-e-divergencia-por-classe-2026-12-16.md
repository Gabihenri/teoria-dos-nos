# Etapa 583-CZ.3-AH.7.19 — decomposição entre massa e divergência por classe exata

**Data:** 16/12/2026  
**Estado:** protocolo registrado; implementação e CI pendentes.

## Motivação

AH.7.18 calculou a contribuição KL total por classe exata e o escore por componente. A identidade (K_{jh}=p(j\mid h)D_{KL}(P(W\mid j,h)\Vert P(W\mid h))) permite separar dois fatores: a massa bruta da classe e a intensidade da divergência do seu perfil D8 em relação à distribuição marginal.

A AH.7.19 mede esses fatores separadamente para explicar por que uma classe pode ter alto escore por componente mas baixa contribuição total, ou grande contribuição total por multiplicidade/massa.

## Definições

Para classe (j), multiplicidade (m_j), matriz por componente (n_{jwh}), holonomia (h):

[
C_{jh}=\sum_w n_{jwh},\quad
p_{j\mid h}=\frac{m_j C_{jh}}{N_h},\quad
P(W=w\mid j,h)=\frac{n_{jwh}}{C_{jh}},
\quad P(W=w\mid h)=\frac{R_{wh}}{N_h}.
]

Divergência de intensidade:

[
D_{jh}=D_{KL}(P(W\mid j,h)\Vert P(W\mid h)).
]

Contribuição total da classe:

[
K_{jh}=p_{j\mid h}D_{jh}.
]

Contribuição por componente:

[
\kappa_{jh}=\frac{C_{jh}}{N_h}D_{jh}=\frac{K_{jh}}{m_j}.
]

A decomposição é calculada separadamente por holonomia. Classes com (C_{jh}=0) têm massa e contribuição zero, e divergência não definida (null).

## Resultados

Para cada grupo (global, MI local positiva, complemento de MI local nula):
- massa da classe por holonomia;
- divergência (D_{jh}) em bits;
- produto (K_{jh}), comparado ao valor AH.7.18;
- escore por componente (kappa_{jh});
- rankings independentes por massa, divergência e contribuição total;
- soma de massas por holonomia igual a 1;
- soma das contribuições de classes igual a (I(W;C\mid H=h));
- contribuição ponderada entre holonomias igual a (I(W;C\mid H)).

## Controles

- AH.7.1: run 49803451685, artifact 17008002286, JSON SHA-256 `42c2024236ad3cf23773eac8d326664026f7dfe71e6a3885c561a253748d9a87`.
- 583-AB: run 49766437176, artifact 16981704053, JSON SHA-256 `52a3325da87e0431f07e3372aa9674aa12b0012f007a7774d4cccd61d24cbeb1`.
- AH.7.16: run 49910985832, artifact 17051836325, JSON SHA-256 `b219e7d95db048f49ccf0e33838918126999a160c6de1b6b3435182238850206`.
- AH.7.17: run 49911648969, artifact 17050673060, JSON SHA-256 `68f84e025d509e949ad634f284c957a9df1582a618883943cc26c7fe37a3801c`.
- AH.7.18: run 49912713256, artifact 17052996168, JSON SHA-256 `840512bc5e79fc890e32fad98824cf0b88bf113e194addfd83cc25006edbd4f0`.
- AH.7.8: run 49905354852, artifact 17049086470, JSON SHA-256 `ca7eeb385eedfdb04e4104ced3f0a8a5678086348b8f8a80cada5ba12fee050b`.
- Reconciliar massa, divergência, produto e contribuição por componente dentro de (10^{-12}) bits; massas somam 1 por estrato/holonomia.
- Testes sintéticos para massa zero, divergência zero, KL positiva e identidade (pD=K).

## Limites

A decomposição é algébrica e descritiva para a distribuição empírica finita. A intensidade KL não é efeito causal nem medida topológica. Não há inferência IID, teste de significância ou invariância topológica demonstrados.
