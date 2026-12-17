# Etapa 583-CZ.3-AH.7.212 — obstrução no nível dos conjuntos de 152 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{152}-D_{151}
=\binom m{152}-\binom m{151}-\sum_{r=2}^{149}\binom mr.
\]

A avaliação exata é negativa em \(m=450,451,452\) e positiva em \(m=453\). Assim, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=453}.
\]
A regularidade observada de incremento três nos limiares persiste nesta etapa; isso é um padrão computacional, não uma prova para todos os \(k\).

## Monotonicidade normalizada

Após divisão por \(\binom m{151}\), o termo principal é \((m-151)/152\), crescente; as razões \(\binom mr/\binom m{151}\), \(r<151\), decrescem. O código verifica a desigualdade por multiplicação cruzada inteira em \(m=453,\ldots,465\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{152},3\cdot2^{m-2}\},\qquad m\ge453.
\]
Em \(m=453\), o limite é
\[
23258839177458781985672991224064617299258160922815071719446210579998343512089455219081342430832658805875186074030244452345150476974493379.
\]

## Auditoria e limites

O analisador e cinco testes auditam fronteiras, diferenças inteiras, limiar, monotonicidade e limite condicional. A CI verifica código e aritmética, não prova a extensão dos lemas estruturais a \(k=152\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Diagnóstico da primeira execução de CI

A primeira execução (\`49990779031\`) encontrou um erro no próprio teste de fronteira: o intervalo da soma de referência excluía indevidamente o termo \(r=150\). A implementação de \(D_{152}\) e os testes de diferenças, limiar, monotonicidade e limite passaram. O teste foi corrigido para incluir o extremo superior correto; a execução de CI precisa ser repetida antes de homologar esta etapa.


## Resultado da reexecução da CI

Após a correção do extremo superior no teste de fronteira, a execução de repetição foi concluída com sucesso:

- Workflow run: [49990917687](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49990917687) — \`completed/success\`.
- Job: \`154094105627\` — cinco testes, geração do certificado e upload concluídos.
- Artefato: \`ah7212-152set-obstruction\` (ID \`17087620086\`).
- SHA-256: \`ec60359dac05568f8d57afc509d37def72a751ce20a9336f7a311e6e99e1b662\`.

A primeira execução falhou exclusivamente no teste de fronteira com intervalo de soma incompleto; a implementação do déficit e os outros quatro testes passaram. A versão corrigida passou integralmente. A aprovação valida código e aritmética, não os lemas estruturais condicionantes.
