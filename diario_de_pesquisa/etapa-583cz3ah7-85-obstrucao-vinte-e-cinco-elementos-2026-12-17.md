# Etapa 583-CZ.3-AH.7.85 — obstrução no nível dos conjuntos de vinte e cinco elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Lema estrutural

Considere um conjunto A de 25 elementos gerado por uma subfamília mínima de geradores não unitários. Cada gerador selecionado possui um elemento privado, não contido nos demais; os privados são distintos. Portanto, a subfamília tem no máximo 24 membros.

Se há exatamente 24 geradores, há 24 privados e um único elemento restante. Cada gerador contém esse elemento restante e seu privado. Logo, os 24 geradores são pares formando uma estrela.

Com g_r denotando o número de geradores distintos de tamanho r, q=g2 e a=g2+...+g24:
\[
\boxed{N_{25}\le g_{25}+\sum_{r=2}^{23}\binom ar+\binom q{24}.}
\]

## 2. Déficit

Para k=3,...,25:
\[
N_k\le g_k+\sum_{r=2}^{k-2}\binom{a_{k-1}}r+\binom q{k-1},
\qquad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Somando os níveis 1 a 25:
\[
\boxed{
\begin{aligned}
D_{25}\ge{}&\binom m{25}
-\binom m{23}-2\binom m{22}
-3\binom m{21}-4\binom m{20}\
&-5\binom m{19}-6\binom m{18}
-7\binom m{17}-8\binom m{16}
-9\binom m{15}-10\binom m{14}\
&-11\binom m{13}-12\binom m{12}
-13\binom m{11}-14\binom m{10}
-15\binom m9-16\binom m8\
&-17\binom m7-18\binom m6
-19\binom m5-20\binom m4
-21\binom m3-22\binom m2.
\end{aligned}
}
\]
Este é um limite inferior para o déficit, não uma contagem exata.

## 3. Primeiro limiar de melhora sobre AH.7.84

\[
D_{25}-D_{24}=\binom m{25}-\sum_{r=2}^{24}\binom mr.
\]
Em m=71:
\[
\frac{\sum_{r=2}^{24}\binom{71}{r}}{\binom{71}{25}}
=\frac{6737651689570}{6647529707301}>1.
\]
Em m=72:
\[
\frac{\sum_{r=2}^{24}\binom{72}{r}}{\binom{72}{25}}
=\frac{69946753565145427}{71664330475168704}<1.
\]
Como cada razão \(\binom mr/\binom m{25}\), r<25, decresce com m, o primeiro limiar é m=72. A diferença D25−D24 é −135.088.525.566.082.088 em m=71 e +365.843.881.834.958.001 em m=72.

Para m≥72:
\[
\boxed{\mu(G)\le\max\{2^m-D_{25},3\cdot2^{m-2}\}.}
\]

## 4. Valores do limite universal

| m | déficit D25 | limite sem unitários | limite com unitários | universal |
|---:|---:|---:|---:|---:|
| 72 | 3.242.124.613.585.973.520 | 4.719.124.358.256.059.240.176 | 3.541.774.862.153.883.910.272 | 4.719.124.358.256.059.240.176 |
| 73 | 6.118.405.345.336.987.455 | 9.438.614.560.393.953.439.937 | 7.083.549.724.307.767.820.544 | 9.438.614.560.393.953.439.937 |
| 74 | 10.869.101.994.036.935.126 | 18.878.596.829.484.543.919.658 | 14.167.099.448.615.537.641.088 | 18.878.596.829.484.543.919.658 |
| 75 | 18.529.015.899.834.486.993 | 37.760.402.847.057.327.222.575 | 28.334.198.897.217.871.282.176 | 37.760.402.847.057.327.222.575 |
| 76 | 30.639.655.623.190.209.148 | 75.527.224.070.291.133.209.988 | 56.668.397.794.435.742.564.352 | 75.527.224.070.291.133.209.988 |

São limites superiores, não máximos atingidos.

## 5. Auditoria paramétrica

O script enumera vetores inteiros não negativos (g2,...,g25) com soma ≤m. Para m=6 e m=7, os totais esperados são:
\[
\binom{30}{24}=593.775,\qquad
\binom{31}{24}=2.629.575,
\]
totalizando 3.223.350 vetores.

A auditoria finita verifica a desigualdade agregada nos parâmetros examinados; não substitui a prova estrutural geral e não implica sharpness.\n\n**Homologação CI:** workflow run `49948062704`, conclusão `success`; seis testes, auditoria e upload aprovados. Foram auditados 3.223.350 vetores (m=6: 593.775; m=7: 2.629.575). Artefato `17068286574`, SHA-256 `de4fb7c9808b42524fcb7cd985c4ebb4e206453d7c3db2e2ffa10efb23034b20`.

## 6. Arquivos

- `scripts/analyze_stage583cz3ah7_85_25set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_85_25set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-85.yml`
- Certificado: `artifacts/ah785-25set-obstruction.json`

**Conclusão:** o caso excepcional de 24 geradores é uma estrela de 24 pares; o novo déficit melhora AH.7.84 a partir de m=72. Etapa homologada.
