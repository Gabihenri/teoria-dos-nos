# Etapa 583-CZ.3-AH.7.77 — obstrução no nível dos conjuntos de dezessete elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Configuração

Considere m geradores não unitários sobre universo L, |L|=m. Denote por g2,...,g17 as quantidades de geradores distintos dos tamanhos 2,...,17; q=g2 e a=g2+...+g16.

## 2. Lema estrutural para conjuntos de dezessete elementos

Seja A um conjunto de dezessete elementos gerado por uma subfamília mínima de geradores, todos com pelo menos dois elementos. Cada gerador selecionado tem um elemento privado, não contido nos demais; esses privados são distintos. Logo a subfamília tem no máximo dezesseis membros. Se há exatamente dezesseis, há dezesseis privados e um único elemento restante. Cada gerador precisa conter esse elemento restante e seu privado; portanto, os dezesseis geradores são pares formando uma estrela.

Consequentemente:
\[
N_{17}\le g_{17}+\sum_{r=2}^{15}\binom ar+\binom q{16}.
\]
Os casos com 2 a 15 geradores são majorados pelo número de subfamílias; o caso de dezesseis geradores é exclusivamente a estrela de dezesseis pares.

## 3. Déficit acumulado

Para k=3,...,17:
\[
N_k\le g_k+\sum_{r=2}^{k-2}\binom{a_{k-1}}r+\binom q{k-1},
\qquad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Agregando os níveis 1 a 17 e usando \(g_2+\cdots+g_{17}\le m\):
\[
\boxed{
\begin{aligned}
D_{17}\ge {}&
\binom m{17}-\binom m{15}-2\binom m{14}
-3\binom m{13}-4\binom m{12}\
&-5\binom m{11}-6\binom m{10}
-7\binom m9-8\binom m8-9\binom m7\
&-10\binom m6-11\binom m5-12\binom m4
-13\binom m3-14\binom m2.
\end{aligned}
}
\]
Este é um limite inferior para o déficit na classe sem geradores unitários, não uma contagem exata.

## 4. Limiar de melhora sobre AH.7.76

\[
D_{17}-D_{16}=\binom m{17}-\sum_{r=2}^{16}\binom mr.
\]
Em m=47, a diferença é −72.579.728.004; em m=48, é +120.116.886.727. Cada razão \(\binom mr/\binom m{17}\), r<17, decresce com m. Portanto, m=48 é o primeiro limiar de melhora.

Para m≥48, sem geradores unitários:
\[
\boxed{\mu(G)\le2^m-D_{17}.}
\]
Com geradores unitários, permanece \(\mu\le3\cdot2^{m-2}\). Logo:
\[
\boxed{\mu(G)\le\max\{2^m-D_{17},3\cdot2^{m-2}\},\quad m\ge48.}
\]

## 5. Valores do limite universal

| m | déficit D17 | limite sem unitários | limite com unitários | universal |
|---:|---:|---:|---:|---:|
| 48 | 1.161.275.649.568 | 280.313.701.061.088 | 211.106.232.532.992 | 280.313.701.061.088 |
| 49 | 2.202.434.411.737 | 560.747.519.009.575 | 422.212.465.065.984 | 560.747.519.009.575 |
| 50 | 3.899.358.706.600 | 1.122.000.548.136.024 | 844.424.930.131.968 | 1.122.000.548.136.024 |
| 51 | 6.590.749.592.350 | 2.245.209.064.092.898 | 1.688.849.860.263.936 | 2.245.209.064.092.898 |
| 52 | 10.765.563.543.736 | 4.492.834.063.826.760 | 3.377.699.720.527.872 | 4.492.834.063.826.760 |

São limites superiores, não máximos atingidos.

## 6. Auditoria

O script enumera vetores inteiros não negativos (g2,...,g17) com soma ≤m e verifica a desigualdade agregada. A CI está configurada para m=9 e m=10:
\[
\binom{25}{16}+\binom{26}{16}
=2.042.975+5.311.735=7.354.710
\]
vetores.

A auditoria finita não substitui o argumento estrutural geral; ela confere a implementação da contagem nos parâmetros examinados. Não há alegação de sharpness nem classificação de extremizadores.\n\n**Homologação CI:** workflow run `49945587480`, conclusão `success`; testes, auditoria e upload aprovados. Foram auditados 7.354.710 vetores. Artefato `17066887472`, SHA-256 `7fd48497a10cbb15e880bd9cd615ed17258112e0c6b07fba2b17f1a0ae2665a5`.

## 7. Arquivos

- `scripts/analyze_stage583cz3ah7_77_septendecuple_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_77_septendecuple_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-77.yml`
- certificado: `artifacts/ah777-septendecuple-obstruction.json`

**Conclusão:** o caso excepcional de dezesseis geradores é uma estrela de dezesseis pares; a obstrução do nível 17 melhora AH.7.76 a partir de m=48. Etapa homologada.
