# Etapa 583-CZ.3-AH.7.452 — igualdade dos multiconjuntos de valores residuais nos emparelhamentos

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Motivação

A AH.451 homologou a igualdade de quatro indicadores agregados em cada uma das 16 correspondências da bijeção AH.450. Esses indicadores não determinam, por si sós, os valores numéricos dos resíduos nem sua associação conjunta entre canais. A AH.452 testa uma propriedade estritamente mais forte.

## Pergunta

Para cada correspondência AH.450, os dois pares emparelhados possuem exatamente o mesmo multiconjunto de vetores inteiros
`(mst_cost_interaction, secondary_interaction)`, contando multiplicidades e ignorando apenas a ordem dos cenários?

## Método

- Reutilizar os registros exatos AH.429, sem recalcular nem modificar resíduos.
- Reunir, para cada par de arestas, os vetores conjuntos dos resíduos primário e secundário.
- Emparelhar os pares pela aresta companheira comum da bijeção AH.450.
- Comparar os multiconjuntos de vetores, preservando multiplicidades.
- Verificar as 16 correspondências e a exposição de cenários de cada lado.
- Testar a função de comparação com dados sintéticos, incluindo caso com marginais compatíveis mas distribuição conjunta diferente.

Arquivos:
- Verificador: `scripts/verify_stage583cz3ah7_452_exact_residual_value_pairing.py`
- Testes: `scripts/tests/test_stage583cz3ah7_452_exact_residual_value_pairing.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-452.yml`

## Limites

A igualdade de multiconjuntos, se confirmada, será válida apenas para os registros finitos AH.429 e as duas árvores primárias usadas na AH.450. Não será interpretada como causalidade, invariância topológica, equivalência de trajetórias ou propriedade universal. A comparação ignora a ordem interna dos cenários; não afirma uma correspondência cenário a cenário.

## Resultado verificado

CI final: [50096188597](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50096188597), commit `057c6fa68e2925d8d380cb902bb59402ce7f9bbe` — cálculo integral aprovado e quatro testes unitários aprovados.

Conservação global:
- 153 pares;
- 578 cenários válidos;
- 16 correspondências AH.450 comparadas;
- exposição de cenários verificada em ambos os lados de cada correspondência.

Resultado da comparação exata dos multiconjuntos:
- **15/16 iguais**;
- **1/16 diferente**;
- a única divergência ocorre para a aresta companheira **(1,3)**.

Para esse emparelhamento:
- lado da aresta (0,1): `[(0,-6),(0,0),(0,0),(0,2)]`;
- lado da aresta (2,3): `[(0,0),(0,0),(0,2),(0,2)]`.

Os dois lados têm a mesma exposição de quatro cenários e o mesmo multiconjunto marginal do primeiro componente (quatro zeros), mas diferem no multiconjunto conjunto; também diferem no marginal do segundo componente. Portanto, este caso não é um exemplo de marginais de ambos os canais iguais com associação conjunta diferente.

Nos outros 15 emparelhamentos, os multiconjuntos conjuntos coincidem exatamente, incluindo multiplicidades. A comparação ignora apenas a ordem dos cenários, não estabelece uma bijeção cenário a cenário.

## Interpretação e limites

A AH.452 mostra uma regularidade forte, mas não total, neste censo finito: 15 correspondências preservam a distribuição conjunta exata dos dois resíduos; uma correspondência a quebra. A exceção impede afirmar invariância uniforme mesmo dentro das 16 correspondências examinadas.

O resultado está condicionado aos registros AH.429, à bijeção AH.450 e às duas árvores primárias examinadas. Não demonstra invariância topológica, causalidade, equivalência de trajetórias, nem propriedade universal para outros grafos ou árvores.

## Homologação computacional

- CI [50096188597](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50096188597): sucesso; cálculo principal e quatro testes unitários aprovados.
- Commit: `057c6fa68e2925d8d380cb902bb59402ce7f9bbe`.
- A CI anterior `50096032906` falhou em uma asserção de teste; a fixture/expectativa foi corrigida antes da CI final.
- **Status: homologada computacionalmente**, restrita ao cálculo e aos testes descritos.
