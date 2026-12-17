# Etapa 583-CZ.3-AH.7.259 — obstrução no nível dos conjuntos de 199 elementos

**Data:** 17/12/2026  
**Estado:** implementação e auditoria exata preparadas; homologação computacional pendente; conclusão estrutural permanece condicional.

## Diferença consecutiva

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{199}(m)-D_{198}(m)
=\binom m{199}-\binom m{198}-\sum_{r=2}^{197}\binom mr.
\]

A auditoria inteira identifica:
\[
\Delta_{199}(m)<0\quad(199\le m\le593),\qquad
\Delta_{199}(594)>0.
\]
Logo, o primeiro limiar positivo é \(m=594\).

## Monotonicidade normalizada

\[
\frac{\Delta_{199}(m)}{\binom m{198}}
=\frac{m-198}{199}
-\sum_{r=2}^{197}\frac{\binom mr}{\binom m{198}}.
\]
O termo principal cresce estritamente; cada razão da soma decresce estritamente. A desigualdade normalizada é verificada por multiplicação cruzada inteira em uma janela de transições.

## Limite condicional

Sob extensão válida dos lemas estruturais herdados:
\[
\mu(G)\le\max\{2^m-D_{199}(m),3\cdot2^{m-2}\},\qquad m\ge594.
\]
No limiar:
- \(D_{199}(594)=412927676008964930881642202899211413031727774177241073220421148414375037197789377570187777008155876519316883934231281972629849802987375184351671520315528576493008\).
- Limite condicional: \(64836180763765514563828696861209462102927269479576663530704371599175376957905541373120385442009119215565314970145698311658040301322027016555882616295655498258659445362620009814576\).

## Protocolo computacional

- Verificador: `scripts/analyze_stage583cz3ah7_259_199set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_259_199set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-259.yml`.
- Cinco testes: definição do déficit, identidade da diferença, limiar positivo exaustivo, monotonicidade por produtos cruzados e domínio do limite condicional.

## Escopo e ressalvas

A CI verifica a implementação e a aritmética inteira codificada. Não prova a extensão dos lemas estruturais para 199 elementos, nem atingibilidade, optimalidade, classificação de casos de igualdade ou novidade. Nenhuma conclusão topológica adicional é inferida automaticamente.

## Homologação

Aguardar CI, artefato, identificador da execução e digest SHA-256 antes de marcar a etapa como homologada.
