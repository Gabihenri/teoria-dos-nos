# Etapa 583-T — módulo de Fox na cobertura abeliana (C_8^3)

**Data:** 15/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** [execução 49653235883](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49653235883), concluída com sucesso.  
**Artefato:** `borromean-stage583t-c8-cubed-fox-module` (ID 16932548738).

## Objetivo

Dar continuidade à sequência de módulos de Fox em coberturas abelianas finitas, substituindo (C_4^3) por (C_8^3):
[
mathbb F_2[(C_8)^3].
]
A álgebra de grupo tem dimensão 512; com três componentes de derivadas, o espaço vetorial considerado tem dimensão 1.536.

## Método

- Construção exata das derivadas de Fox abelianizadas com expoentes em ((mathbb Z/8mathbb Z)^3).
- Geração de todas as 1.536 translações dos três vetores de relatores.
- Eliminação sobre (mathbb F_2) por vetores inteiros de bits.
- Segunda eliminação independente com ordem de pivôs oposta.
- Comparação do posto e da pertinência de cada imagem candidata nas duas bases.
- Teste dos 612 candidatos, verificando as imagens dos três relatores.

## Resultados

| Quantidade | Resultado |
|---|---:|
| Grupo de cobertura | (C_8^3) |
| Ordem do grupo | 512 |
| Dimensão do espaço vetorial | 1.536 |
| Posto do módulo de relações | 833 |
| Translações de linhas geradas | 1.536 |
| Candidatos | 612 |
| Verificações candidato–relator | 1.836 |
| Candidatos separados | **0** |
| Candidatos sem obstrução neste módulo | **612** |

As duas eliminações exatas, com ordens de pivôs opostas, concordaram no posto e em todas as verificações de pertinência.

## Comparação com as coberturas anteriores

| Cobertura | Dimensão | Posto | Separados |
|---|---:|---:|---:|
| ((C_2)^3), sobre (mathbb F_2) | 24 | 5 | 0 |
| ((C_3)^3), sobre (mathbb F_3) | 81 | 28 | 0 |
| ((C_5)^3), sobre (mathbb F_5) | 375 | 176 | 0 |
| (C_4^3), sobre (mathbb F_2) | 192 | 81 | 0 |
| (C_8^3), sobre (mathbb F_2) | 1.536 | 833 | 0 |

Os postos provêm de álgebras de grupo diferentes e não devem ser comparados como se fossem medidas normalizadas de uma mesma quantidade.

## Interpretação e limites

A cobertura (C_8^3) não separou nenhum dos 612 candidatos pelo critério necessário de Fox. Isso aumenta a dimensão do teste, mas não prova que os candidatos pertençam ao fecho normal completo dos relatores.

A sobrevivência não implica descida ao grupo apresentado, preservação periférica ou realização geométrica. Também não exclui que uma cobertura não abeliana ou um invariante de ordem superior detecte obstruções.

## Reprodutibilidade

- Preparação: `scripts/borromean_stage583t_prepare_candidates.py`.
- Verificador: `scripts/borromean_stage583t_c8_cubed_fox_module.py`.
- Workflow: `.github/workflows/borromean-stage583t-c8-cubed-fox-module.yml`.
- CI: run `49653235883`, job `verify`, success.
- Certificado: `certificados/borromean_stage583t_c8_cubed_fox_module.json`.

## Próxima etapa

A próxima investigação deve evitar apenas aumentar o expoente indefinidamente. Uma direção mais informativa é testar módulos de Fox em coberturas não abelianas ou estudar a ação periférica dos 594 automorfismos de (F_3) ainda presentes no conjunto de candidatos.
