# Etapa 583-CZ.3-AH.7.286 — conjectura do limiar linear

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Pergunta
Os limiares observados para a diferença consecutiva
\[
\Delta_k(m)=D_k(m)-D_{k-1}(m)
=\binom{m}{k}-\binom{m}{k-1}-\sum_{r=2}^{k-2}\binom{m}{r}
\]
seguem a lei (m_k=3k-3)?

## Identidade normalizada corrigida
Dividindo por (inom{m}{k-1}), usando
\[
\frac{\binom{m}{k}}{\binom{m}{k-1}}=\frac{m-k+1}{k},
\]
obtém-se
\[
\boxed{
\frac{\Delta_k(m)}{\binom{m}{k-1}}
=\frac{m-2k+1}{k}
-\sum_{r=2}^{k-2}\frac{\binom{m}{r}}{\binom{m}{k-1}}.
}
\]
O termo linear cresce estritamente com m. Para cada r<k−1, a razão (inom{m}{r}/inom{m}{k-1}) decresce estritamente para m≥k. Logo a expressão normalizada é estritamente crescente em m. Portanto, para cada k fixo, basta estabelecer os sinais nos dois inteiros consecutivos candidatos para certificar o primeiro cruzamento.

## Auditoria computacional
A aritmética inteira exata foi executada para todos os k de 3 a 500:
- (Delta_k(3k-4)leq0);
- (Delta_k(3k-3)>0).
- Em k=3, o valor no extremo inferior é zero; para os demais casos testados, é negativo.

Com a monotonicidade normalizada, esses sinais certificam computacionalmente, para cada k testado, que o primeiro inteiro com diferença positiva é (m=3k-3).

## Estatuto lógico
**Demonstrado:** identidade normalizada e monotonicidade em m para cada k fixo, no domínio indicado.  
**Verificado computacionalmente:** desigualdades de sinal nos dois pontos candidatos para k=3,...,500.  
**Conjectura geral:** para todo inteiro k≥3, os sinais de fronteira são (Delta_k(3k-4)leq0<Delta_k(3k-3)), e portanto (m_k=3k-3). A varredura finita não prova as desigualdades para todos os k.  
**Em aberto:** demonstração analítica uniforme das duas desigualdades de fronteira; implicações para os lemas estruturais herdados; atingibilidade, sharpness, optimalidade e novidade.

## Correção de auditoria das etapas AH.7.284 e AH.7.285
Foi identificada e corrigida uma omissão de (-1) nas fórmulas normalizadas anteriormente registradas. As expressões corretas são:
\[
\frac{\Delta_{224}(m)}{\binom{m}{223}}
=\frac{m-447}{224}-\sum_{r=2}^{222}\frac{\binom{m}{r}}{\binom{m}{223}},
\]
\[
\frac{\Delta_{225}(m)}{\binom{m}{224}}
=\frac{m-449}{225}-\sum_{r=2}^{223}\frac{\binom{m}{r}}{\binom{m}{224}}.
\]
Os limiares e os valores de (Delta) previamente calculados não mudam. A monotonicidade permanece verdadeira, pois o termo linear corrigido também cresce estritamente. Scripts, diários e testes AH.7.284/AH.7.285 foram atualizados para explicitar e testar a identidade correta. As respectivas CIs de correção devem concluir antes de considerar a auditoria revisada integralmente homologada.

## Artefatos
- `scripts/analyze_stage583cz3ah7_286_threshold_conjecture.py`
- `scripts/tests/test_stage583cz3ah7_286_threshold_conjecture.py`
- `.github/workflows/verify-stage583cz3ah7-286.yml`
- Certificado: `artifacts/ah7286-threshold-conjecture.json`

Cinco testes cobrem a varredura dos sinais, identidade normalizada, monotonicidade por produtos cruzados, caso de fronteira k=3 e escopo do certificado.

## Limites
O certificado não é prova uniforme para todos os k e não demonstra qualquer extensão de lemas estruturais, atingibilidade, sharpness, optimalidade ou novidade.

## CI AH.7.286
- [Execução final](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50010122949) — sucesso; cinco testes, certificado gerado e enviado.
- Artefato: `ah7286-threshold-conjecture` (ID `17095316334`); digest SHA-256: `e6f5e70c05eced663866a939df9579cf0a1bafa1f7ae504e505d177621ecf31c`.
- Commit auditado: `08d272ce450311efde57797b09211d563553deec`.

## Atualização de estatuto — AH.7.287
A conjectura (m_k=3k-3) foi promovida a teorema para todo inteiro (k\geq3) pela demonstração analítica registrada em `etapa-583cz3ah7-287-demonstracao-limiar-linear-2026-12-17.md`. A verificação computacional finita da AH.7.286 permanece como evidência histórica, não como fundamento da prova universal.
