# Etapa 583-CZ.3-AH.7.387 — grafo de posto ciclomático 3 com superfícies-vértice mistas

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Pergunta

A contagem de geradores estáveis por `E - V + 1`, verificada em AH.7.385–386, continua correta em um grafo com três ciclos independentes e tipos topológicos diferentes nos vértices?

## Construção

O grafo tem cinco vértices e sete arestas: um ciclo de comprimento cinco mais duas cordas. Sua sequência de graus é ((3,3,3,3,2)), compatível com as quantidades de fronteiras das superfícies-vértice.

- Quatro vértices são pares de calças triangulados (gênero 0, três fronteiras cada).
- Um vértice é um anel triangular (gênero 0, duas fronteiras).
- As sete colagens consomem todas as 14 componentes de fronteira.

Assim,
[
eta_1(G)=7-5+1=3.
]
A soma das características de Euler é (-4); como todas as fronteiras são pareadas, o quociente esperado é fechado. Se orientável, a equação (2-2g=-4) prevê gênero 3 e (operatorname{rank}H_1=6).

## Implementação

- `scripts/verify_stage583cz3ah7_387_rank_three_mixed_surface_graph.py`
- `scripts/tests/test_stage583cz3ah7_387_rank_three_mixed_surface_graph.py`
- `.github/workflows/verify-stage583cz3ah7-387.yml`

O verificador reutiliza a construção triangulada de pares de calças de AH.7.386 e define um anel com duas fronteiras triangulares. Enumera as (2^7=128) atribuições de graus de mapa de fronteira para localizar uma realização orientável de gênero 3, depois compara a apresentação do grafo de espaços com a apresentação celular do quociente CW.

## Critérios de aprovação

1. Cinco vértices e sete arestas, com posto ciclomático 3.
2. Três geradores estáveis.
3. Quociente fechado orientável de gênero 3 e (chi=-4).
4. Posto da abelianização racional igual a 6.
5. Coincidência das assinaturas reduzidas algébrica e geométrica.
6. Testes de rejeição para grafo desconexo e reutilização indevida de fronteira.

## Estado epistemológico

Os valores acima são previsões topológicas e critérios verificáveis para este fixture. A eventual aprovação computacional valida apenas este grafo misto concreto e as identificações explicitamente construídas. Não estabelece um teorema novo para todos os grafos finitos de superfícies, nem um algoritmo geral de equivalência de apresentações.


## Resultado da auditoria computacional

A busca entre as 128 atribuições de orientação encontrou uma configuração com graus `[+1,+1,+1,+1,+1,+1,-1]` que produz uma superfície fechada orientável de gênero 3. O grafo tem posto ciclomático 3 e a apresentação algébrica contém exatamente três letras estáveis. O quociente tem `chi=-4`, e a abelianização racional tem posto 6.

**Divergência importante:** as apresentações algébrica (grafo de espaços) e celular (quociente CW) não coincidem como palavras reduzidas. Também não coincidem após a normalização limitada por conjugação cíclica/inversão de um relator. Ambas têm seis geradores, um relator e posto abeliano 6, mas os relatores diferem.

Isso não deve ser tratado como equivalência demonstrada. A discrepância aponta para uma limitação que merece investigação no transporte de caminhos de base e nas relações de arestas fora da árvore geradora quando há três ciclos independentes. O construtor AH.7.385 ainda não demonstra que incorpora corretamente todos os caminhos de conjugação necessários em grafos gerais.

**Conclusão provisória:** a contagem (E-V+1=3), a classificação topológica e o posto da abelianização foram verificados neste fixture. A comparação exata das apresentações permanece **aberta**; a etapa não está homologada quanto à equivalência de grupos.


## Validação automatizada

- Cinco testes automatizados aprovados.
- Verificador principal aprovado.
- [CI 50055398293 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50055398293).
- A CI valida a construção do fixture, a contagem de ciclos, os três geradores estáveis, os invariantes topológicos e o diagnóstico persistente da divergência entre relatores.

A etapa permanece **parcialmente validada**: a CI verde certifica o comportamento do verificador e os invariantes acima, não a equivalência dos grupos apresentados. O problema de transporte dos caminhos de base segue como questão aberta para AH.7.388.


## Revisão posterior — AH.7.388

A divergência lexical entre o relator geométrico e o relator do grafo de espaços foi reavaliada em AH.7.388. Ambos definem esquemas poligonais de uma única classe de vértices, seis pares de lados e uma face, com característica de Euler -4 e gênero orientável 3. Portanto, a diferença sob rotação cíclica/inversão não indicava grupos distintos: as duas apresentações representam o grupo fundamental da superfície fechada orientável de gênero 3. A comparação lexical anterior era insuficiente por não permitir mudança de base. A construção de uma sequência explícita de Nielsen permanece não implementada.

A conclusão de AH.7.387 deve ser lida com esta correção: os invariantes topológicos e as duas apresentações são compatíveis com o mesmo grupo de superfície; não há contraexemplo demonstrado ao teorema do grafo de espaços.
