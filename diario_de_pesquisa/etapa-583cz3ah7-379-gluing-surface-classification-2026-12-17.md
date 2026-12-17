# Etapa 583-CZ.3-AH.7.379 — classificação após colagem de superfícies

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Problema

AH.7.374 constrói o quociente celular de duas apresentações ao identificar componentes circulares da fronteira. AH.7.376 resolve subdivisões diferentes. AH.7.377 valida e classifica uma superfície compacta conexa. Faltava conservar os extremos das arestas no quociente para que o classificador pudesse auditar a superfície colada.

## Resultado implementado

A função `quotient_surface_complex`:

1. refina cada par de fronteiras ao mínimo múltiplo comum de suas subdivisões, reutilizando AH.7.376;
2. valida as apresentações e as componentes de fronteira com AH.7.374;
3. constrói classes de equivalência de vértices e arestas sob a identificação reversora;
4. recupera os extremos de cada aresta quociente e reescreve os sinais das palavras de incidência das faces;
5. entrega o complexo quociente a AH.7.377, que verifica incidências, links dos vértices, conexidade e orientabilidade;
6. confere a identidade de Euler
   [
   \chi(X\cup_{\partial}Y)=\chi(X)+\chi(Y),
   ]
   pois cada círculo colado tem característica de Euler zero.

A classificação não é deduzida apenas de (chi): o classificador verifica primeiro as condições combinatórias de superfície.

## Casos de teste

| Colagem | Resultado | Fronteiras | (chi) |
|---|---|---:|---:|
| Disco + disco | Esfera, gênero 0 | 0 | 2 |
| Anel + disco | Disco, gênero 0 | 1 | 1 |
| Anel + anel, por uma fronteira | Anel, gênero 0 | 2 | 0 |

Também é testada uma colagem entre fronteiras triangulada em 3 e 4 arestas: o refinamento comum usa 12 arestas em cada lado e a classificação resultante é a esfera.

## Arquivos

- `scripts/verify_stage583cz3ah7_379_gluing_surface_classification.py`
- `scripts/tests/test_stage583cz3ah7_379_gluing_surface_classification.py`
- `.github/workflows/verify-stage583cz3ah7-379.yml`

## Fundamentação matemática

Se (X) e (Y) são superfícies compactas e a identificação é um homeomorfismo entre componentes de suas fronteiras, cada ponto da curva identificada possui uma vizinhança obtida pela união de dois semidiscos ao longo de seus diâmetros, isto é, um disco. Os pontos não identificados conservam suas vizinhanças originais. Portanto, o quociente é novamente uma superfície; a conectividade deve ser verificada quando não se assume que as peças e a colagem produzem um único componente.

Para superfícies orientadas, a compatibilidade das orientações globais requer que o mapa de colagem reverta as orientações induzidas nas fronteiras. O pipeline usa a convenção combinatória reversora de AH.7.374. A orientação do resultado é, ainda assim, auditada por AH.7.377.

## Estado epistemológico

**Demonstrado matematicamente:** a colagem de superfícies compactas ao longo de círculos de fronteira por homeomorfismos produz localmente uma superfície; a característica de Euler é aditiva nessa colagem.

**Verificação computacional proposta:** os três exemplos de referência, o refinamento 3/4 e os casos de entrada inválida serão executados pela CI. O classificador verifica a validade da superfície quociente em vez de pressupô-la.

**Limites:** o adaptador trata colagens finitas de componentes circulares disjuntas, com subdivisões uniformemente refinadas e identificação PL reversora. A implementação ainda não fornece uma teoria de colagem para espaços com cantos, colagens parciais de arcos, múltiplas identificações não injetivas ou quocientes não Hausdorff. A classificação de cada resultado continua restrita a superfícies compactas conexas finitamente apresentadas.

## Critério de homologação

A etapa será homologada após o verificador e os testes passarem na CI. O sucesso valida a implementação nos exemplos finitos e nos casos de rejeição cobertos; não substitui a demonstração topológica geral acima.


## Auditoria e homologação computacional

A primeira execução de testes revelou uma lacuna de validação: uma entrada que não era superfície poderia ser transformada em uma superfície após receber uma tampa. Isso não satisfazia o escopo declarado de colagem **entre superfícies válidas**.

Correção aplicada: antes de qualquer refinamento ou identificação, AH.7.379 agora executa AH.7.377 separadamente sobre os dois operandos e rejeita qualquer peça que não seja uma superfície compacta conexa válida. A classificação final do quociente continua sendo feita de modo independente.

- [Execução inicial 50051494661](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50051494661) — falhou no teste que expôs a lacuna.
- [Execução 50051532125](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50051532125) — falhou pela mesma lacuna antes da correção.
- [Execução corrigida 50051586656](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50051586656) — sucesso; verificador e sete testes aprovados.

**Homologação:** a implementação passa a validar as duas superfícies de entrada e o quociente final nos exemplos cobertos. A conclusão computacional continua limitada às apresentações finitas e às colagens PL reversoras implementadas.
