# Etapa 583-CZ.3-AH.7.192 — obstrução no nível dos conjuntos de 132 elementos

**Data:** 17/12/2026  
**Estado:** CI 49987017642 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{132}-D_{131}
=\binom m{132}-\binom m{131}-\sum_{r=2}^{129}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=390,391,392) e positivo em (m=393). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=393}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{131}\), o termo principal é
\[
\frac{\binom m{132}}{\binom m{131}}=\frac{m-131}{132},
\]
estritamente crescente. Para todo (r<131), \(\binom mr/\binom m{131}\) decresce estritamente. O verificador testa a desigualdade por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=132), então
\[
\mu(G)\le\max\{2^m-D_{132},3\cdot2^{m-2}\},\qquad m\ge393.
\]
Em (m=393), o lado direito é
\[
20173827172533770884367759033077375702886586753739131811330491701722339924511849774141726457273316222963685242890929344.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_192_132set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_192_132set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-192.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=132), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI: [run 49987017642](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49987017642), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17085433144`, SHA-256 `80c6f43032d905eaee34bdf7497965bc3295ee4c56de9258b599d96c549c304d`.
