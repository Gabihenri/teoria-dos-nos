# Etapa 583-CZ.3-AH.7.83 — obstrução no nível dos conjuntos de vinte e três elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Lema estrutural

Considere um conjunto A de 23 elementos gerado por uma subfamília mínima de geradores não unitários. Cada gerador selecionado possui um elemento privado, não contido nos demais; os privados são distintos. Portanto, a subfamília tem no máximo 22 membros.

Se há exatamente 22 geradores, há 22 privados e um único elemento restante. Cada gerador contém esse elemento restante e seu privado. Logo, os 22 geradores são pares formando uma estrela.

Com g_r denotando o número de geradores distintos de tamanho r, q=g2 e a=g2+...+g22:
\[
\boxed{N_{23}\le g_{23}+\sum_{r=2}^{21}\binom ar+\binom q{22}.}
\]

## 2. Déficit

Para k=3,...,23:
\[
N_k\le g_k+\sum_{r=2}^{k-2}\binom{a_{k-1}}r+\binom q{k-1},
\qquad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Somando os níveis 1 a 23 e usando \(g_2+\cdots+g_{23}\le m\), obtemos:
\[
\boxed{
\begin{aligned}
D_{23}\ge{}&\binom m{23}
-\binom m{21}-2\binom m{20}
-3\binom m{19}-4\binom m{18}\
&-5\binom m{17}-6\binom m{16}
-7\binom m{15}-8\binom m{14}
-9\binom m{13}-10\binom m{12}\
&-11\binom m{11}-12\binom m{10}
-13\binom m9-14\binom m8
-15\binom m7-16\binom m6\
&-17\binom m5-18\binom m4
-19\binom m3-20\binom m2.
\end{aligned}
}
\]
Este é um limite inferior para o déficit, não uma contagem exata.

## 3. Primeiro limiar de melhora sobre AH.7.82

\[
D_{23}-D_{22}=\binom m{23}-\sum_{r=2}^{22}\binom mr.
\]
Em m=65:
\[
\frac{\sum_{r=2}^{22}\binom{65}{r}}{\binom{65}{23}}
=\frac{28828908606196789}{28383609504404700}>1.
\]
Em m=66:
\[
\frac{\sum_{r=2}^{22}\binom{66}{r}}{\binom{66}{23}}
=\frac{16181290113236909}{16596396255067200}<1.
\]
Como cada razão \(\binom mr/\binom m{23}\), r<23, decresce com m, o primeiro limiar é m=66. A diferença D23−D22 é −3.562.392.814.336.712 em m=65 e +8.717.228.978.436.111 em m=66.

Para m≥66:
\[
\boxed{\mu(G)\le\max\{2^m-D_{23},3\cdot2^{m-2}\}.}
\]

## 4. Valores do limite universal

| m | déficit D23 | limite sem unitários | limite com unitários | universal |
|---:|---:|---:|---:|---:|
| 66 | 78.372.641.915.410.524 | 73.708.603.652.922.795.940 | 55.340.232.221.128.654.848 | 73.708.603.652.922.795.940 |
| 67 | 148.028.054.852.383.617 | 147.425.924.534.824.029.311 | 110.680.464.442.257.309.696 | 147.425.924.534.824.029.311 |
| 68 | 262.779.637.140.784.138 | 294.885.125.542.212.041.718 | 221.360.928.884.514.619.392 | 294.885.125.542.212.041.718 |
| 69 | 447.212.829.390.532.991 | 589.848.597.529.315.118.721 | 442.721.857.769.029.238.784 | 589.848.597.529.315.118.721 |
| 70 | 737.732.768.998.996.820 | 1.179.853.887.948.412.306.604 | 885.443.715.538.058.477.568 | 1.179.853.887.948.412.306.604 |

São limites superiores, não máximos atingidos.

## 5. Auditoria paramétrica

O script enumera vetores inteiros não negativos (g2,...,g23) com soma ≤m. Para m=6 e m=7, os totais esperados são:
\[
\binom{28}{22}=376.740,\qquad
\binom{29}{22}=1.560.780,
\]
totalizando 1.937.520 vetores.

A auditoria finita verifica a desigualdade agregada nos parâmetros examinados; não substitui a prova estrutural geral e não implica sharpness.\n\n**Homologação CI:** workflow run `49947508064`, conclusão `success`; seis testes, auditoria e upload aprovados. Foram auditados 1.937.520 vetores (m=6: 376.740; m=7: 1.560.780). Artefato `17067896294`, SHA-256 `d848fd19cef8298ea86da148c30bbffd40abd8e0edb7bdda8fffc2ebdcf3fb8c`.

## 6. Arquivos

- `scripts/analyze_stage583cz3ah7_83_23set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_83_23set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-83.yml`
- Certificado: `artifacts/ah783-23set-obstruction.json`

**Conclusão:** o caso excepcional de 22 geradores é uma estrela de 22 pares; o novo déficit melhora AH.7.82 a partir de m=66. Etapa homologada.
