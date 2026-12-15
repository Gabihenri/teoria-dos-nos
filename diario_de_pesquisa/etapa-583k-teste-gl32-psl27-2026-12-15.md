# Etapa 583-K — teste do quociente GL(3,2) ≅ PSL(2,7)

**Data:** 15/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** [execução 49649673989](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49649673989), concluída com sucesso.  
**Artefato:** `borromean-stage583k-gl32-candidate-obstructions` (ID 16931272472).

## Objetivo

Testar os 612 candidatos que sobreviveram a todos os homomorfismos para (S_5) e (S_6) em um grupo simples de ordem 168 que não está contido em (S_6): (GL(3,2)\cong PSL(2,7)).

O grupo (GL(3,2)) atua fielmente nos sete vetores não nulos de (mathbb F_2^3), portanto possui uma representação fiel de grau 7. Isso fornece um quociente finito genuinamente novo em relação aos grupos de permutações de grau até 6.

## Enumeração por centralizadores

Os elementos foram construídos como matrizes (3\times3) invertíveis sobre (mathbb F_2), com composição matricial. Para imagens (a,b,c\in GL(3,2)), a primeira relação exige que (a) centralize
[
q_1=bc^{-1}b^{-1}c.
]
Para cada um dos (168^2=28.224) pares ordenados ((b,c)), o algoritmo percorreu o centralizador de (q_1) e testou as duas relações restantes.

Depois, os homomorfismos foram reduzidos por conjugação simultânea em (GL(3,2)). A identidade de qualquer palavra é preservada por essa conjugação, de modo que um representante por órbita basta para testar os candidatos.

## Resultado

| Quantidade | Resultado |
|---|---:|
| Elementos de (GL(3,2)) | 168 |
| Pares ((b,c)) examinados | 28.224 |
| Triplos que satisfazem a condição de centralizador | 291.144 |
| Homomorfismos válidos | 120.792 |
| Homomorfismos não abelianos | 115.416 |
| Homomorfismos abelianos | 5.376 |
| Órbitas por conjugação simultânea | 906 |
| Pares candidato–órbita testados | 554.472 |

**Nenhum dos 612 candidatos foi separado por (GL(3,2)).** Todos sobreviveram às 906 órbitas, cobrindo os 120.792 homomorfismos válidos.

A CI reconstituiu o grupo matricial, validou todos os representantes de órbita, conferiu os testemunhos (nenhum foi encontrado) e reavaliou as três imagens de relator de cada candidato em todas as órbitas.

## Interpretação e limites

Os 612 candidatos agora sobrevivem a todos os homomorfismos considerados em (S_5), (S_6) e (GL(3,2)\cong PSL(2,7)). Isso amplia a evidência de que os filtros por quocientes finitos pequenos não distinguem esses mapas.

A sobrevivência a esses quocientes não prova pertinência no fecho normal completo nem que os mapas induzam endomorfismos ou automorfismos do grupo de Borromeu. Também não estabelece preservação periférica ou realização por homeomorfismo.

## Reprodutibilidade

- Preparação: `scripts/borromean_stage583k_prepare_candidates.py`.
- Verificador C++: `scripts/borromean_stage583k_gl32_candidate_test.cpp`.
- Workflow: `.github/workflows/borromean-stage583k-gl32-candidate-test.yml`.
- Entradas: arquivo da Etapa 582, certificado dos 612 sobreviventes da Etapa 583-F e apresentação de Wirtinger da Etapa 329.
- CI: run `49649673989`, job `verify`, success.
- Certificado: `certificados/borromean_stage583k_gl32_candidate_obstructions.json`.

## Próximo passo

Testar (PSL(2,8)), grupo simples de ordem 504 e ação fiel de grau 9 na reta projetiva sobre (mathbb F_8). Sua ordem permite uma enumeração exata por centralizadores, sem a explosão combinatória de uma busca direta em (S_9).
