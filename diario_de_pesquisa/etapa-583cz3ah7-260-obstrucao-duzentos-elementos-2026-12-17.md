# Etapa 583-CZ.3-AH.7.260 — obstrução no nível dos conjuntos de 200 elementos

**Data:** 17/12/2026  
**Estado:** homologada computacionalmente; conclusão estrutural permanece condicional.

## Diferença consecutiva

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{200}(m)-D_{199}(m)
=\binom m{200}-\binom m{199}-\sum_{r=2}^{198}\binom mr.
\]

A auditoria inteira identifica:
\[
\Delta_{200}(m)<0\quad(200\le m\le596),\qquad
\Delta_{200}(597)>0.
\]
Logo, o primeiro limiar positivo é \(m=597\).

## Monotonicidade normalizada

\[
\frac{\Delta_{200}(m)}{\binom m{199}}
=\frac{m-199}{200}
-\sum_{r=2}^{198}\frac{\binom mr}{\binom m{199}}.
\]
O termo principal cresce estritamente; cada razão da soma decresce estritamente. A desigualdade normalizada também é verificada por multiplicação cruzada inteira para as transições \(m=597,\ldots,611\).

## Limite condicional

Sob extensão válida dos lemas estruturais herdados:
\[
\mu(G)\le\max\{2^m-D_{200}(m),3\cdot2^{m-2}\},\qquad m\ge597.
\]
No limiar:
- \(\Delta_{200}(597)=344380377614744854473111286140247052665816863957694472250170533251961843722227617598882616439358983356028617884283213905953799151112698864151558899618232226356958\).
- \(D_{200}(597)=276731956125222190272522103643433712748837774177241073220421148414375037197789377570187777008155876519316883934231281972629849802987375184351671520315528576493008\).
- Limite condicional: \(518689446110124117046731421709173241151334742595967485011082360892687983725720649350351256932144007849445833850388817548740613237101393995325510872546998816552465445387481755101955\).

## Protocolo computacional

- Verificador: `scripts/analyze_stage583cz3ah7_260_200set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_260_200set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-260.yml`.
- Cinco testes: definição do déficit, identidade da diferença, limiar positivo exaustivo, monotonicidade por produtos cruzados e domínio do limite condicional.

## Escopo e ressalvas

A CI verifica a implementação e a aritmética inteira codificada. Não prova a extensão dos lemas estruturais para 200 elementos, nem atingibilidade, optimalidade, classificação de casos de igualdade ou novidade. Nenhuma conclusão topológica adicional é inferida automaticamente.

## Homologação

Aguardar CI, artefato, identificador da execução e digest SHA-256 antes de marcar a etapa como homologada.

## Homologação computacional

- Execução principal: [CI 50000350647](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50000350647): **completed / success**.
- Execução de validação após o registro do diário e índice: [CI 50000356229](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50000356229): **completed / success**.
- Cinco testes aprovados; certificado JSON gerado e artefato carregado nas duas execuções.
- Artefatos: `ah7260-200set-obstruction`, IDs `17089948326` e `17091430526`.
- SHA-256 da execução principal: `42d539f0305d117798369f7e1164fd3bddbad52da777c1b9af0002a4549a64b4`.
- SHA-256 da execução de validação: `4748be48e23c59602f0473298096ba9a0ec82a531fe334c34752c2114b813842`.

A homologação certifica os testes e o cálculo exato implementado; não substitui a prova da extensão dos lemas estruturais.
