# Etapa 583-CZ.3-AH.7.249 — obstrução no nível dos conjuntos de 189 elementos

**Data:** 17/12/2026  
**Estado:** homologada computacionalmente; conclusão matemática estrutural permanece condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{189}-D_{188}
=\binom m{189}-\binom m{188}-\sum_{r=2}^{187}\binom mr.
\]

A diferença é negativa para todo inteiro admissível \(189\le m\le563\), e positiva em \(m=564\). Portanto,
\[
\boxed{m_{\min}=564}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{188}\), o termo principal \((m-188)/189\) cresce estritamente, enquanto cada razão \(\binom mr/\binom m{188}\), para \(r<188\), decresce estritamente. A auditoria verifica por multiplicação cruzada inteira as transições de \(m=564\) a \(576\).

## Limite condicional

Sob validade dos lemas estruturais herdados,
\[
\mu(G)\le\max\{2^m-D_{189},3\cdot2^{m-2}\},\qquad m\ge564.
\]
Em \(m=564\), o limite calculado é
\[
60383398797144659371882460716613647931732275017172474787007069444627635710962155200137781636256780080667666127889186172220429622138773835434276309286330200641357975634760.
\]

## Escopo

Os testes e a CI verificam a aritmética inteira implementada e o certificado finito. Não demonstram a extensão dos lemas estruturais a \(k=189\), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.

## Homologação computacional

- Workflow: [execução 49997709181](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49997709181).
- Job `audit-ah7-249`: `154116219005`, concluído com sucesso.
- Cinco testes passaram; geração e upload do certificado aprovados.
- Artefato: `ah7249-189set-obstruction`, ID `17088943907`.
- SHA-256: `e618d604d400dfa9281c39b40d9ee079ff29aea144adb59385ace8c5004de180`.

A homologação certifica a execução computacional descrita nesta etapa; não substitui a prova dos lemas estruturais.
