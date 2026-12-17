# Etapa 583-CZ.3-AH.7.244 — obstrução no nível dos conjuntos de 184 elementos

**Data:** 17/12/2026  
**Estado:** homologada computacionalmente; conclusão matemática estrutural permanece condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
vale
\[
D_{184}-D_{183}
=\binom m{184}-\binom m{183}-\sum_{r=2}^{182}\binom mr.
\]

A diferença é negativa para todo inteiro admissível \(184\le m\le548\), e positiva em \(m=549\). Assim,
\[
\boxed{m_{\min}=549}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{183}\), o termo principal \((m-183)/184\) é estritamente crescente, enquanto cada razão \(\binom mr/\binom m{183}\), para \(r<183\), é estritamente decrescente. A auditoria verifica por multiplicação cruzada inteira as transições de \(m=549\) a \(561\).

## Limite condicional

Sob validade dos lemas estruturais herdados,
\[
\mu(G)\le\max\{2^m-D_{184},3\cdot2^{m-2}\},\qquad m\ge549.
\]
Em \(m=549\), o limite calculado é
\[
1842755090244893070524426835426831795074240942820663041771751569700310616363466868365534352146349496909046279381646490204010045173779020860444913843962607133843648571.
\]

## Escopo

Os testes e a CI validam a aritmética inteira implementada e o certificado finito. Não demonstram a extensão dos lemas estruturais a \(k=184\), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.

## Homologação computacional

- Workflow: [execução 49996886088](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49996886088).
- Job `audit-ah7-244`: `154113568295`, concluído com sucesso.
- Os cinco testes de aritmética exata passaram; geração e upload do certificado aprovados.
- Artefato: `ah7244-184set-obstruction`, ID `17089761173`.
- SHA-256: `88b75131d1c03e1fdd34fbb3185dabf69845311980e9749bf9bd2663b2a90c53`.

A homologação certifica a execução computacional descrita nesta etapa; não substitui a prova dos lemas estruturais mencionados acima.
