# Etapa 583-Q — módulo de Fox em coberturas abelianas finitas

**Data:** 15/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** [execução 49651866606](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49651866606), concluída com sucesso.  
**Artefato:** `borromean-stage583q-fox-module-obstructions` (ID 16932960744).

## Objetivo

Fortalecer a condição da Etapa 583-P. Em vez de avaliar a matriz de Fox apenas em caracteres escalares, projetamos o anel de grupo da abelianização para as álgebras finitas
[
mathbb F_p[(C_p)^3]
\cong
mathbb F_p[u_1,u_2,u_3]/(u_1^p,u_2^p,u_3^p),
]
com (u_i=t_i-1).

Essas álgebras preservam informação nilpotente que não aparece em especializações apenas por escalares.

## Critério de obstrução

Se uma palavra (w) pertence ao fecho normal dos relatores, seu vetor de derivadas de Fox abelianizadas pertence ao módulo gerado pelas linhas da matriz de Fox, com coeficientes no anel de grupo da abelianização.

Após projetar para (mathbb F_p[(C_p)^3]), o vetor precisa pertencer ao espaço vetorial gerado por todas as translações das três linhas da matriz de Fox. Se não pertencer, há uma obstrução rigorosa à pertinência no fecho normal completo.

## Resultados

Foram testados os três corpos primos (p=2,3,5):

| (p) | Dimensão do módulo vetorial | Posto do módulo de relações |
|---:|---:|---:|
| 2 | 24 | 5 |
| 3 | 81 | 28 |
| 5 | 375 | 176 |

Cada um dos 612 candidatos teve suas três imagens de relatores testadas nos três módulos:
- 612 mapas;
- 1.836 imagens de relatores por corpo;
- **5.508 verificações candidato–relator**;
- zero obstruções.

A validação independente reconstruiu os módulos, os espaços de relações e confirmou a partição completa dos candidatos.

## Interpretação e limites

Todos os 612 candidatos satisfazem as condições necessárias nos módulos de Fox sobre (mathbb F_p[(C_p)^3]), para (p=2,3,5). Isso é mais forte do que passar apenas por caracteres escalares, mas ainda não é uma prova de pertinência no fecho normal completo.

A etapa não estabelece endomorfismos, automorfismos, preservação periférica ou realização geométrica.

## Reprodutibilidade

- Preparação: `scripts/borromean_stage583q_prepare_candidates.py`.
- Verificador C++: `scripts/borromean_stage583q_fox_module_test.cpp`.
- Workflow: `.github/workflows/borromean-stage583q-fox-module-test.yml`.
- CI: run `49651866606`, job `verify`, success.
- Certificado: `certificados/borromean_stage583q_fox_module_obstructions.json`.

## Próximo passo

Aumentar o poder do teste de módulo com (p=7) ou com coberturas finitas não abelianas. A prioridade deve ser uma implementação esparsa ou uma redução algébrica que evite matrizes densas de dimensão (3p^3), preservando certificados verificáveis.
