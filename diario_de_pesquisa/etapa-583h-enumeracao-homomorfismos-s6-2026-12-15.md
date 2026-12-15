# Etapa 583-H — enumeração exaustiva de homomorfismos para S6

**Data:** 15/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** [execução 49648191105](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49648191105), concluída com sucesso.  
**Artefato:** `borromean-stage583h-s6-homomorphism-enumeration` (ID 16930587240).

## Objetivo

Preparar um novo filtro de quociente finito para os 612 candidatos que não foram separados por nenhum homomorfismo para (S_5). A Etapa 583-H enumera todos os homomorfismos da apresentação de Borromeu para (S_6), sem ainda testar os mapas candidatos.

## Redução exata por centralizadores

Sejam (a,b,c\in S_6) as imagens de (m_1,m_2,m_3). Os relatores da apresentação podem ser escritos como:
[
R_1=q_1 a q_1^{-1}a^{-1},quad q_1=bc^{-1}b^{-1}c,
]
[
R_2=q_2 b q_2^{-1}b^{-1},quad q_2=ca^{-1}c^{-1}a,
]
[
R_3=q_3 c q_3^{-1}c^{-1},quad q_3=ab^{-1}a^{-1}b.
]

Logo, para cada par ordenado ((b,c)), a primeira relação exige (a\in C_{S_6}(q_1)). O algoritmo percorre os (720^2=518.400) pares ((b,c)), enumera integralmente o centralizador correspondente e testa as duas relações restantes. Isso é exaustivo: nenhum triplo que satisfaça (R_1) fica fora do centralizador enumerado.

## Resultado certificado

- Permutações em (S_6): 720.
- Pares ordenados ((b,c)) examinados: 518.400.
- Triplos que satisfazem a condição de centralizador de (R_1): 11.319.120.
- Homomorfismos válidos: **2.697.840**.
- Homomorfismos não abelianos: **2.631.600**.
- Homomorfismos abelianos: **66.240**.

A CI validou independentemente todos os 2.697.840 triplos listados, avaliando os três relatores com uma segunda implementação em Python. Também conferiu a unicidade dos triplos, a indexação lexicográfica das permutações e a classificação abeliana/não abeliana.

## Interpretação e limites

A família de representações em (S_6) é muito maior do que a de (S_5). A etapa ainda não afirma quantos dos 612 candidatos serão separados por (S_6); isso exige avaliar as imagens dos relatores de cada candidato nessas representações.

Não ser separado por todos os homomorfismos para (S_6) tampouco provaria pertinência no fecho normal completo. Nenhuma conclusão sobre automorfismos gerais, transporte periférico ou realização geométrica é estabelecida aqui.

## Reprodutibilidade

- Verificador C++: `scripts/borromean_stage583h_s6_homomorphism_enumeration.cpp`.
- Workflow: `.github/workflows/borromean-stage583h-s6-homomorphism-enumeration.yml`.
- CI: run `49648191105`, job `verify`, success.
- Certificado: `certificados/borromean_stage583h_s6_homomorphism_enumeration.json`.

## Próximo passo

Reduzir os 2.697.840 homomorfismos por conjugação simultânea em (S_6). Como a identidade de uma palavra é preservada por conjugação simultânea, basta um representante por órbita para testar se uma imagem de relator é trivial em todas as representações. Essa redução deverá tornar o teste dos 612 candidatos mais econômico.
