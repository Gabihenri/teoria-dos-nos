# Etapa 331 — Realização geométrica por rigidez de Mostow–Prasad — 15/12/2026

## Objetivo

Determinar se os três isomorfismos periféricos algébricos das Etapas 329–330 são apenas isomorfismos abstratos ou se admitem realização geométrica entre o modelo da triangulação ideal e o complemento diagramático dos Borromeanos.

## Hipóteses geométricas

O complexo de oito tetraedros foi identificado na Etapa 228, seguindo Ibarra–Mathews–Purcell, §2.1 e Tabela 2.2, como uma triangulação ideal do exterior Borromeano.

O complemento dos Borromeanos admite uma decomposição em dois octaedros ideais e uma estrutura hiperbólica completa de volume finito. Hui–Purcell, Lema 2.3 e Teorema 2.5, descrevem a decomposição e a estrutura completa. Portanto, os dois modelos topológicos considerados são interiores de 3-variedades hiperbólicas completas de volume finito.

## Entrada algébrica

A Etapa 329 construiu um isomorfismo explícito entre as apresentações fundamentais, com transporte periférico. A Etapa 330 construiu os três isomorfismos cíclicos:

[
(\mu_s,\lambda_s)\longmapsto
(m_i,\lambda_i^{-1}),\qquad i=1,2,3.
]

A Etapa 327 mostrou que cada marcação tem grau de fronteira \(+1\) nas convenções de orientação utilizadas.

## Aplicação do teorema

Usamos o teorema de rigidez de Mostow–Prasad: para variedades hiperbólicas completas de volume finito em dimensão 3, todo isomorfismo entre os grupos fundamentais é induzido, até conjugação de ponto-base, por uma única isometria. Uma formulação do teorema aparece em *3-Manifold Groups*, Teorema 1.10; Hui–Purcell confirma a estrutura hiperbólica completa do complemento Borromeano.

Como as três isomorfias fundamentais e suas marcações periféricas foram verificadas, o teorema garante três realizações geométricas por isometrias. A marcação periférica identifica o destino de cada cúspide:

[
\begin{aligned}
T_1 &: (\mu_s,\lambda_s)\mapsto(m_1,\lambda_1^{-1}),\\
T_2 &: (\mu_s,\lambda_s)\mapsto(m_2,\lambda_2^{-1}),\\
T_3 &: (\mu_s,\lambda_s)\mapsto(m_3,\lambda_3^{-1}).
\end{aligned}
]

Cada isometria é única na classe de automorfismo externo correspondente. Como o grau periférico é \(+1\), as três realizações são compatíveis com a orientação ambiente escolhida.

A CI [49486379088](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49486379088) concluiu com sucesso.

Certificado: `certificados/borromean_stage331_mostow_prasad_realization.json`.
Verificador: `scripts/borromean_stage331_mostow_prasad_realization.py`.

## Conclusão

**A existência de uma realização geométrica das três marcações periféricas está demonstrada pelo teorema de Mostow–Prasad.** Não é mais correto dizer que a correspondência está apenas no nível algébrico: cada isomorfismo é induzido por uma isometria do complemento hiperbólico.

Isso fornece existência e unicidade na classe externa, mas não uma fórmula explícita da isometria em coordenadas.

## Limites remanescentes

1. Não calculamos as coordenadas ou a fórmula ponto a ponto de nenhuma das três isometrias.
2. O teorema determina a isometria até a conjugação associada ao caminho entre pontos-base; não construímos explicitamente esse caminho (*whisker*).
3. As três componentes são equivalentes pela simetria cíclica; não há uma componente intrinsecamente privilegiada pela triangulação.
4. A conclusão depende da identificação publicada da triangulação de oito tetraedros com o exterior Borromeano e da estrutura hiperbólica completa de volume finito.

## Próxima etapa

Etapa 332: procurar uma realização combinatória explícita das isometrias, por uma simetria do modelo de dois octaedros ideais ou por uma sequência certificada de movimentos de Pachner entre triangulações. O objetivo é substituir a garantia abstrata de existência por um representante geométrico/combinatório verificável.
