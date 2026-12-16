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


## Implementação e homologação

**CI final:** [49913330765 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49913330765).  
**Artefato:** `17052701005`, `borromean-stage583cz3ah7-19-class-mass-divergence`.  
**SHA-256 ZIP:** `a6ba752f21c0ff0f360a73815d7c2e6485978f53ccdf17abf74dcdfed978b2af`.  
**SHA-256 JSON:** `e8a6ee919a6bfa41c5ea337c1901a4f0f9a5667adbb2b01ff0488ee3a6c256ca`, conferido com o manifesto interno.

Três testes sintéticos passaram. A CI baixou os seis artefatos fixos, verificou hashes, a identidade (K_{jh}=p(j\mid h)D_{jh}), as massas unitárias por holonomia e a reconciliação com AH.7.8/AH.7.18.

## Resultado global

### Holonomia H={1,4}

- CU-cohort-19 (multiplicidade 35): massa 2,1523%; divergência 3,937634 bits; contribuição total 0,084747746 bits.
- Singleton raiz 82674: massa 4,7995%; divergência 1,128837 bits; contribuição 0,054178450 bits.
- CU-cohort-22: massa 17,7641%; divergência 0,099976 bits; contribuição 0,017759869 bits.
- CU-cohort-20: massa 17,6299%; divergência 0,099990 bits; contribuição 0,017628166 bits.
- CU-cohort-17: massa 17,4952%; divergência 0,100032 bits; contribuição 0,017500829 bits.

Há classes de divergência muito alta (16,138212 bits), mas com massa minúscula (da ordem de (10^{-8})); por isso, sua contribuição total é pequena. Alta divergência, isoladamente, não implica alta contribuição.

### Holonomia H={2,3}

- CU-cohort-19: massa 2,1088%; divergência 3,843303 bits; contribuição 0,081049415 bits.
- Singleton raiz 82674: massa 4,7289%; divergência 1,079617 bits; contribuição 0,051054158 bits.
- CU-cohort-22: massa 17,7349%; divergência 0,105928 bits; contribuição 0,018786296 bits.
- CU-cohort-20: massa 17,5638%; divergência 0,105934 bits; contribuição 0,018606108 bits.
- CU-cohort-17: massa 17,3926%; divergência 0,105951 bits; contribuição 0,018427630 bits.

O ordenamento por contribuição total é determinado pelo produto massa × divergência, não por qualquer fator isolado.

## Caso diagnóstico — complemento de MI local nula

Na holonomia H={1,4}:
- CU-cohort-14, multiplicidade 45: concentra **99,9044% da massa bruta**, mas tem divergência de apenas 0,001380 bits e contribuição 0,001378621 bits.
- As outras nove classes dividem aproximadamente 0,0956% da massa, mas apresentam divergência de 10,030635 bits; em conjunto, contribuem cerca de 0,009589733 bits.

Assim, quase toda a massa está numa classe quase não divergente, enquanto uma fração muito pequena da massa carrega a maior parte da informação mútua do estrato. Para H={2,3}, CU-cohort-14 concentra 100% da massa, mas sua divergência é zero; todas as outras classes têm massa zero e divergência indefinida.

## Conclusão AH.7.19

A decomposição esclarece a diferença entre massa e intensidade:
1. Classes repetidas podem contribuir muito por sua massa total, mesmo com divergência moderada.
2. Classes com divergência muito alta podem contribuir pouco quando sua massa é quase nula.
3. No complemento de MI local nula, a maior parte da informação em H={1,4} vem de classes de massa extremamente pequena, não da classe que concentra quase todas as decomposições.
4. A contribuição correta permanece (p(j\mid h)D_{KL}); rankings de massa, divergência e produto são distintos.

A identidade recompõe exatamente a informação mútua condicional por holonomia e, após ponderação pela massa de cada holonomia, a contribuição total global. Trata-se de uma decomposição algébrica do censo finito, sem inferência IID, significância estatística, causalidade ou interpretação topológica.
