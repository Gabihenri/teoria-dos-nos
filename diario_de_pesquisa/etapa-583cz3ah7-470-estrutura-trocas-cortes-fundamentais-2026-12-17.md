# Etapa 583-CZ.3-AH.7.470 — estrutura das trocas nos cortes fundamentais

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Pergunta

É possível prever a variação da inclinação ativa a partir da troca de base e dos cortes fundamentais, sem reconstruir todos os caminhos fundamentais?

## Estratégia

Para cada evento secundário AH.466:
1. recuperar as árvores minimizadoras de cada lado;
2. identificar a aresta que sai e a que entra na troca de base;
3. remover a aresta perturbada, que permanece nas duas árvores;
4. calcular as duas partições fundamentais e as fronteiras do grafo que as atravessam;
5. subtrair as arestas que pertencem à árvore para obter os acordes que cruzam o corte;
6. comparar a diferença das cardinalidades com a queda da inclinação.

O objeto relevante é a fronteira de corte, não a lista de caminhos fundamentais individualmente. Para qualquer árvore fixa, o lema AH.469 identifica a inclinação com o número de acordes que atravessam o corte.

## Artefatos

- Verificador: `scripts/verify_stage583cz3ah7_470_cut_exchange_structure.py`
- Testes: `scripts/tests/test_stage583cz3ah7_470_cut_exchange_structure.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-470.yml`

## Estado epistemológico

A igualdade entre a inclinação e a cardinalidade dos acordes no corte é demonstrada em AH.469. AH.470 é uma auditoria específica das duas trocas de base observadas, para identificar se a diferença de inclinações pode ser lida diretamente na mudança da fronteira de corte. Não se presume uma regra universal para todas as trocas de árvore.

Os resultados dizem respeito ao grafo auxiliar e ao funcional secundário; não são invariantes topológicos de nós ou enlaces.

## Homologação

Pendente de cálculo integral e CI verde.
