# Etapa 583-G — base compacta de obstruções em S5

**Data:** 15/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** [execução 49647832403](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49647832403), concluída com sucesso.  
**Artefato:** `borromean-stage583g-minimal-s5-obstruction-basis` (ID 16931292499).

## Motivação

A Etapa 583-F enumerou exaustivamente os 1.728.000 triplos de permutações de (S_5), encontrou 68.880 homomorfismos válidos e separou 72 dos 684 candidatos que haviam sobrevivido aos testes em (S_4).

A inspeção dos testemunhos da Etapa 583-F mostrou que os 72 registros usam apenas três atribuições de imagens dos geradores. A Etapa 583-G verifica essa redução e publica uma representação compacta da família de testemunhos.

## As três representações

As atribuições são dadas por imagens em notação de uma linha, isto é, cada lista descreve a permutação de (0,1,2,3,4):

| Índice da atribuição | Imagem de (m_1) | Imagem de (m_2) | Imagem de (m_3) | Testemunhos |
|---:|---|---|---|---:|
| 14560 | [0,1,2,4,3] | [0,1,2,4,3] | [1,3,4,0,2] | 48 |
| 15152 | [0,1,2,4,3] | [0,2,1,3,4] | [1,2,3,0,4] | 12 |
| 15158 | [0,1,2,4,3] | [0,2,1,3,4] | [1,3,2,0,4] | 12 |

As três atribuições foram reconstruídas pela ordem lexicográfica das 120 permutações de cinco elementos. O verificador confirmou, para cada uma:
- os três relatores da apresentação original são enviados à identidade;
- as imagens dos geradores não comutam todas entre si, portanto a representação é não abeliana;
- a atribuição é um homomorfismo válido do grupo apresentado em (S_5).

## Conciliação dos testemunhos

Os 72 registros do certificado 583-F foram conciliados:
- somente os três índices acima aparecem;
- 48 registros usam a atribuição 14560, 12 usam 15152 e 12 usam 15158;
- os 72 candidatos são distintos;
- a distribuição por padrão de sinais permanece 24, 24 e 24;
- todos os testemunhos dizem respeito a (R_1).

A verificação de CI da Etapa 583-F (run `49646800907`) já havia reconstruído as palavras candidatas, validado cada representação e recalculado as 72 imagens não triviais. A Etapa 583-G não repete a enumeração de (S_5) nem a avaliação de todas as palavras candidatas: ela verifica as três representações e compacta os testemunhos certificados na etapa anterior.

## Resultado

A família de 72 obstruções pode ser apresentada por apenas **três representações não abelianas de (S_5)**, com multiplicidades 48, 12 e 12. O conjunto de candidatos separados permanece exatamente o certificado pela Etapa 583-F.

Os 612 candidatos que não foram separados por nenhum homomorfismo para (S_5) continuam sem classificação. A sobrevivência a todos esses quocientes não demonstra que um candidato preserve o fecho normal completo ou induza um endomorfismo do grupo.

## Reprodutibilidade

- Verificador: `scripts/borromean_stage583g_minimal_s5_obstruction_basis.py`.
- Workflow: `.github/workflows/borromean-stage583g-minimal-s5-obstruction-basis.yml`.
- Certificado de entrada: artefato S5 da Etapa 583-F, run `49646800907`.
- CI: run `49647832403`, job `verify`, success.
- Certificado: `certificados/borromean_stage583g_minimal_s5_obstruction_basis.json`.

## Limites e próximo passo

Esta etapa comprime e audita a base de testemunhos já produzida; não substitui a enumeração exaustiva da Etapa 583-F. Os 612 candidatos restantes exigem novos quocientes finitos ou certificados de pertinência no fecho normal.

O próximo avanço deve estudar quocientes de grau 6 com uma estimativa de custo antes de qualquer enumeração integral. Uma enumeração direta de todos os (720^3) triplos de imagens em (S_6) deve ser evitada até que a filtragem por relator e a estratégia de execução sejam dimensionadas.
