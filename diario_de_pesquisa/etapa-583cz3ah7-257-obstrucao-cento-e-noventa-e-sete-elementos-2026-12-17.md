# Etapa 583-CZ.3-AH.7.257 — obstrução no nível dos conjuntos de 197 elementos

**Data:** 17/12/2026  
**Estado:** homologada computacionalmente; conclusão estrutural permanece condicional.

## Diferença consecutiva

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{197}(m)-D_{196}(m)
=\binom m{197}-\binom m{196}-\sum_{r=2}^{195}\binom mr.
\]

A auditoria inteira identifica:
\[
\Delta_{197}(m)<0\quad(197\le m\le587),\qquad
\Delta_{197}(588)>0.
\]
Logo, o primeiro limiar positivo é \(m=588\).

## Monotonicidade normalizada

\[
\frac{\Delta_{197}(m)}{\binom m{196}}
=\frac{m-196}{197}
-\sum_{r=2}^{195}\frac{\binom mr}{\binom m{196}}.
\]
O termo principal cresce estritamente; cada razão da soma decresce estritamente. A desigualdade normalizada é verificada também por multiplicação cruzada inteira em uma janela de transições.

## Limite condicional

Sob extensão válida dos lemas estruturais herdados:
\[
\mu(G)\le\max\{2^m-D_{197}(m),3\cdot2^{m-2}\},\qquad m\ge588.
\]
No limiar:
- \(D_{197}(588)=9194934237064843344828866000170843528242000213106780545003328010770802283810138386281316368685990630853981675146386868048120918942101233184628129610668389499112\).
- Limite condicional: \(1013065324433836162316884089031631545555032005747720168046002064649726489033026517158813694936713125996075693474971475880001516034133584907906150109196121231158291728052682161944\).

## Protocolo computacional

- Verificador: `scripts/analyze_stage583cz3ah7_257_197set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_257_197set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-257.yml`.
- Cinco testes: definição do déficit, identidade da diferença, limiar positivo exaustivo, monotonicidade por produtos cruzados e domínio do limite condicional.

## Escopo e ressalvas

A CI verifica a implementação e a aritmética inteira codificada. Não prova a extensão dos lemas estruturais para 197 elementos, nem atingibilidade, optimalidade, classificação de casos de igualdade ou novidade. Nenhuma conclusão topológica adicional é inferida automaticamente.

## Homologação

Aguardar CI, artefato, identificador da execução e digest SHA-256 antes de marcar a etapa como homologada.

## Homologação computacional

- Execução principal: [CI 49999684365](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49999684365), job `154122686242`: **completed / success**.
- Cinco testes aprovados; certificado JSON gerado e artefato carregado.
- Artefato: `ah7257-197set-obstruction`, ID `17091210199`.
- SHA-256 do ZIP: `d36173612c01e9660fc3894acb1cc2449ea3aec3f256ee132c0c2238fbc0cff4`.

A homologação certifica os testes e o cálculo exato implementado; não substitui a prova da extensão dos lemas estruturais.
