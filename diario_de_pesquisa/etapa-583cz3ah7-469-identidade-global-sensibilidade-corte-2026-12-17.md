# Etapa 583-CZ.3-AH.7.469 — identidade global da sensibilidade por corte

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Resultado matemático

Foi formalizado o lema em `fundamentals/lemma-coeficiente-sensibilidade-corte-fundamental.md`. Para o funcional secundário
[
Q_w(T)=\sum_{f=uv\in E\setminus T}(w(f)+d_T^w(u,v)),
]
a perturbação isolada do peso de uma aresta (e) produz coeficiente:
- (1), se (e\notin T), pois o peso do acorde aparece uma vez e nenhum caminho de árvore o utiliza;
- o número de acordes que cruzam o corte de (T-e), se (e\in T), pois exatamente esses caminhos fundamentais contêm (e).

## Auditoria exaustiva

O verificador AH.469 compara a fórmula por corte com os coeficientes calculados independentemente pela enumeração dos caminhos fundamentais, para todos os pares (árvore geradora, aresta) da instância.

- Verificador: `scripts/verify_stage583cz3ah7_469_global_cut_sensitivity.py`
- Testes: `scripts/tests/test_stage583cz3ah7_469_global_cut_sensitivity.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-469.yml`

Serão registrados o número total de árvores, os casos em que a aresta está na árvore, os casos em que é acorde e a quantidade total de coeficientes comparados.

## Relação com AH.468

AH.468 examina os dois eventos secundários observados. AH.469 amplia a verificação da identidade estrutural a todos os pares árvore-aresta, sem restringir-se aos minimizadores ativos.

## Limites epistemológicos

A identidade pertence ao funcional combinatório sobre árvores geradoras do grafo auxiliar. Não constitui invariante topológico de nós ou enlaces.

## Resultado homologado

A CI `50109717630` concluiu com sucesso: **8.712 árvores geradoras** foram enumeradas, cobrindo 156.816 pares (árvore, aresta). A identidade por corte foi confirmada em todos os casos:
- 60.984 casos com a aresta perturbada pertencente à árvore;
- 95.832 casos com a aresta como acorde;
- zero divergências entre o coeficiente obtido pelos caminhos fundamentais e a fórmula do corte.

O maior coeficiente observado foi 11. A instância-base possui duas MSTs de custo 15.

A execução inicial tinha falhado apenas na importação do módulo de testes; o caminho de importação foi corrigido e a nova execução passou com os testes unitários.

## Homologação

**Homologada** na CI `50109717630`; cálculo exato, artefato e testes unitários concluídos com sucesso.
