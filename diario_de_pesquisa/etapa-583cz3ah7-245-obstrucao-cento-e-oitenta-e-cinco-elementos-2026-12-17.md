# Etapa 583-CZ.3-AH.7.245 — obstrução no nível dos conjuntos de 185 elementos

**Data:** 17/12/2026  
**Estado:** homologada computacionalmente; conclusão matemática estrutural permanece condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
vale
\[
D_{185}-D_{184}
=\binom m{185}-\binom m{184}-\sum_{r=2}^{183}\binom mr.
\]

A diferença é negativa para todo inteiro admissível \(185\le m\le551\), e positiva em \(m=552\). Assim,
\[
\boxed{m_{\min}=552}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{184}\), o termo principal \((m-184)/185\) é estritamente crescente, enquanto cada razão \(\binom mr/\binom m{184}\), para \(r<184\), é estritamente decrescente. A auditoria verifica por multiplicação cruzada inteira as transições de \(m=552\) a \(564\).

## Limite condicional

Sob validade dos lemas estruturais herdados,
\[
\mu(G)\le\max\{2^m-D_{185},3\cdot2^{m-2}\},\qquad m\ge552.
\]
Em \(m=552\), o limite calculado é
\[
14742040721959144782773214178854513534453864389801593125243048267924638335896068327142402601457183234321025755398340149947579363100537477077109725205030539784074475696.
\]

## Escopo

Os testes e a CI validam a aritmética inteira implementada e o certificado finito. Não demonstram a extensão dos lemas estruturais a \(k=185\), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.

## Homologação computacional

- Workflow: [execução 49997041220](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49997041220).
- Job `audit-ah7-245`: `154114070193`, concluído com sucesso.
- Cinco testes passaram; geração e upload do certificado aprovados.
- Artefato: `ah7245-185set-obstruction`, ID `17089059781`.
- SHA-256: `84485ea8de6955105dca85220b479eb75b7a239134f1e5f1f3d599ef2b8e9086`.

A homologação certifica a execução computacional descrita nesta etapa; não substitui a prova dos lemas estruturais.
