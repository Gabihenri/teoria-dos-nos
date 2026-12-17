# Etapa 583-CZ.3-AH.7.412 — base de ciclos do grafo de trocas

**Data:** 17/12/2026  
**Base combinatória:** AH.7.402 (8 árvores geradoras, 18 trocas, grafo conexo).

## Pergunta

Qual é a dimensão do espaço de ciclos do grafo finito de trocas entre as oito árvores geradoras e como obter uma base explícita e verificável?

## Método

1. Recuperar as 8 árvores e as 18 arestas de troca da AH.402.
2. Construir uma árvore geradora determinística por busca em largura, com raiz no vértice 0.
3. Para cada aresta fora da árvore geradora, formar o ciclo fundamental dado pelo caminho único na árvore mais a aresta adicional.
4. Construir as matrizes de incidência dos ciclos sobre GF(2) e calcular seu posto por eliminação gaussiana binária.

A dimensão esperada é (E-V+1=18-8+1=11). A etapa exige que existam 11 ciclos fundamentais e que a matriz de incidência tenha posto 11.

## Interpretação e limites

O resultado, se aprovado, será uma base do espaço de ciclos do grafo combinatório. Não demonstra relações entre automorfismos de Nielsen, não resolve a coerência AH.411 e não implica relações topológicas entre os objetos representados.

## Arquivos

- `scripts/verify_stage583cz3ah7_412_exchange_graph_cycle_basis.py`
- `scripts/tests/test_stage583cz3ah7_412_exchange_graph_cycle_basis.py`
- `.github/workflows/verify-stage583cz3ah7-412.yml`

Resultado e CI aguardando execução.

## Resultado homologado

Workflow `50068084640` concluído com sucesso:
- Vértices: 8.
- Arestas: 18.
- Arestas na árvore geradora: 7.
- Ciclos fundamentais: **11**.
- Dimensão esperada do espaço de ciclos: **11**.
- Posto da matriz de incidência sobre GF(2): **11**.
- Verificador: aprovado.
- Testes automatizados: **2 aprovados**.

Os 11 ciclos fundamentais foram construídos a partir das cordas `(1,6)`, `(2,3)`, `(2,4)`, `(3,5)`, `(3,7)`, `(4,5)`, `(4,6)`, `(4,7)`, `(5,6)`, `(5,7)` e `(6,7)`. A igualdade entre número de ciclos e posto 11 certifica que eles formam uma base do espaço de ciclos sobre GF(2).

**Conclusão:** o grafo de trocas tem espaço de ciclos de dimensão 11. Esta é uma afirmação combinatória sobre o grafo; não é ainda uma relação de identidade entre automorfismos Nielsen.
