# Etapa 583-BE — segunda representação sobrejetiva em S5 e módulo de Fox

**Data:** 16/12/2026  
**Representação:** atribuição 15152 da enumeração da Etapa 583-F, validada novamente nesta execução.  
**CI:** [run 49695750104](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49695750104), sucesso.  
**Artefato:** `borromean-stage583be-second-s5-fox-module`, ID `16952328377`.  
**SHA-256 do ZIP:** `85c021ab8071bf7d90257a1ef878a0833d456d37c3e72d2d8f404ad21b081500`.

## Objetivo

A Etapa 583-BD testou um módulo de Fox sobre uma epimorfia específica (G\to S_5). A presente etapa repete o teste com outra representação sobrejetiva, para verificar se o resultado anterior dependia da escolha dos geradores em (S_5).

A nova representação corresponde à atribuição 15152 da enumeração anterior de homomorfismos. O código desta etapa não confia apenas no índice: recalcula as imagens dos três relatores, verifica que são a identidade e calcula o subgrupo gerado.

## Representação

Na convenção de permutações sobre ({0,1,2,3,4}), as imagens são:

[
m_1\mapsto(0,1,2,4,3),\quad
m_2\mapsto(0,2,1,3,4),\quad
m_3\mapsto(1,2,3,0,4).
]

Em notação cíclica com símbolos (1,ldots,5):

[
m_1\mapsto(4\ 5),\quad
m_2\mapsto(1\ 2),\quad
m_3\mapsto(1\ 2\ 3\ 4).
]

O verificador confirmou que os três relatores vão à identidade e que o subgrupo gerado tem ordem 120. Portanto, a representação é sobrejetiva em (S_5). Ela é distinta da atribuição utilizada na Etapa 583-BD.

## Módulo de Fox

Mantém-se a derivada de Fox à esquerda. Para cada um dos três relatores, foram construídas as 120 translações à esquerda no anel de grupo (mathbb F_p[S_5]). O módulo ambiente tem dimensão (3\cdot120=360), com 360 linhas geradoras antes da redução.

Foram testados os mesmos 612 candidatos reconstruídos a partir dos artefatos das Etapas 582 e 583-F, com três imagens de relatores por candidato, nos corpos (mathbb F_2,mathbb F_3,mathbb F_5,mathbb F_7,mathbb F_{11}).

## Resultados

| Corpo | Dimensão | Linhas | Posto | Separados | Não separados |
|---|---:|---:|---:|---:|---:|
| (mathbb F_2) | 360 | 360 | 155 | 0 | 612 |
| (mathbb F_3) | 360 | 360 | 156 | 0 | 612 |
| (mathbb F_5) | 360 | 360 | 156 | 0 | 612 |
| (mathbb F_7) | 360 | 360 | 156 | 0 | 612 |
| (mathbb F_{11}) | 360 | 360 | 156 | 0 | 612 |

Nenhum dos 612 candidatos foi separado pelo módulo de Fox nesta segunda representação. A diferença dos postos em relação à Etapa 583-BD (99/100) mostra que os módulos efetivamente mudaram; a conclusão de não separação, contudo, permaneceu.

## Auditoria e controles

O certificado confirma:

- três relatores da apresentação avaliados na representação;
- 1.836 imagens de relatores dos 612 candidatos avaliadas;
- 1.839 verificações da identidade fundamental de Fox;
- todos os relatores e todas as imagens candidatas pertencem ao núcleo da representação;
- ordem do subgrupo gerado igual a 120;
- concordância entre eliminação esparsa com pivôs crescentes, eliminação esparsa com pivôs decrescentes e eliminação densa independente;
- concordância das decisões de pertinência para todos os candidatos nos cinco corpos.

O artefato foi baixado da CI, o JSON interno foi validado por parser estrito e o SHA-256 do ZIP foi comparado com o digest publicado.

## Conclusão

A segunda epimorfia (G\to S_5) produz módulos de relações diferentes, com postos 155 e 156, mas ainda não separa nenhum dos 612 candidatos. Assim, o resultado da Etapa 583-BD não era apenas consequência do posto específico daquela primeira representação.

O resultado é limitado às duas representações (S_5) testadas e aos cinco corpos finitos. A sobrevivência ao módulo de Fox é inconclusiva: não demonstra que os candidatos pertençam ao fecho normal completo, nem que definam endomorfismos, preservem a periferia ou sejam geometricamente realizáveis.

## Reprodutibilidade

- Preparação dos candidatos: `scripts/borromean_stage583be_prepare_candidates.py`.
- Verificador: `scripts/borromean_stage583be_second_s5_fox_module.py`.
- Workflow: `.github/workflows/borromean-stage583be-second-s5-fox-module.yml`.
- CI: run 49695750104, sucesso.
- Artefato: ID 16952328377, digest ZIP informado no cabeçalho.

## Próxima direção

Duas representações sobrejetivas em (S_5) não separaram os candidatos. A próxima etapa deve evitar apenas mais uma substituição de geradores: comparar os núcleos das duas representações e estudar o produto das representações, cuja imagem pode ser um subgrupo próprio de (S_5\times S_5). Antes de qualquer módulo adicional, será preciso certificar a imagem conjunta e a dimensão do novo módulo, para determinar se ele realmente acrescenta informação.
