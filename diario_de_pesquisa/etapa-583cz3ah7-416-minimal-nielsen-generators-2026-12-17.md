# Etapa 583-CZ.3-AH.7.416 — geradores Nielsen mínimos para o grupóide finito

**Data:** 17/12/2026  
**Pré-requisito:** AH.7.415 homologada.

## Pergunta

Os 18 mapas de aresta do grafo de trocas podem ser gerados por um subconjunto menor de transportes, usando composição e inversas? Qual é o menor número possível de setas geradoras para conectar os oito objetos?

## Método

1. Recuperar a árvore geradora determinística do atlas AH.414.
2. Selecionar as sete arestas dessa árvore como geradores orientados.
3. Verificar replay exato de cada gerador e de sua inversa.
4. Para cada um dos 18 mapas de aresta, comparar a sequência direta com o caminho composto na árvore geradora.
5. Repetir a verificação no sentido inverso.
6. Provar a minimalidade combinatória: um grafo conexo com oito vértices exige pelo menos sete arestas.

## Critério de aprovação

- 8 objetos;
- 7 geradores selecionados;
- 18 mapas de aresta reconstruídos;
- 36 verificações dirigidas incluindo inversas;
- igualdade exata de palavras livres reduzidas.

## Limites

A minimalidade é relativa ao número de setas geradoras necessárias para conectar os oito objetos, admitindo inversas e composição. Não é uma afirmação de minimalidade do número de movimentos Nielsen dentro de cada seta, nem uma apresentação de todo `Aut(F5)`. A equivalência dos transportes é verificada pela ação exata nas tuplas canônicas registradas.

## Arquivos

- `scripts/verify_stage583cz3ah7_416_minimal_nielsen_generators.py`
- `scripts/tests/test_stage583cz3ah7_416_minimal_nielsen_generators.py`
- `.github/workflows/verify-stage583cz3ah7-416.yml`

Resultado e CI aguardando execução.

## Resultado homologado

A execução específica `50070038199` concluiu com sucesso (job `154362878148`):
- Objetos: **8**.
- Arestas de troca disponíveis: **18**.
- Geradores selecionados: **7**.
- Limite inferior por conectividade: **7**.
- Mapas de aresta reconstruídos por composição da árvore: **18/18**.
- Verificações dirigidas incluindo inversas: **36/36**.
- Testes automatizados: **2 passed**.

O replay confirmou os sete geradores e suas inversas. Os 18 mapas de aresta coincidem exatamente, como tuplas de palavras livres reduzidas, com as rotas compostas pela árvore geradora. Logo, sete setas bastam e são mínimas para gerar por composição e inversas o grupóide conexo restrito aos oito objetos.

### Sete geradores escolhidos

| Aresta | Movimentos Nielsen |
|---|---:|
| 0 → 1 | 3 |
| 0 → 2 | 2 |
| 0 → 4 | 3 |
| 0 → 6 | 4 |
| 1 → 3 | 2 |
| 1 → 5 | 7 |
| 2 → 7 | 2 |

**Ressalva:** a minimalidade provada é em número de setas geradoras para conectar os oito objetos, não em número total de movimentos Nielsen. A busca por transportes de menor custo em movimentos é uma questão distinta.
