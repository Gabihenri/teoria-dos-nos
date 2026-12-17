# Tabela explícita dos 16 estados de sinais de G1

**Convenção de ordem:** \((y_0,y'_0,y_{L+1},y'_{L+1})\).  
**Escopo:** partição textual; não representa uma transcrição de diagramas.

| Estado | Clasp esquerdo | Clasp direito | Classe |
|---|---|---|---|
| ++++ | iguais | iguais | bloqueado |
| +++- | iguais | opostos | II |
| ++-+ | iguais | opostos | II |
| ++-- | iguais | iguais | bloqueado |
| +-++ | opostos | iguais | I |
| +-+- | opostos | opostos | III |
| +--+ | opostos | opostos | III |
| +--- | opostos | iguais | I |
| -+++ | opostos | iguais | I |
| -++- | opostos | opostos | III |
| -+-+ | opostos | opostos | III |
| -+-- | opostos | iguais | I |
| --++ | iguais | iguais | bloqueado |
| --+- | iguais | opostos | II |
| ---+ | iguais | opostos | II |
| ---- | iguais | iguais | bloqueado |

## Contagem

- Classe I: +-++, +---, -+++, -+--.
- Classe II: +++-, ++-+, --+-, ---+.
- Classe III: +-+-, +--+, -++-, -+-+.
- Bloqueados: ++++, ++--, --++, ----.

As três classes controladas têm quatro elementos cada, totalizando doze estados. Os quatro bloqueados completam os dezesseis elementos de \(\{+,-\}^4\).

## Interpretação restrita

A tabela apenas torna auditável a classificação por igualdade/oposição dos sinais em cada clasp. Ela não determina a posição espacial dos crossings, a rotação dos semiarcos, o over/under, os sinais orientados dos crossings ou a existência de bigons. Nenhum movimento RII/R1 decorre desta tabela isoladamente.
