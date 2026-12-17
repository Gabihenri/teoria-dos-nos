# Etapa 583-CZ.3-AH.7.80 — obstrução no nível dos conjuntos de vinte elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Configuração

Considere m geradores não unitários sobre universo L, |L|=m. Denote por g2,...,g20 as quantidades de geradores distintos dos tamanhos 2,...,20; q=g2 e a=g2+...+g19.

## 2. Lema estrutural para conjuntos de vinte elementos

Seja A um conjunto de vinte elementos gerado por uma subfamília mínima de geradores, todos com pelo menos dois elementos. Cada gerador selecionado tem um elemento privado, não contido nos demais; esses privados são distintos. Logo a subfamília tem no máximo dezenove membros. Se há exatamente dezenove, há dezenove privados e um único elemento restante. Cada gerador precisa conter esse elemento restante e seu privado; portanto, os dezenove geradores são pares formando uma estrela.

Consequentemente:
\[
N_{20}\le g_{20}+\sum_{r=2}^{18}\binom ar+\binom q{19}.
\]
Os casos com 2 a 18 geradores são majorados pelo número de subfamílias; o caso de dezenove geradores é exclusivamente a estrela de dezenove pares.

## 3. Déficit acumulado

Para k=3,...,20:
\[
N_k\le g_k+\sum_{r=2}^{k-2}\binom{a_{k-1}}r+\binom q{k-1},
\qquad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Agregando os níveis 1 a 20 e usando \(g_2+\cdots+g_{20}\le m\):
\[
\boxed{
\begin{aligned}
D_{20}\ge{}&
\binom m{20}-\binom m{18}-2\binom m{17}
-3\binom m{16}-4\binom m{15}\
&-5\binom m{14}-6\binom m{13}
-7\binom m{12}-8\binom m{11}
-9\binom m{10}-10\binom m9\
&-11\binom m8-12\binom m7
-13\binom m6-14\binom m5\
&-15\binom m4-16\binom m3-17\binom m2.
\end{aligned}
}
\]
Este é um limite inferior para o déficit na classe sem geradores unitários, não uma contagem exata.

## 4. Limiar de melhora sobre AH.7.79

\[
D_{20}-D_{19}=\binom m{20}-\sum_{r=2}^{19}\binom mr.
\]
Em m=56, a razão da soma pelo termo principal é
\[
\frac{\sum_{r=2}^{19}\binom{56}{r}}{\binom{56}{20}}
=\frac{400665253368671}{392806781081715}>1.
\]
Em m=57, essa razão é
\[
\frac{\sum_{r=2}^{19}\binom{57}{r}}{\binom{57}{20}}
=\frac{117800503392694}{121026954171123}<1.
\]
Cada razão \(\binom mr/\binom m{20}\), r<20, decresce com m. Portanto, m=57 é o primeiro limiar de melhora. A diferença D20−D19 é −15.716.944.573.912 em m=56 e +32.264.507.784.290 em m=57.

Para m≥57, sem geradores unitários:
\[
\boxed{\mu(G)\le2^m-D_{20}.}
\]
Com geradores unitários, permanece \(\mu\le3\cdot2^{m-2}\). Logo:
\[
\boxed{\mu(G)\le\max\{2^m-D_{20},3\cdot2^{m-2}\},\quad m\ge57.}
\]

## 5. Valores do limite universal

| m | déficit D20 | limite sem unitários | limite com unitários | universal |
|---:|---:|---:|---:|---:|
| 57 | 298.621.946.906.456 | 143.816.566.128.949.416 | 108.086.391.056.891.904 | 143.816.566.128.949.416 |
| 58 | 564.979.386.027.653 | 287.665.396.765.684.091 | 216.172.782.113.783.808 | 287.665.396.765.684.091 |
| 59 | 1.001.731.359.553.627 | 575.459.020.943.869.861 | 432.345.564.227.567.616 | 575.459.020.943.869.861 |
| 60 | 1.699.642.419.463.053 | 1.151.221.862.187.383.923 | 864.691.128.455.135.232 | 1.151.221.862.187.383.923 |
| 61 | 2.791.644.239.638.749 | 2.303.051.364.974.055.203 | 1.729.382.256.910.270.464 | 2.303.051.364.974.055.203 |

São limites superiores, não máximos atingidos.

## 6. Auditoria

O script enumera vetores inteiros não negativos (g2,...,g20) com soma ≤m e verifica a desigualdade agregada. A CI está configurada para m=6 e m=7:
\[
\binom{25}{19}+\binom{26}{19}
=177.100+657.800=834.900
\]
vetores.

A auditoria finita não substitui o argumento estrutural geral; ela confere a implementação da contagem nos parâmetros examinados. Não há alegação de sharpness nem classificação de extremizadores.\n\n**Homologação CI:** workflow run `49946509279`, conclusão `success`; seis testes, auditoria e upload aprovados. Foram auditados 834.900 vetores (m=6: 177.100; m=7: 657.800). Artefato `17066258834`, SHA-256 `475bcce89380fd6e67293213804ad18124b4a723db0b5daaca1bd955bf15cb3a`.

## 7. Arquivos

- `scripts/analyze_stage583cz3ah7_80_vigintuple_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_80_vigintuple_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-80.yml`
- certificado: `artifacts/ah780-vigintuple-obstruction.json`

**Conclusão:** o caso excepcional de dezenove geradores é uma estrela de dezenove pares; a obstrução do nível 20 melhora AH.7.79 a partir de m=57. Etapa homologada.
