# Etapa 583-CZ.3-AH.7.413 — holonomia Nielsen nos ciclos fundamentais

**Data:** 17/12/2026  
**Pré-requisitos:** AH.7.410 homologada; AH.7.412 homologada; AH.7.411 com implementação corrigida, ainda sujeita a validação própria.

## Pergunta

As transformações Nielsen canônicas associadas às arestas do grafo de trocas, quando compostas ao longo de cada ciclo fundamental e orientadas corretamente, retornam exatamente à tupla de palavras livres inicial?

## Construção

- A AH.7.411 fornece, para cada aresta orientada, o mapa completo entre tuplas canônicas: levantamento Nielsen da fatoração matricial AH.406 seguido do certificado AH.410.
- A AH.7.412 fornece uma base explícita de onze ciclos fundamentais do grafo não orientado.
- Ao percorrer uma aresta no sentido contrário ao mapa canônico, usa-se a sequência inversa: operações em ordem reversa e inversão do expoente de multiplicações à esquerda/direita.
- Cada ciclo é iniciado na tupla canônica correspondente ao seu primeiro vértice. A composição completa é aplicada a palavras livres reduzidas e comparada exatamente com a tupla inicial.

## Critério de aprovação

São exigidos onze certificados de ciclo fechados e replay exato, com retorno letra por letra à tupla inicial. Uma falha identifica o ciclo e a tupla final divergente.

## Limites

O retorno exato certifica ação trivial sobre as tuplas canônicas registradas para estes ciclos. Não prova, isoladamente, uma apresentação do grupo completo de automorfismos, nem um teorema sobre grupos de classes de mapeamento. A interpretação depende da validade dos mapas canônicos da AH.411.

## Arquivos

- `scripts/verify_stage583cz3ah7_413_nielsen_cycle_holonomy.py`
- `scripts/tests/test_stage583cz3ah7_413_nielsen_cycle_holonomy.py`
- `.github/workflows/verify-stage583cz3ah7-413.yml`

Resultado e CI aguardando execução.
