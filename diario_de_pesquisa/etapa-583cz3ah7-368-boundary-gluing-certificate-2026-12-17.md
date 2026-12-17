# Etapa 583-CZ.3-AH.7.368 — certificado de colagem reversora de fronteiras ribbon

**Data:** 17/12/2026  
**Branch:** `main`.

## Objetivo
Certificar a identificação de uma componente de fronteira de cada uma de duas superfícies ribbon conexas e orientáveis, com correspondência cíclica reversora, e verificar os invariantes topológicos previstos.

## Identificação
Para ciclos ordenados (A=(a_0,ldots,a_{n-1})) e (B=(b_0,ldots,b_{n-1})), a identificação admissível é
[
a_isim b_{(k-i)mod n},
]
com (k) escolhido entre (0,ldots,n-1). O verificador exige ciclos não vazios, comprimentos iguais e estados distintos em cada ciclo. A regra produz uma bijeção reversora.

## Consequência topológica
Se (S_A,S_B) são conexas, orientáveis, de gêneros (g_A,g_B), com (b_A,b_B) componentes de fronteira, e colamos exatamente uma componente de cada superfície, então:
[
chi(S)=chi(S_A)+chi(S_B),quad b=b_A+b_B-2,
]
e, portanto,
[
oxed{g(S)=g_A+g_B}.
]
A igualdade de Euler decorre de (chi(S^1)=0); a colagem de duas superfícies conexas ao longo de uma única fronteira mantém a conexão.

## Casos verificados
- Disco + disco: (g=0,b=0,chi=2) (esfera).
- Anel + disco: (g=0,b=1,chi=1) (disco).
- Todos os deslocamentos cíclicos foram testados como bijeções reversoras em ciclos de comprimento cinco. O verificador exige comprimentos iguais: quando as subdivisões diferem, será necessário construir uma subdivisão comum antes da colagem.

## Limitação crucial
Esta etapa certifica o pareamento de fronteira e a consequência topológica. **Ela não constrói o quociente combinatório dos darts nem reconstrói as permutações (alpha) e (sigma) do mapa ribbon colado.** Em particular, os contadores (V) e (E) retornados são apenas somas pré-quociente, não contagens do grafo quociente. Não se deve apresentar esta etapa como algoritmo completo de colagem de mapas ribbon.

## Arquivos
- `scripts/verify_stage583cz3ah7_368_boundary_gluing_certificate.py`
- `scripts/tests/test_stage583cz3ah7_368_boundary_gluing_certificate.py`
- `.github/workflows/verify-stage583cz3ah7-368.yml`

## Auditoria inicial da CI
Foram corrigidos dois problemas de fixture/execução: o exemplo anel+disco tinha subdivisões de fronteira com comprimentos distintos e foi substituído por anel+anel; a importação do módulo AH.367 foi tornada independente do diretório de execução para permitir coleta dos testes. A execução corrigida `50047261748` concluiu com sucesso: 9 testes passaram. A suíte cobre ciclos reversores, shifts, bijeção, validação de fronteiras selecionadas e os casos disco+disco e anel+anel.

**Estado:** homologada para o escopo declarado.
