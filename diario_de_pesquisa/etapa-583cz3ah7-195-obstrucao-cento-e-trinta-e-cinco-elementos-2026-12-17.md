# Etapa 583-CZ.3-AH.7.195 — obstrução no nível dos conjuntos de 135 elementos

**Data:** 17/12/2026  
**Estado:** auditoria inicial aprovada; certificado JSON corrigido para terminar com newline real e reexecutar CI sobre a versão corrigida. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{135}-D_{134}
=\binom m{135}-\binom m{134}-\sum_{r=2}^{132}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=399,400,401) e positivo em (m=402). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=402}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{134}\), o termo principal é
\[
\frac{\binom m{135}}{\binom m{134}}=\frac{m-134}{135},
\]
estritamente crescente; para (r<134), \(\binom mr/\binom m{134}\) decresce estritamente. O código verifica a desigualdade por multiplicação cruzada inteira para (m=402,\ldots,414).

## Limite condicional

Sob validade dos lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton —,
\[
\mu(G)\le\max\{2^m-D_{135},3\cdot2^{m-2}\},\qquad m\ge402.
\]
Em (m=402), o lado direito é
\[
10328999512341614126368933676545070362173265638961982129437375635683686340220182469342173839754472162287709319562588154684.
\]

## Auditoria computacional

Analisador: `scripts/analyze_stage583cz3ah7_195_135set_obstruction.py`.  
Testes: `scripts/tests/test_stage583cz3ah7_195_135set_obstruction.py`.  
Workflow: `.github/workflows/verify-stage583cz3ah7-195.yml`.  
Cinco testes cobrem fronteiras, diferenças inteiras, limiar, monotonicidade e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=135), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.
