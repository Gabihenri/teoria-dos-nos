# Etapa 583-CZ.3-AH.7.471 — lema de atualização do corte fundamental

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Resultado matemático

Foi formulado o lema geral de atualização do corte sob troca de base. Se (T-e) tem componentes (A,B), a aresta retirada (f\in A) divide (A) em (U,W), e a aresta inserida (g\notin T) liga (W) a (B), então (T'=T-f+g) é árvore e as componentes de (T'-e) são (U) e (W\cup B).

O corolário expressa a mudança do coeficiente de sensibilidade comparando apenas as fronteiras de acordes dos cortes antigo e novo. As contribuições das arestas trocadas (g) (acorde antigo) e (f) (acorde novo) se cancelam; a diferença líquida vem dos demais acordes.

## Aplicação às transições secundárias

A auditoria AH.471 verifica as hipóteses e a fórmula nas duas transições observadas em AH.466/AH.468:
- (1,5), (delta=-6): queda de inclinação 1;
- (4,6), (delta=-17/3): queda de inclinação 3.

Arquivos:
- Lema: `fundamentals/lemma-atualizacao-corte-fundamental-troca-base.md`
- Verificador: `scripts/verify_stage583cz3ah7_471_cut_update_lemma_audit.py`
- Testes: `scripts/tests/test_stage583cz3ah7_471_cut_update_lemma_audit.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-471.yml`

## Limites epistemológicos

A demonstração é geral sob as hipóteses declaradas. A verificação computacional aplica o lema às duas transições desta instância; não pretende provar que toda transição secundária satisfaz as mesmas hipóteses sem condições adicionais. O resultado é combinatório, não topológico.

## Homologação

Pendente de cálculo integral e CI verde.


## Homologação

**Homologada** na execução `50110887140`, concluída com sucesso: auditoria dos dois eventos, publicação do artefato `ah471-cut-update-lemma` e testes unitários aprovados. A execução posterior `50113342378` está em andamento após otimização dos testes para reutilizar `result.json`; ela não invalida a aprovação já obtida.
