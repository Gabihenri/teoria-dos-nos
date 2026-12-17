# Etapa 583-CZ.3-AH.7.264 — obstrução no nível dos conjuntos de 204 elementos

**Data:** 17/12/2026  
**Estado:** implementação e auditoria exata preparadas; homologação computacional pendente; conclusão estrutural permanece condicional.

## Diferença consecutiva

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{204}(m)-D_{203}(m)
=\binom m{204}-\binom m{203}-\sum_{r=2}^{202}\binom mr.
\]

A auditoria inteira identifica:
\[
\Delta_{204}(m)<0\quad(204\le m\le608),\qquad
\Delta_{204}(609)>0.
\]
Logo, o primeiro limiar positivo é \(m=609\).

## Monotonicidade normalizada

\[
\frac{\Delta_{204}(m)}{\binom m{203}}
=\frac{m-203}{204}
-\sum_{r=2}^{202}\frac{\binom mr}{\binom m{203}}.
\]
O termo principal cresce estritamente; cada razão da soma decresce estritamente. A desigualdade normalizada também é verificada por multiplicação cruzada inteira para as transições \(m=609,\ldots,624\).

## Limite condicional

Sob extensão válida dos lemas estruturais herdados:
\[
\mu(G)\le\max\{2^m-D_{204}(m),3\cdot2^{m-2}\},\qquad m\ge609.
\]
No limiar:
- \(\Delta_{204}(609)=694992003763967395505462235279497929290882326298825099015731969601668487538487586790062216770776281029362293989224573539723549952617677646094635117248991907603162106\).
- \(D_{204}(609)=5584035659802178731268544357844844568426809189055126197246649331761948883724031196125694041235573437637409769045322677791776142533478384791763017724080142902356967745\).
- Limite condicional: \(2124551971267068389174317166407695778049828113063283124370967363746488042196759639194701125336885946549863276709412566423976548305288151165861937381587964616012307359261429973769944767\).

## Protocolo computacional

- Verificador: `scripts/analyze_stage583cz3ah7_264_204set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_264_204set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-264.yml`.
- Cinco testes: definição do déficit, identidade da diferença, limiar positivo exaustivo, monotonicidade por produtos cruzados e domínio do limite condicional.

## Escopo e ressalvas

A CI verifica a implementação e a aritmética inteira codificada. Não prova a extensão dos lemas estruturais para 204 elementos, nem atingibilidade, optimalidade, classificação de casos de igualdade ou novidade. Nenhuma conclusão topológica adicional é inferida automaticamente.

## Homologação

Aguardar CI, artefato, identificador da execução e digest SHA-256 antes de marcar a etapa como homologada.
