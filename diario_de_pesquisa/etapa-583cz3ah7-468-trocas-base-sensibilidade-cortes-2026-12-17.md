# Etapa 583-CZ.3-AH.7.468 — trocas de base e sensibilidade por corte

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Pergunta

As duas transições secundárias encontradas em AH.466 ocorrem entre árvores geradoras que diferem por uma única troca de aresta? E o coeficiente de sensibilidade do escore secundário admite interpretação por corte?

## Identidade combinatória

Se (T) é uma árvore geradora e (e\in T), remover (e) divide os vértices em duas componentes. Um acorde (f\notin T) tem seu caminho fundamental atravessando (e) exatamente quando suas extremidades estão em componentes diferentes. Logo, o coeficiente de sensibilidade (m_T(e)), que conta os ciclos fundamentais contendo (e), é igual ao número de acordes que cruzam o corte fundamental de (T-e).

## Auditoria implementada

O verificador:
1. recupera os dois minimizadores secundários em cada lado de cada evento AH.466;
2. calcula a diferença simétrica dos conjuntos de arestas das árvores;
3. verifica se a troca é de uma única aresta por outra;
4. verifica que a aresta perturbada permanece nas duas árvores;
5. remove a aresta perturbada, conta os acordes que cruzam o corte e compara essa contagem com o coeficiente de sensibilidade.

Arquivos:
- Verificador: `scripts/verify_stage583cz3ah7_468_basis_exchange_cut_sensitivity.py`
- Testes: `scripts/tests/test_stage583cz3ah7_468_basis_exchange_cut_sensitivity.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-468.yml`

## Estado epistemológico

A identidade entre coeficiente e tamanho do corte é combinatória. A afirmação de que as duas mudanças observadas são trocas de uma aresta é uma constatação computacional específica desta instância, a ser validada pela CI. Não é uma afirmação geral sobre todos os envelopes secundários.

Nada disso constitui invariante topológico de nós ou enlaces.

## Homologação

Pendente de cálculo integral e testes CI.
