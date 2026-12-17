# Etapa 583-CZ.3-AH.7.386 — grafo de superfícies com dois ciclos independentes

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo

Testar a regra de que, para um grafo conexo de espaços com (V) vértices e (E) arestas, a escolha de uma árvore geradora produz (E-V+1) geradores estáveis. O caso-alvo tem quatro superfícies-vértice e cinco colagens circulares, portanto dois ciclos independentes.

## Modelo geométrico

Cada vértice é uma superfície do tipo par de calças (esfera com três discos removidos), construída como complexo cubical planar: uma malha retangular de células quadradas com dois furos internos disjuntos. A construção recupera as três componentes de fronteira triangulares, cada uma com três arestas e valida o complexo pelo classificador independente de superfícies.

O grafo de incidência tem sequência de graus ((3,3,2,2)), quatro vértices e cinco arestas:
[
eta_1(G)=5-4+1=2.
]
Cada componente de fronteira é utilizada no máximo uma vez. Todas as identificações têm orientação reversora e subdivisões compatíveis.

## Previsões topológicas

A soma das características de Euler dos quatro pares de calças é (-4). Colar ao longo de círculos não altera (chi), logo o quociente fechado nas componentes coladas, com duas fronteiras residuais, deve satisfazer:
[
chi=-4=2-2g-b,qquad b=2,
]
o que prevê gênero (g=2). Para uma superfície orientável de gênero 2 com duas fronteiras:
[
operatorname{rank}H_1=2g+b-1=5.
]

A previsão algébrica é de dois geradores estáveis, um para cada aresta fora da árvore geradora.

## Implementação

- `scripts/verify_stage583cz3ah7_386_two_cycle_graph_of_pants.py`
- `scripts/tests/test_stage583cz3ah7_386_two_cycle_graph_of_pants.py`
- `.github/workflows/verify-stage583cz3ah7-386.yml`

O verificador usa a construção de grafos de superfícies de AH.7.385, cria os quatro pares de calças cubicais, constrói o quociente CW e compara a apresentação algébrica com a apresentação celular por meio das reduções elementares de AH.7.383.

## Testes

Cinco testes cobrem:
1. dois geradores estáveis e gênero 2;
2. validade individual do par de calças com três fronteiras;
3. posto ciclomático do grafo;
4. rejeição de grafo desconexo;
5. rejeição de reutilização de componente de fronteira.

## Estado epistemológico

**Previsão teórica:** dois geradores estáveis, gênero 2, característica de Euler (-4) e posto de (H_1) igual a 5.

**Verificação computacional pretendida:** coincidência das assinaturas reduzidas algébrica e celular para o grafo concreto de quatro pares de calças.

**Limites:** esta etapa não prova equivalência geral de apresentações, nem implementa um decisor geral de isomorfismo de grupos. O resultado fica restrito ao grafo finito, às superfícies cubicais construídas e às identificações circulares explicitamente verificadas.


## Homologação

- [CI 50054817140](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50054817140) — sucesso.
- Verificador principal aprovado e cinco testes automatizados aprovados.
- A busca exaustiva das 32 atribuições possíveis de graus de fronteira encontrou a configuração orientável com graus (+1, +1, +1, +1, +1), segundo as parametrizações cíclicas usadas pelo construtor.
- Grafo: quatro vértices, cinco arestas, posto ciclomático 2 e exatamente dois geradores estáveis (`t1`, `t2`).
- Quociente: superfície orientável de gênero 2, característica de Euler -4 e duas componentes de fronteira.
- Posto da abelianização racional: 5.
- As assinaturas reduzidas das apresentações algébrica e celular coincidiram nos invariantes comparados: cinco geradores, zero relatores após as eliminações unitárias e posto abeliano 5.

**Estado:** AH.7.386 homologada para o grafo concreto de quatro pares de calças e cinco colagens. A busca das orientações foi limitada às 32 escolhas de sinais neste fixture.
