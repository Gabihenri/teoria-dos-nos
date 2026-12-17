# Etapa 583-CZ.3-AH.7.353 — colagem global explícita de R2

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`.

## Objetivo
Construir e validar mapas combinatórios globais explícitos antes e depois de um movimento R2, superando a limitação do patch abstrato de quatro terminais.

## Dados
Antes: duas circunferências projetadas disjuntas, cada uma representada por um vértice 2-valente e uma aresta em laço. Depois: dois vértices 4-valentes ligados por quatro arestas; pares opostos definem dois fios fechados que se cruzam duas vezes. A decoração sobre/baixo alterna entre os cruzamentos.

## Verificação
O código constrói as involuções de arestas alpha, rotações sigma, passagens tau e ciclos de faces de phi=sigma∘alpha. Para cada mapa, verifica a relação planar por ciclos de fronteira:
[
V-E+F=2C,
]
com C componentes do grafo de projeção. Antes: V=2,E=2,F=4,C=2. Depois: V=2,E=4,F=4,C=1. Ambos têm dois componentes de fio.

## Conclusão e limites
O resultado é um certificado computacional de dois fixtures globais específicos, compatíveis com o padrão R2. Não existe ainda detector automático de disco, colagem genérica ou reconhecimento de R2 em qualquer mapa. A interpretação topológica é a isotopia local padrão R2; a CI não prova equivalência de diagramas gerais.

## Arquivos
- `scripts/verify_stage583cz3ah7_353_r2_global_gluing.py`
- `scripts/tests/test_stage583cz3ah7_353_r2_global_gluing.py`
- `.github/workflows/verify-stage583cz3ah7-353.yml`

**Estado:** CI pendente.
