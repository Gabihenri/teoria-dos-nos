# Etapa 583-CZ.3-AH.7.78 — obstrução no nível dos conjuntos de dezoito elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Configuração

Considere m geradores não unitários sobre universo L, |L|=m. Denote por g2,...,g18 as quantidades de geradores distintos dos tamanhos 2,...,18; q=g2 e a=g2+...+g17.

## 2. Lema estrutural para conjuntos de dezoito elementos

Seja A um conjunto de dezoito elementos gerado por uma subfamília mínima de geradores, todos com pelo menos dois elementos. Cada gerador selecionado tem um elemento privado, não contido nos demais; esses privados são distintos. Logo a subfamília tem no máximo dezessete membros. Se há exatamente dezessete, há dezessete privados e um único elemento restante. Cada gerador precisa conter esse elemento restante e seu privado; portanto, os dezessete geradores são pares formando uma estrela.

Consequentemente:
\[
N_{18}\le g_{18}+\sum_{r=2}^{16}\binom ar+\binom q{17}.
\]
Os casos com 2 a 16 geradores são majorados pelo número de subfamílias; o caso de dezessete geradores é exclusivamente a estrela de dezessete pares.

## 3. Déficit acumulado

Para k=3,...,18:
\[
N_k\le g_k+\sum_{r=2}^{k-2}\binom{a_{k-1}}r+\binom q{k-1},
\qquad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Agregando os níveis 1 a 18 e usando \(g_2+\cdots+g_{18}\le m\):
\[
\boxed{
\begin{aligned}
D_{18}\ge{}&
\binom m{18}-\binom m{16}-2\binom m{15}
-3\binom m{14}-4\binom m{13}\
&-5\binom m{12}-6\binom m{11}
-7\binom m{10}-8\binom m9-9\binom m8\
&-10\binom m7-11\binom m6-12\binom m5
-13\binom m4-14\binom m3-15\binom m2.
\end{aligned}
}
\]
Este é um limite inferior para o déficit na classe sem geradores unitários, não uma contagem exata.

## 4. Limiar de melhora sobre AH.7.77

\[
D_{18}-D_{17}=\binom m{18}-\sum_{r=2}^{17}\binom mr.
\]
Em m=50, a razão da soma pelo termo principal é
\[
\frac{\sum_{r=2}^{17}\binom{50}{r}}{\binom{50}{18}}
=\frac{105638805498}{103163022193}>1.
\]
Em m=51, essa razão é
\[
\frac{\sum_{r=2}^{17}\binom{51}{r}}{\binom{51}{18}}
=\frac{1085048101328}{1116036330997}<1.
\]
Cada razão \(\binom mr/\binom m{18}\), r<18, decresce com m. Portanto, m=51 é o primeiro limiar de melhora. A diferença D18−D17 é −433.262.078.375 em m=50 e +774.705.741.725 em m=51.

Para m≥51, sem geradores unitários:
\[
\boxed{\mu(G)\le2^m-D_{18}.}
\]
Com geradores unitários, permanece \(\mu\le3\cdot2^{m-2}\). Logo:
\[
\boxed{\mu(G)\le\max\{2^m-D_{18},3\cdot2^{m-2}\},\quad m\ge51.}
\]

## 5. Valores do limite universal

| m | déficit D18 | limite sem unitários | limite com unitários | universal |
|---:|---:|---:|---:|---:|
| 51 | 7.365.455.334.075 | 2.244.434.358.351.173 | 1.688.849.860.263.936 | 2.244.434.358.351.173 |
| 52 | 13.956.204.925.660 | 4.489.643.422.444.836 | 3.377.699.720.527.872 | 4.489.643.422.444.836 |
| 53 | 24.721.768.468.616 | 8.982.477.486.272.376 | 6.755.399.441.055.744 | 8.982.477.486.272.376 |
| 54 | 41.843.054.819.451 | 17.972.555.454.662.533 | 13.510.798.882.111.488 | 17.972.555.454.662.533 |
| 55 | 68.485.145.404.173 | 35.960.311.873.559.795 | 27.021.597.764.222.976 | 35.960.311.873.559.795 |

São limites superiores, não máximos atingidos.

## 6. Auditoria

O script enumera vetores inteiros não negativos (g2,...,g18) com soma ≤m e verifica a desigualdade agregada. A CI está configurada para m=8 e m=9:
\[
\binom{25}{17}+\binom{26}{17}
=1.081.575+3.124.550=4.206.125
\]
vetores.

A auditoria finita não substitui o argumento estrutural geral; ela confere a implementação da contagem nos parâmetros examinados. Não há alegação de sharpness nem classificação de extremizadores.\n\n**Homologação CI:** workflow run `49945822431`, conclusão `success`; testes, auditoria e upload aprovados. Foram auditados 4.206.125 vetores (m=8: 1.081.575; m=9: 3.124.550). Artefato `17066298802`, SHA-256 `3bdf9706043efc8107e4bc5d0632b92836b6ae4042f3c4fa46ab9bbcd144299c`.

## 7. Arquivos

- `scripts/analyze_stage583cz3ah7_78_octodecuple_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_78_octodecuple_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-78.yml`
- certificado: `artifacts/ah778-octodecuple-obstruction.json`

**Conclusão:** o caso excepcional de dezessete geradores é uma estrela de dezessete pares; a obstrução do nível 18 melhora AH.7.77 a partir de m=51. Etapa homologada.
