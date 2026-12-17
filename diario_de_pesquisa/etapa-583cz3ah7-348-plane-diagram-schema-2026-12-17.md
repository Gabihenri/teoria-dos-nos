# Etapa 583-CZ.3-AH.7.348 — esquema combinatório verificável para diagramas planos

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos` — branch `main`  
**Motivação:** AH.7.346–AH.7.347; construir uma ponte formal entre dados combinatórios e diagramas de nós, sem identificar indevidamente uma família de conjuntos com um objeto topológico.

## 1. Problema lógico

A família AH.7.335 contém conjuntos (B_i\subseteq U), relações de cobertura e rótulos residuais. Esses dados não especificam, por si sós, um diagrama plano: faltam incidências de arestas, ordem cíclica local, passagem das fitas pelos cruzamentos e informação de sobre/baixo. Portanto, nenhuma propriedade topológica pode ser deduzida apenas dos masks (B_i).

## 2. Dados mínimos usados nesta etapa

Formalizamos um mapa combinatório por:
- conjunto finito de darts (meias-arestas);
- involução (\alpha), que emparelha os darts de cada aresta;
- permutação (\sigma), que registra a ordem cíclica dos darts em cada vértice;
- em cada vértice 4-valente, partição em dois pares opostos, que descreve as duas passagens locais do fio;
- escolha de exatamente um desses pares como ramo superior.

A permutação de faces é:
[
\varphi=\sigma\circ\alpha.
]
Para uma representação celular na esfera, exigimos conectividade e:
[
V-E+F=2.
]
As condições são verificáveis finitamente. Para projeções de enlaces, vértices 4-valentes representam cruzamentos; vértices 2-valentes podem ser mantidos como subdivisões inócuas.

## 3. Certificado de exemplo

O verificador inclui uma projeção de um cruzamento, com um vértice 4-valente e duas arestas em laço:
[
V=1,\quad E=2,\quad F=3,\quad V-E+F=2.
]
A ordem cíclica, a passagem por pares opostos e a escolha do ramo superior são verificadas. O grafo de projeção é conexo e o grafo de continuidade dos fios tem uma única componente fechada. Este é o diagrama padrão de um nó com uma torção de Reidemeister I, representando o nó trivial.

O exemplo é uma checagem de consistência do formato de dados; não é uma classificação de diagramas nem um cálculo de invariante.

## 4. O que foi efetivamente estabelecido

**Verificado pelo código:** as condições de emparelhamento, valência, ordem cíclica, pares opostos, decoração superior/inferior, conectividade e característica de Euler podem ser auditadas de forma independente.

**Princípio matemático:** para um mapa combinatório conectado, a condição de Euler (V-E+F=2), com a rotação especificada, caracteriza a superfície orientável de gênero zero no modelo celular considerado.

**Não estabelecido:** não foi construída uma aplicação dos geradores (B_i) da AH.7.335 para darts, vértices ou cruzamentos. Também não foi provada invariância sob movimentos de Reidemeister. Logo, a trilha AH dos sete rótulos continua combinatória.

## 5. Próximo problema

Definir uma transformação explícita (\Psi) de um diagrama decorado para uma estrutura de incidência, ou vice-versa, e demonstrar:
1. que (\Psi) é bem definida;
2. qual informação ela preserva;
3. como os três movimentos de Reidemeister atuam nos dados;
4. se algum rótulo AH pode ser recuperado de uma quantidade topológica ou diagramática invariável.

Até que isso seja feito, qualquer conexão com invariantes de nós permanece uma hipótese de modelagem, não um resultado.

## 6. Arquivos e CI

- `scripts/verify_stage583cz3ah7_348_plane_diagram_schema.py`
- `scripts/tests/test_stage583cz3ah7_348_plane_diagram_schema.py`
- `.github/workflows/verify-stage583cz3ah7-348.yml`

**Homologação CI:** execução 50041308799 e execução 50041303124 concluídas com sucesso; job `plane-diagram-schema` aprovado em ambas. Homologação computacional restrita à validação do esquema e do exemplo descritos; não demonstra invariância por Reidemeister nem conexão com a trilha AH.
