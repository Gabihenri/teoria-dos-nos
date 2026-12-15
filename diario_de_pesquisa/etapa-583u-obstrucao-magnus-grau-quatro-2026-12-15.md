# Etapa 583-U — obstrução de Magnus de grau quatro

**Data:** 15/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** [execução 49655142424](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49655142424), concluída com sucesso.  
**Artefato:** `borromean-stage583u-magnus-degree4-obstruction` (ID 16933948905).

## Objetivo

Construir um filtro algébrico independente para os mapas da família
[
m_ilongmapsto w_i,m_{i+1}^{arepsilon_i},w_i^{-1},
]
usando expansões não comutativas de Magnus até grau quatro.

**Precisão terminológica:** o cálculo usa o quociente nilpotente
[
F_3/(gamma_5(F_3),N),
]
onde (N) é o fecho normal dos três relatores. Portanto, a classe nilpotente é no máximo quatro. Os relatores começam em grau três; por isso, a informação relevante aparece nos graus três e quatro.

## Critério necessário

Escreva a expansão de Magnus de cada relator como
[
R_j=1+r_{j,3}+r_{j,4}+O(5).
]
Até grau quatro, conjugados de relatores têm dados lineares gerados por
[
(r_{j,3},r_{j,4})
quad	ext{e}quad
(0,[X_k,r_{j,3}]),
]
para (j,kin{1,2,3}).

Assim, se uma palavra pertence ao fecho normal completo dos relatores, seu vetor de graus 3 e 4 deve pertencer ao espaço linear gerado por esses vetores, depois de redução módulo qualquer primo. A não pertinência em um desses espaços é uma obstrução válida. A pertinência é apenas uma condição necessária, nunca uma prova de pertencimento ao fecho normal.

O espaço coordenado tem dimensão (3^3+3^4=108). O posto do módulo de relações foi 8 em cada um dos quatro corpos usados.

## Resultados

Foram testados os 3.626 automorfismos livres certificados na Etapa 583-A.

| Padrão de sinais | Automorfismos | Obstruídos | Sobreviventes |
|---|---:|---:|---:|
| ((+,-,-)) | 1.184 | 986 | 198 |
| ((-,+,-)) | 1.258 | 1.060 | 198 |
| ((-,-,+)) | 1.184 | 986 | 198 |
| **Total** | **3.626** | **3.032** | **594** |

O teste foi executado sobre (mathbb F_5,mathbb F_7,mathbb F_{11}) e (mathbb F_{101}). Os quatro corpos produziram exatamente o mesmo conjunto de 594 automorfismos sobreviventes.

## Reconciliação independente com a Etapa 583-F

O conjunto de 594 automorfismos que passa pelo filtro de Magnus coincide exatamente, por índices de candidatos, com a parte automórfica dos 612 sobreviventes do teste exaustivo em (S_5).

Também foram testados os 612 sobreviventes da Etapa 583-F — incluindo os 18 endomorfismos não sobrejetivos de (F_3) — nos quatro corpos. Todas as 1.836 imagens de relatores passaram em cada corpo, totalizando 7.344 verificações candidato–relator.

Isso mostra que o novo filtro reproduz, de modo independente, a mesma fronteira entre os 3.626 automorfismos examinados: os 594 que já aparecem entre os sobreviventes de (S_5) passam; os outros 3.032 são separados pela condição nilpotente de grau quatro.

## Auditoria de implementação

A primeira execução detectou um erro no eliminador linear: a iteração usava coeficientes antigos depois de cada operação de pivô. O código foi corrigido para reler a coordenada atualizada em cada coluna. A execução CI posterior refez os cálculos integralmente, confirmou posto 8 nos quatro corpos e concluiu com sucesso.

## Limites

- O teste é uma obstrução necessária no quociente nilpotente de classe no máximo quatro.
- Os 594 automorfismos sobreviventes não estão provados como automorfismos do grupo de Borromeu.
- Os 18 endomorfismos não sobrejetivos continuam relevantes: um endomorfismo de (F_3) pode, em princípio, induzir um automorfismo no quociente.
- Nenhum resultado de preservação periférica, homeomorfismo, isotopia ou realização geométrica é obtido nesta etapa.

## Reprodutibilidade

- Verificador: `scripts/borromean_stage583u_magnus_degree4.py`.
- Workflow: `.github/workflows/borromean-stage583u-magnus-degree4.yml`.
- Entradas: artefatos das Etapas 582, 583-A e 583-F; apresentação de Wirtinger da Etapa 329.
- CI: run `49655142424`, job `verify`, success.
- Certificado: `certificados/borromean_stage583u_magnus_degree4_obstruction.json`.

## Próximo passo

Estender a expansão a grau cinco, gerando o módulo de conjugação completo até esse grau (incluindo conjugadores de comprimento dois), e testar se os 612 sobreviventes atuais sofrem alguma nova obstrução. O gerador do módulo deve ser derivado de conjugação efetiva, não de uma lista incompleta de comutadores.
