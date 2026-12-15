# Etapa 583-S — módulo de Fox na cobertura abeliana (C_4^3)

**Data:** 15/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** [execução 49652897952](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49652897952), concluída com sucesso.  
**Artefato:** `borromean-stage583s-c4-cubed-fox-module` (ID 16932723428).

## Objetivo

Estender o teste da Etapa 583-Q de (mathbb F_2[(C_2)^3]) para a cobertura abeliana de expoente quatro:
[
mathbb F_2[(C_4)^3].
]
A álgebra de grupo tem dimensão 64; como há três componentes de derivadas de Fox, o espaço vetorial usado no teste tem dimensão 192.

Essa cobertura retém informação de ordem quatro que é perdida ao projetar diretamente para ((C_2)^3).

## Método

- Construção das três derivadas de Fox abelianizadas com prefixos em ((mathbb Z/4mathbb Z)^3).
- Geração das 192 translações das três linhas de relatores por elementos de (C_4^3).
- Redução exata sobre (mathbb F_2), usando vetores de bits.
- Verificação independente do posto e da pertinência por uma segunda eliminação densa sobre (mathbb F_2).
- Teste das três imagens de relatores dos 612 candidatos.

## Resultados

| Quantidade | Resultado |
|---|---:|
| Ordem do grupo de cobertura (C_4^3) | 64 |
| Dimensão do espaço vetorial | 192 |
| Posto do módulo de relações | 81 |
| Translações de linhas geradas | 192 |
| Candidatos | 612 |
| Verificações candidato–relator | 1.836 |
| Candidatos separados | **0** |
| Candidatos sem obstrução neste módulo | **612** |

As duas eliminações independentes concordaram no posto e em todas as verificações de pertinência.

## Interpretação e limites

Nenhum dos 612 candidatos é separado pelo módulo de Fox sobre (mathbb F_2[(C_4)^3]). Isso amplia a evidência algébrica da Etapa 583-Q, pois o teste agora inclui uma cobertura abeliana de expoente quatro.

A sobrevivência continua sendo apenas uma condição necessária satisfeita. Não prova pertinência no fecho normal completo, descida ao grupo apresentado, preservação periférica ou realização geométrica.

## Reprodutibilidade

- Preparação: `scripts/borromean_stage583s_prepare_candidates.py`.
- Verificador: `scripts/borromean_stage583s_c4_cubed_fox_module.py`.
- Workflow: `.github/workflows/borromean-stage583s-c4-cubed-fox-module.yml`.
- CI: run `49652897952`, job `verify`, success.
- Certificado: `certificados/borromean_stage583s_c4_cubed_fox_module.json`.

## Observação de execução

A primeira versão da validação exigia igualdade literal entre as linhas das duas bases em forma escalonada. Essa exigência era excessiva: bases distintas podem gerar o mesmo espaço. A auditoria foi corrigida para comparar posto e pertinência de cada vetor; a execução corrigida passou integralmente.

## Próximo passo

Investigar (C_8^3) sobre (mathbb F_2) com eliminação esparsa e medir o crescimento de densidade antes de comprometer uma execução maior. O certificado de (C_4^3) fica como controle de regressão.
