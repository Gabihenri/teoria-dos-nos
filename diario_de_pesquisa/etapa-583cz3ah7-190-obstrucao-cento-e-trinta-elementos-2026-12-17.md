# Etapa 583-CZ.3-AH.7.190 — obstrução no nível dos conjuntos de 130 elementos

**Data:** 17/12/2026  
**Estado:** CI 49986732258 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{130}-D_{129}
=\binom m{130}-\binom m{129}-\sum_{r=2}^{127}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=384,385,386) e positivo em (m=387). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=387}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{129}\), o termo principal é
\[
\frac{\binom m{130}}{\binom m{129}}=\frac{m-129}{130},
\]
estritamente crescente. Para todo (r<129), \(\binom mr/\binom m{129}\) decresce estritamente. O verificador testa a desigualdade por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=130), então
\[
\mu(G)\le\max\{2^m-D_{130},3\cdot2^{m-2}\},\qquad m\ge387.
\]
Em (m=387), o lado direito é
\[
315216049570702836210107495651315509904511265463733543778841583329680497229935325552747434229316103075722458925868341.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_190_130set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_190_130set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-190.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=130), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI: [run 49986732258](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49986732258), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17083824366`, SHA-256 `96b01a55656ea4cbe6e31d7de97bcd56cd5f30e5d433b905b24e2a45abe15828`.
