# Etapa 583-CZ.3-AH.7.262 — obstrução no nível dos conjuntos de 202 elementos

**Data:** 17/12/2026  
**Estado:** homologada computacionalmente; conclusão estrutural permanece condicional.

## Diferença consecutiva

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{202}(m)-D_{201}(m)
=\binom m{202}-\binom m{201}-\sum_{r=2}^{200}\binom mr.
\]

A auditoria inteira identifica:
\[
\Delta_{202}(m)<0\quad(202\le m\le602),\qquad
\Delta_{202}(603)>0.
\]
Logo, o primeiro limiar positivo é \(m=603\).

## Monotonicidade normalizada

\[
\frac{\Delta_{202}(m)}{\binom m{201}}
=\frac{m-201}{202}
-\sum_{r=2}^{200}\frac{\binom mr}{\binom m{201}}.
\]
O termo principal cresce estritamente; cada razão da soma decresce estritamente. A desigualdade normalizada também é verificada por multiplicação cruzada inteira para as transições \(m=603,\ldots,618\).

## Limite condicional

Sob extensão válida dos lemas estruturais herdados:
\[
\mu(G)\le\max\{2^m-D_{202}(m),3\cdot2^{m-2}\},\qquad m\ge603.
\]
No limiar:
- \(\Delta_{202}(603)=15469639514238811890185878051948350520267422091774056324579980932559647265457820905456062367363492922133315077906578636131993597269565244583002833051892485575765808\).
- \(D_{202}(603)=124300968340992647777193849255698548509931626464810088042914299052822043115882369378266226148164898056570199658405573891890854239444258912572959272933526920689078793\).
- Limite condicional: \(33196124551047943543798294568536641430905720602240946690033632172715134448388966118375613275694460976039356944725508256888961550197720310572240759228652796923530181493685155500404215\).

## Protocolo computacional

- Verificador: `scripts/analyze_stage583cz3ah7_262_202set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_262_202set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-262.yml`.
- Cinco testes: definição do déficit, identidade da diferença, limiar positivo exaustivo, monotonicidade por produtos cruzados e domínio do limite condicional.

## Escopo e ressalvas

A CI verifica a implementação e a aritmética inteira codificada. Não prova a extensão dos lemas estruturais para 202 elementos, nem atingibilidade, optimalidade, classificação de casos de igualdade ou novidade. Nenhuma conclusão topológica adicional é inferida automaticamente.

## Homologação

Aguardar CI, artefato, identificador da execução e digest SHA-256 antes de marcar a etapa como homologada.

## Homologação computacional

- Execução principal: [CI 50000901465](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50000901465): **completed / success**.
- Execução de validação após o registro inicial: [CI 50000907169](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50000907169): **completed / success**.
- Cinco testes aprovados em ambas as execuções; certificado JSON gerado e artefato carregado.
- Artefatos: `ah7262-202set-obstruction`, IDs `17091191557` e `17091975592`.
- SHA-256 da execução principal: `b46b663322dfb92735ea539e61bb14f6ee06b78744a648f20906ef4c752bca7f`.
- SHA-256 da execução de validação: `a5cac1f5c62a45a82078714b105c0717a40c0569e7aeabd99944636400a18e7c`.

A homologação certifica os testes e o cálculo exato implementado; não substitui a prova da extensão dos lemas estruturais.
