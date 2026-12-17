# Etapa 583-CZ.3-AH.7.467 — auditoria de monotonicidade das inclinações secundárias

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Resultado matemático

O lema geral registrado em `fundamentals/lemma-monotonicidade-inclinacoes-envelope-inferior.md` afirma que, no envelope inferior de retas, as inclinações ativas são não crescentes conforme o parâmetro aumenta.

## Aplicação à instância

O artefato AH.466 encontrou duas mudanças secundárias:
- aresta ((1,5)), em `delta=-6`: inclinação ativa (5\to4);
- aresta ((4,6)), em `delta=-17/3`: inclinação ativa (7\to4).

Ambas satisfazem a monotonicidade prevista. As outras 16 arestas não apresentam mudanças secundárias no domínio analisado.

## Auditoria automatizada

- Verificador: `scripts/verify_stage583cz3ah7_467_monotonicity_audit.py`
- Testes: `scripts/tests/test_stage583cz3ah7_467_monotonicity_audit.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-467.yml`

O verificador importa a enumeração exata AH.466 e examina as inclinações ativas nas células abertas e nos limites laterais dos eventos. Usa aritmética racional e falha se detectar aumento de inclinação.

## Limites epistemológicos

A conclusão é sobre envelopes de escores secundários no problema de árvores geradoras do grafo auxiliar. Não constitui invariante topológico e não permite inferir equivalência de nós ou enlaces.

## Homologação

**Homologada** na CI `50108313909`: execução do verificador, publicação do artefato e três testes unitários aprovados. Foram auditadas 18 arestas e dois eventos secundários, sem nenhuma violação de monotonicidade.
