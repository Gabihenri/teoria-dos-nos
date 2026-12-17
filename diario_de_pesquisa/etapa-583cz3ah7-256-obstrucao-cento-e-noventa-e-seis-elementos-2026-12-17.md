# Etapa 583-CZ.3-AH.7.256 — obstrução no nível dos conjuntos de 196 elementos

**Data:** 17/12/2026  
**Estado:** homologada computacionalmente; conclusão estrutural permanece condicional.

## Diferença consecutiva

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{196}(m)-D_{195}(m)
=\binom m{196}-\binom m{195}-\sum_{r=2}^{194}\binom mr.
\]

A auditoria inteira identifica:
\[
\Delta_{196}(m)<0\quad(196\le m\le584),\qquad
\Delta_{196}(585)>0.
\]
Logo, o primeiro limiar positivo é \(m=585\).

## Monotonicidade normalizada

\[
\frac{\Delta_{196}(m)}{\binom m{195}}
=\frac{m-195}{196}
-\sum_{r=2}^{194}\frac{\binom mr}{\binom m{195}}.
\]
O termo principal cresce estritamente; cada razão da soma decresce estritamente. O verificador confirma a desigualdade por multiplicação cruzada inteira em uma janela de transições, além da demonstração algébrica geral da monotonicidade.

## Limite condicional

Sob extensão válida dos lemas estruturais herdados:
\[
\mu(G)\le\max\{2^m-D_{196}(m),3\cdot2^{m-2}\},\qquad m\ge585.
\]
No limiar, o valor exato é calculado pelo certificado gerado pelo script.

## Protocolo computacional

- Verificador: `scripts/analyze_stage583cz3ah7_256_196set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_256_196set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-256.yml`.
- Cinco testes: definição do déficit, identidade da diferença, limiar positivo exaustivo, monotonicidade por produtos cruzados e domínio do limite condicional.

## Escopo e ressalvas

A CI verifica a implementação e a aritmética inteira codificada. Não prova a extensão dos lemas estruturais para 196 elementos, nem atingibilidade, optimalidade, classificação de casos de igualdade ou novidade. Nenhuma conclusão topológica adicional é inferida automaticamente.

## Homologação

Aguardar CI, artefato, identificador da execução e digest SHA-256 antes de marcar a etapa como homologada.

## Homologação computacional

- Execução principal: [CI 49999461583](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49999461583), job `154121953009`: **completed / success**.
- Execução de validação após o registro do diário: [CI 49999466822](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49999466822), job `154121970242`: **completed / success**.
- Cinco testes aprovados; certificado JSON gerado e artefato carregado.
- Artefato: `ah7256-196set-obstruction`, ID `17090955568`.
- SHA-256 do ZIP da execução principal: `a79a3dfe8abf25b03ecb82345d8922ab01226f2befae6133c73b3d0b966500eb`.
- SHA-256 do ZIP da execução de validação: `53bdc965fcb024394c458993e8d8fbda66f2aacde0200e4ec2cf1ce588764b2d`.

A homologação certifica os testes e o cálculo exato implementado; não substitui a prova da extensão dos lemas estruturais.
