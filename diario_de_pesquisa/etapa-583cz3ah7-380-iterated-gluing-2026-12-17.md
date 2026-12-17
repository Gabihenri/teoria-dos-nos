# Etapa 583-CZ.3-AH.7.380 — colagens iteradas, associatividade e ordem

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Questão

AH.7.379 classificava o quociente de duas superfícies. Para estudar colagens iteradas, era necessário preservar explicitamente os ciclos de fronteira do quociente, de modo que ele pudesse voltar a ser usado como entrada de uma nova colagem.

## Implementação

AH.7.379 foi estendida com `derive_boundary_components`, que:

1. conta as incidências de cada aresta nas palavras das faces;
2. seleciona arestas com uma única incidência;
3. verifica grau 2 em cada vértice da fronteira;
4. reconstrói ciclos orientados, com listas de vértices e arestas;
5. anexa esses ciclos ao complexo quociente.

AH.7.380 usa essa saída para colagens sucessivas e compara invariantes topológicos.

## Experimentos

### 1. Duas colagens simultâneas

Duas superfícies anulares são coladas pelas duas componentes circulares de fronteira, em pares disjuntos.

Resultado: superfície fechada orientável de gênero 1.

[
\chi=0,\qquad b=0,\qquad g=1.
]

### 2. Três anéis em cadeia

Compara-se:

[
(A\cup B)\cup C
\quad\text{e}\quad
A\cup(B\cup C).
]

Em ambos os casos, o resultado é uma superfície orientável de gênero zero, com duas componentes de fronteira e característica de Euler zero.

A comparação é feita por invariantes topológicos, não por igualdade literal das apresentações celulares.

### 3. Ordem de pares disjuntos

A ordem de processamento de duas identificações de fronteira disjuntas foi permutada. As classificações topológicas finais coincidiram.

## Fundamentação matemática

A colagem de espaços ao longo de subespaços fechados por mapas de identificação compatíveis pode ser descrita por um quociente comum. Sob as hipóteses de colagens PL de círculos de fronteira, a associatividade das colagens iteradas decorre da identificação dos pontos gerada por todas as relações de equivalência: agrupar primeiro uma ou outra colagem não altera a relação de equivalência final, desde que as aplicações e os domínios de colagem correspondam ao mesmo diagrama de identificações.

Para superfícies compactas, cada colagem por círculo de fronteira conserva a condição local de superfície e satisfaz:

[
\chi(X\cup_{S^1}Y)=\chi(X)+\chi(Y).
]

A etapa não substitui essa demonstração geral por testes; os experimentos verificam instâncias concretas do mecanismo implementado.

## Arquivos

- `scripts/verify_stage583cz3ah7_380_iterated_gluing.py`
- `scripts/tests/test_stage583cz3ah7_380_iterated_gluing.py`
- `.github/workflows/verify-stage583cz3ah7-380.yml`
- Extensão de `scripts/verify_stage583cz3ah7_379_gluing_surface_classification.py`

## Estado epistemológico

**Demonstrado matematicamente:** sob mapas PL e diagramas de identificação compatíveis, a relação de equivalência total não depende do agrupamento das colagens. A colagem de superfícies compactas ao longo de círculos de fronteira preserva a estrutura local de superfície e a característica de Euler é aditiva.

**Verificado computacionalmente, sujeito à CI:** dois anéis colados pelas duas fronteiras, cadeia de três anéis com duas parentizações e permutação da ordem de duas identificações disjuntas.

**Não demonstrado por esta etapa:** que quaisquer sequências arbitrárias de mapas de colagem, com dados de fronteira escolhidos independentemente, sejam associativas. Para comparar parentizações, os mapas induzidos e os domínios remanescentes precisam ser transportados coerentemente. Também não se afirma igualdade combinatória canônica das CW obtidas.

## Limites

A implementação cobre superfícies compactas orientáveis representadas por apresentações poligonais finitas, com componentes circulares disjuntas e identificações PL reversoras. Não cobre colagens parciais, pontos de ramificação, cantos, mapas não injetivos nem superfícies não orientáveis.

## Critério de homologação

A homologação depende da aprovação do verificador e dos testes automatizados na CI. A aprovação atesta os casos finitos codificados, não a generalidade da associatividade topológica.


## Homologação computacional

- [Execução 50051897741](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50051897741) — sucesso na implementação e nos testes.
- [Execução 50051936636](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50051936636) — sucesso após inclusão do diário e índice; verificador e suíte automatizada concluídos.
- O verificador confirmou: toro pela colagem das duas fronteiras de dois anéis; mesmo tipo topológico nas duas parentizações de três anéis; invariância topológica sob reordenação de pares disjuntos.
- Cinco testes automatizados aprovados.

**Homologação limitada:** a etapa valida as instâncias finitas e a reconstrução de fronteiras implementada. A associatividade geral permanece apoiada no argumento de quociente comum sob compatibilidade dos mapas de identificação, não em extrapolação dos exemplos.
