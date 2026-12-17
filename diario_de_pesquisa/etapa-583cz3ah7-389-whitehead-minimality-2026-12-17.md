# Etapa 583-CZ.3-AH.7.389 — minimalidade de Whitehead dos relatores de gênero 3

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Pergunta

Os dois relatores de AH.7.387, que AH.7.388 identificou como esquemas poligonais de gênero 3, podem ser simplificados por uma única automorfia de Whitehead de tipo II? A auditoria testa minimalidade de comprimento em cada órbita de `Aut(F_6)`.

## Método

O verificador `scripts/verify_stage583cz3ah7_389_whitehead_minimality.py` implementa:
- redução livre e redução cíclica de palavras;
- automorfismos de Whitehead de tipo II, com multiplicador (a) e subconjunto (A) contendo (a) e excluindo (a^{-1});
- enumeração de todos os multiplicadores e subconjuntos admissíveis para posto 6;
- cálculo do menor comprimento cíclico obtido por uma única dessas operações.

Para posto 6, são examinadas (12\cdot2^{10}=12.288) operações de tipo II por palavra.

Pelo teorema de Whitehead, se uma palavra cíclica não é de comprimento mínimo em sua órbita por automorfismos do grupo livre, existe uma automorfia de Whitehead que diminui seu comprimento. Assim, a ausência de qualquer movimento decrescente certifica a minimalidade de cada palavra em sua própria órbita.

## Resultado esperado e critério de validação

Os dois relatores de AH.7.387 têm posto 6 e comprimento cíclico 12. O verificador exige:
1. 12.288 movimentos enumerados para cada relator;
2. zero movimentos com comprimento inferior a 12;
3. redução cíclica consistente;
4. validação das condições do subconjunto de Whitehead.

## Interpretação lógica

Se a enumeração for aprovada, cada relator é mínimo em sua própria órbita de (operatorname{Aut}(F_6)). Isso não demonstra que as duas palavras pertencem à mesma órbita. Como ambas representam grupos de superfície de gênero 3 (AH.7.388), a isomorfia dos grupos já decorre da classificação topológica; aqui buscamos um certificado explícito de mudança de geradores.

**Não alegado:** a minimalidade separada não é equivalência entre apresentações, não fornece automorfismo entre as palavras e não resolve o problema geral de equivalência de apresentações.

## Arquivos

- `scripts/verify_stage583cz3ah7_389_whitehead_minimality.py`
- `scripts/tests/test_stage583cz3ah7_389_whitehead_minimality.py`
- `.github/workflows/verify-stage583cz3ah7-389.yml`

## Estado epistemológico

**Computacional:** enumeração finita e exata das automorfias de Whitehead de tipo II, condicionada à correção da implementação e dos testes.

**Teórico:** a passagem de ausência de movimentos decrescentes para minimalidade usa o teorema de Whitehead.

**Aberto:** verificar se as duas palavras mínimas se relacionam por automorfismos de Whitehead de comprimento preservado e produzir uma sequência explícita de Nielsen/Whitehead. A busca de órbita pode ser grande; não se deve declarar equivalência por simples igualdade de comprimento ou de invariantes.


## Resultado executado

A CI [50056304590](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50056304590) foi concluída com sucesso. Para cada relator, foram enumerados 12.288 automorfismos de Whitehead de tipo II; o menor comprimento cíclico obtido foi 12 e não houve movimento decrescente. Os dois relatores são, portanto, mínimos em suas respectivas órbitas de \(\operatorname{Aut}(F_6)\), pelo critério de Whitehead.

Cinco testes automatizados passaram. A primeira execução revelou dois defeitos de implementação (cobertura do alfabeto quando o subconjunto omitia a letra de maior índice e quebra de linha literal introduzida na correção); ambos foram corrigidos e a execução final ficou verde.

**Limite mantido:** os dois relatores serem mínimos não prova que pertencem à mesma órbita. A busca por automorfismos de comprimento preservado e um certificado explícito continuam como problemas da etapa seguinte.
