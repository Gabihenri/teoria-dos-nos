# Etapa 583-J — teste dos 612 candidatos em S6

**Data:** 15/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** [execução 49649107895](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49649107895), concluída com sucesso.  
**Artefato:** `borromean-stage583j-s6-candidate-obstructions` (ID 16931399010).

## Objetivo

Testar os 612 candidatos que sobreviveram a todos os homomorfismos para (S_5), agora contra todos os homomorfismos válidos para (S_6), usando a redução exata por conjugação simultânea da Etapa 583-I.

## Método

Para cada candidato, foram reconstruídas as imagens dos três relatores a partir dos conjugadores de geradores da Etapa 582 e do padrão de sinais correspondente. Cada imagem foi avaliada nos 5.698 representantes de órbita de homomorfismos (G\to S_6).

Como a identidade de uma palavra é invariante sob conjugação simultânea, esse procedimento cobre os 2.697.840 homomorfismos válidos da Etapa 583-H.

Foram examinados exatamente
[
612\times 5.698=3.487.176
]
pares candidato–órbita. Para cada candidato, as três imagens de relatores foram testadas em todas as órbitas; qualquer imagem não identidade teria produzido um testemunho separador.

## Resultado

**Nenhum dos 612 candidatos foi separado por (S_6).**

| Padrão de sinais | Candidatos | Separados por S6 | Sem obstrução em S6 |
|---|---:|---:|---:|
| ((+,-,-)) | 204 | 0 | 204 |
| ((-,+,-)) | 204 | 0 | 204 |
| ((-,-,+)) | 204 | 0 | 204 |
| **Total** | **612** | **0** | **612** |

A CI verificou a partição completa e reavaliou independentemente todas as imagens dos três relatores dos 612 candidatos em todos os 5.698 representantes. Nenhuma imagem foi diferente da identidade.

## Relação com a auditoria de Stallings

A conciliação com a Etapa 583-A mostra que, entre os 612 sobreviventes de (S_5) e (S_6):
- 594 são automorfismos certificados do grupo livre (F_3);
- 18 são endomorfismos não sobrejetivos de (F_3), seis em cada padrão de sinais.

Os 72 candidatos eliminados por (S_5) correspondem exatamente a 24 dos 30 mapas não sobrejetivos em cada padrão. Nenhum dos 594 automorfismos de (F_3) foi separado por (S_5); os 594 também sobrevivem a (S_6).

Essa correlação é uma interseção de certificados finitos e de Stallings, não uma prova de que os 594 automorfismos preservam o fecho normal completo.

## Interpretação e limites

Os 612 candidatos são indistinguíveis do ponto de vista das representações consideradas em (S_5) e (S_6). Isso não prova que suas imagens dos relatores pertençam ao fecho normal completo, nem que induzam endomorfismos do grupo de Borromeu.

O resultado sugere que o próximo filtro deve usar grupos finitos que não estejam contidos em (S_6), ou avançar para certificados algébricos explícitos de pertinência no fecho normal. Uma busca direta em (S_7) seria excessivamente grande; convém testar primeiro grupos de ordem moderada com ação fiel de grau 7.

## Reprodutibilidade

- Preparação dos candidatos: `scripts/borromean_stage583j_prepare_candidates.py`.
- Verificador C++: `scripts/borromean_stage583j_s6_candidate_test.cpp`.
- Workflow: `.github/workflows/borromean-stage583j-s6-candidate-test.yml`.
- Entradas: artefatos das Etapas 582, 583-F e 583-I.
- CI: run `49649107895`, job `verify`, success.
- Certificado: `certificados/borromean_stage583j_s6_candidate_obstructions.json`.

## Próximo passo

Testar o grupo simples (GL(3,2)\cong PSL(2,7)), de ordem 168 e ação fiel em sete pontos. Esse grupo não é subgrupo de (S_6), e sua ordem permite uma enumeração exata por centralizadores, seguida de redução por conjugação simultânea.
