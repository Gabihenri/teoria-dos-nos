# Etapa 583-CZ.3-AH.7.79 — obstrução no nível dos conjuntos de dezenove elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Configuração

Considere m geradores não unitários sobre universo L, |L|=m. Denote por g2,...,g19 as quantidades de geradores distintos dos tamanhos 2,...,19; q=g2 e a=g2+...+g18.

## 2. Lema estrutural para conjuntos de dezenove elementos

Seja A um conjunto de dezenove elementos gerado por uma subfamília mínima de geradores, todos com pelo menos dois elementos. Cada gerador selecionado tem um elemento privado, não contido nos demais; esses privados são distintos. Logo a subfamília tem no máximo dezoito membros. Se há exatamente dezoito, há dezoito privados e um único elemento restante. Cada gerador precisa conter esse elemento restante e seu privado; portanto, os dezoito geradores são pares formando uma estrela.

Consequentemente:
\[
N_{19}\le g_{19}+\sum_{r=2}^{17}\binom ar+\binom q{18}.
\]
Os casos com 2 a 17 geradores são majorados pelo número de subfamílias; o caso de dezoito geradores é exclusivamente a estrela de dezoito pares.

## 3. Déficit acumulado

Para k=3,...,19:
\[
N_k\le g_k+\sum_{r=2}^{k-2}\binom{a_{k-1}}r+\binom q{k-1},
\qquad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Agregando os níveis 1 a 19 e usando \(g_2+\cdots+g_{19}\le m\):
\[
\boxed{
\begin{aligned}
D_{19}\ge{}&
\binom m{19}-\binom m{17}-2\binom m{16}
-3\binom m{15}-4\binom m{14}\
&-5\binom m{13}-6\binom m{12}
-7\binom m{11}-8\binom m{10}
-9\binom m9-10\binom m8\
&-11\binom m7-12\binom m6-13\binom m5
-14\binom m4-15\binom m3-16\binom m2.
\end{aligned}
}
\]
Este é um limite inferior para o déficit na classe sem geradores unitários, não uma contagem exata.

## 4. Limiar de melhora sobre AH.7.78

\[
D_{19}-D_{18}=\binom m{19}-\sum_{r=2}^{18}\binom mr.
\]
Em m=53, a razão da soma pelo termo principal é
\[
\frac{\sum_{r=2}^{18}\binom{53}{r}}{\binom{53}{19}}
=\frac{1147496691709}{1122946772675}>1.
\]
Em m=54, essa razão é
\[
\frac{\sum_{r=2}^{18}\binom{54}{r}}{\binom{54}{19}}
=\frac{30367454177}{31217053140}<1.
\]
Cada razão \(\binom mr/\binom m{19}\), r<19, decresce com m. Portanto, m=54 é o primeiro limiar de melhora. A diferença D19−D18 é −2.602.291.417.604 em m=53 e +4.998.190.699.329 em m=54.

Para m≥54, sem geradores unitários:
\[
\boxed{\mu(G)\le2^m-D_{19}.}
\]
Com geradores unitários, permanece \(\mu\le3\cdot2^{m-2}\). Logo:
\[
\boxed{\mu(G)\le\max\{2^m-D_{19},3\cdot2^{m-2}\},\quad m\ge54.}
\]

## 5. Valores do limite universal

| m | déficit D19 | limite sem unitários | limite com unitários | universal |
|---:|---:|---:|---:|---:|
| 54 | 46.841.245.518.780 | 17.967.557.263.963.204 | 13.510.798.882.111.488 | 17.967.557.263.963.204 |
| 55 | 88.684.300.337.367 | 35.940.112.718.626.601 | 27.021.597.764.222.976 | 35.940.112.718.626.601 |
| 56 | 157.169.445.740.660 | 71.900.424.592.187.276 | 54.043.195.528.445.952 | 71.900.424.592.187.276 |
| 57 | 266.357.439.122.166 | 143.848.830.636.733.706 | 108.086.391.056.891.904 | 143.848.830.636.733.706 |
| 58 | 436.751.973.526.960 | 287.793.624.178.184.784 | 216.172.782.113.783.808 | 287.793.624.178.184.784 |

São limites superiores, não máximos atingidos.

## 6. Auditoria

O script enumera vetores inteiros não negativos (g2,...,g19) com soma ≤m e verifica a desigualdade agregada. A CI está configurada para m=7 e m=8:
\[
\binom{25}{18}+\binom{26}{18}
=480.700+1.562.275=2.042.975
\]
vetores.

A auditoria finita não substitui o argumento estrutural geral; ela confere a implementação da contagem nos parâmetros examinados. Não há alegação de sharpness nem classificação de extremizadores.\n\n**Homologação CI:** workflow run `49946186093`, conclusão `success`; testes, auditoria e upload aprovados. Foram auditados 2.042.975 vetores (m=7: 480.700; m=8: 1.562.275). Artefato `17067348087`, SHA-256 `9d47ab72c3e771c2cd930d892fc716a4c4663616bb5cfe58ace5e61724dec9f0`.

## 7. Arquivos

- `scripts/analyze_stage583cz3ah7_79_nonodecuple_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_79_nonodecuple_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-79.yml`
- certificado: `artifacts/ah779-nonodecuple-obstruction.json`

**Conclusão:** o caso excepcional de dezoito geradores é uma estrela de dezoito pares; a obstrução do nível 19 melhora AH.7.78 a partir de m=54. Etapa homologada.
