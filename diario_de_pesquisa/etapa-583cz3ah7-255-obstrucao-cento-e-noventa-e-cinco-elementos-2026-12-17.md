# Etapa 583-CZ.3-AH.7.255 — obstrução no nível dos conjuntos de 195 elementos

**Data:** 17/12/2026  
**Estado:** homologada computacionalmente; conclusão matemática estrutural permanece condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
a diferença consecutiva é
\[
D_{195}(m)-D_{194}(m)
=\binom m{195}-\binom m{194}-\sum_{r=2}^{193}\binom mr.
\]

A auditoria preliminar por aritmética inteira indica diferença negativa para todo inteiro admissível \(195\le m\le581\), e positiva em \(m=582\). Assim, o primeiro limiar positivo candidato é
\[
\boxed{m_{\min}=582}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{194}\), o termo principal \((m-194)/195\) cresce estritamente, enquanto cada razão \(\binom mr/\binom m{194}\), para \(r<194\), decresce estritamente. O verificador testa por multiplicação cruzada inteira as transições de \(m=582\) a \(594\).

## Limite condicional

Sob validade dos lemas estruturais herdados,
\[
\mu(G)\le\max\{2^m-D_{195},3\cdot2^{m-2}\},\qquad m\ge582.
\]
Em \(m=582\), o limite calculado é
\[
15829145694278689975093538090341149075483637682229727579853818773015039877808520875075489933272061887299384930045741378087593801045975318243082775751192712474037278106114867528.
\]

## Protocolo computacional

- Verificador: `scripts/analyze_stage583cz3ah7_255_195set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_255_195set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-255.yml`.
- Cinco testes: valores de fronteira, identidade da diferença, limiar positivo exaustivo, monotonicidade normalizada por multiplicação cruzada e limite condicional.

## Escopo e ressalvas

A implementação verifica aritmética inteira exata e propriedades finitas codificadas. Não demonstra a extensão dos lemas estruturais a \(k=195\), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional. Nenhum resultado numérico isolado deve ser apresentado como prova topológica.

## Homologação

Aguardar execução da CI e registrar o identificador do workflow, job, artefato e SHA-256 do certificado após a conclusão.

## Homologação computacional

- Workflow principal: [execução 49999150963](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49999150963), job `audit-ah7-255` (`154120933164`): **completed / success**.
- Execução adicional disparada pelo commit do workflow: [49999145119](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49999145119), job `154120915901`: **completed / success**.
- Cinco testes passaram; geração do certificado e upload aprovados.
- Artefato: `ah7255-195set-obstruction`, ID `17090207143`.
- SHA-256 do ZIP do artefato, conforme log de upload: `584bba568087f950bed8faa84ccea5107e4ef70dfd85814896d739e8ad59a1d9`.

A homologação certifica a execução computacional descrita nesta etapa; não substitui a prova dos lemas estruturais.
