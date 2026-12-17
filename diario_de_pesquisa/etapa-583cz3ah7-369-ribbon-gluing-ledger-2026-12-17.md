# Etapa 583-CZ.3-AH.7.369 — livro combinatório da colagem de patches ribbon

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Ponto de partida

A AH.7.368 foi homologada pela CI [50047261748](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50047261748), com nove testes aprovados. O HEAD de referência antes desta etapa era `ede749196d493f750b034954efe2d50d105cdc1b`.

A etapa anterior certificou a bijeção cíclica reversora e a aditividade do gênero ao colar uma componente de fronteira de cada superfície. Sua limitação explícita era não reconstruir o mapa ribbon quociente.

## Objetivo da AH.7.369

Dar um passo computacional auditável sem ultrapassar essa limitação: registrar, em uma única estrutura, (i) as duas estruturas ribbon de origem, (ii) a bijeção reversora usada na costura, (iii) as componentes de fronteira consumidas e remanescentes e (iv) os invariantes topológicos do resultado.

## Construção

Cada patch é validado pelos dados `(D, alpha, sigma)` e pelos ciclos de fronteira `phi=sigma o alpha` produzidos pelo verificador AH.7.367. Os darts são etiquetados por origem (`A` ou `B`) para impedir colisões de nomes.

Para ciclos selecionados (A=(a_0,ldots,a_{n-1})) e (B=(b_0,ldots,b_{n-1})), a costura usa:
[
a_i sim b_{(k-i) mod n}.
]
A operação exige que ambos os ciclos sejam componentes genuínas de fronteira dos respectivos patches, não vazios, sem estados repetidos e com o mesmo comprimento. Se as subdivisões forem diferentes, uma subdivisão comum deve ser construída antes da chamada.

As componentes de fronteira selecionadas deixam de ser componentes de fronteira do resultado; as demais são preservadas. Assim:
[
b=b_A+b_B-2,qquad
chi=chi_A+chi_B,qquad
g=g_A+g_B.
]
A conectividade do resultado decorre da hipótese de que os dois patches são conexos e da colagem de uma fronteira de cada um.

## Resultado computacional

O verificador cobre dois exemplos de referência:
- disco + disco: (g=0), (b=0), (chi=2);
- anel + anel, colando uma fronteira de cada: (g=0), (b=2), (chi=0).

A suíte também testa todos os deslocamentos no exemplo de ciclos de comprimento dois, bijetividade, validação de fronteira, igualdade de comprimentos, preservação das fronteiras não selecionadas e etiquetagem dos darts.

## Limite lógico essencial

O campo `alpha_disjoint_union` e `sigma_disjoint_union` preserva as estruturas dos dois núcleos ribbon de origem com etiquetas. **Não é o sistema de rotações do espaço colado.** A costura é armazenada separadamente; não se afirma que a união disjunta das permutações represente um único mapa ribbon conexo.

Portanto, esta etapa entrega um livro combinatório de colagem e um certificado topológico, não a reconstrução do quociente ((alpha,sigma)). A próxima questão técnica é construir uma representação celular do seam e derivar, dela, um único sistema de rotações, ou provar que a representação escolhida é insuficiente.

## Classificação epistemológica

- **Demonstrado matematicamente:** fórmulas de Euler para colagem ao longo de (S^1), sob as hipóteses declaradas.
- **Verificado computacionalmente:** bijeção reversora, pertença dos ciclos, controle das fronteiras remanescentes, consistência de gênero e exemplos.
- **Não demonstrado nesta etapa:** reconstrução do mapa ribbon quociente, equivalência de diagramas de nós ou cálculo de novos invariantes.
- **Em aberto:** construção de uma representação única ((alpha,sigma)) para a superfície colada.

## Arquivos

- `scripts/verify_stage583cz3ah7_369_ribbon_gluing_ledger.py`
- `scripts/tests/test_stage583cz3ah7_369_ribbon_gluing_ledger.py`
- `.github/workflows/verify-stage583cz3ah7-369.yml`

## Homologação CI

- Execução: [50047809957](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50047809957) — sucesso.
- Verificador executado sem erro; suíte específica: **8 testes aprovados**.
- Homologação restrita ao livro combinatório, à bijeção de costura e aos invariantes sob as hipóteses declaradas. Não homologa reconstrução de um único quociente ribbon.

**Estado:** homologada para o escopo declarado.
