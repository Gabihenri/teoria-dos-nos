# Etapa 583-CZ.3-AH.7.98 — obstrução no nível dos conjuntos de trinta e oito elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Lema estrutural

Considere um conjunto A de 38 elementos gerado por uma subfamília mínima de geradores não unitários. Cada gerador selecionado possui um elemento privado, e os privados são distintos. Logo, há no máximo 37 geradores.

Se existem exatamente 37 geradores, os 37 elementos privados deixam um único elemento x. Cada gerador contém seu privado e precisa conter pelo menos mais um elemento, que só pode ser x. Portanto, os geradores são os pares {x,p_i}: uma estrela de 37 pares.

Com g_r geradores de tamanho r, q=g_2 e a=g_2+...+g_37:
\[
\boxed{N_{38}\le g_{38}+\sum_{r=2}^{36}\binom ar+\binom q{37}.}
\]

## 2. Déficit

Para k=3,...,38:
\[
N_k\le g_k+\sum_{j=2}^{k-2}\binom{a_{k-1}}j+\binom q{k-1},
\quad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Somando os níveis 1 a 38:
\[
\boxed{D_{38}\ge\binom m{38}
-\sum_{r=2}^{36}(37-r)\binom mr.}
\]

Expandindo, os coeficientes de \(\binom mr\), r=36,35,...,2, são 1,2,...,35:
\[
\begin{aligned}
D_{38}\ge{}&\binom m{38}-\binom m{36}-2\binom m{35}
-3\binom m{34}-4\binom m{33}-5\binom m{32}\\
&-6\binom m{31}-7\binom m{30}-8\binom m{29}
-9\binom m{28}-10\binom m{27}-11\binom m{26}\\
&-12\binom m{25}-13\binom m{24}-14\binom m{23}
-15\binom m{22}-16\binom m{21}-17\binom m{20}\\
&-18\binom m{19}-19\binom m{18}-20\binom m{17}
-21\binom m{16}-22\binom m{15}-23\binom m{14}\\
&-24\binom m{13}-25\binom m{12}-26\binom m{11}
-27\binom m{10}-28\binom m9-29\binom m8\\
&-30\binom m7-31\binom m6-32\binom m5
-33\binom m4-34\binom m3-35\binom m2.
\end{aligned}
\]

## 3. Primeiro limiar de melhora sobre AH.7.97

\[
D_{38}-D_{37}=\binom m{38}-\sum_{r=2}^{37}\binom mr.
\]

Em m=110:
\[
\frac{\sum_{r=2}^{37}\binom{110}{r}}{\binom{110}{38}}
=\frac{4578897286629685961020978196}{4549616562895989868687929525}>1.
\]
Em m=111:
\[
\frac{\sum_{r=2}^{37}\binom{111}{r}}{\binom{111}{38}}
=\frac{246685203725614759578002022496}{251350734221363385485183832525}<1.
\]
Cada parcela \(\binom mr/\binom m{38}\), r<38, decresce com m. Portanto, o primeiro limiar é m=111.

Diferenças exatas:
- m=110: −3.191.598.886.972.874.064.302.305.139;
- m=111: +13.996.591.487.245.877.721.545.430.087.

Para m≥111:
\[
\boxed{\mu(G)\le\max\{2^m-D_{38},3\cdot2^{m-2}\}.}
\]

## 4. Valores do limite universal

| m | déficit D38 | limite sem unitários | limite com unitários | universal |
|---:|---:|---:|---:|---:|
| 111 | 118.089.158.817.996.340.379.185.298.283 | 2.596.030.340.108.595.817.924.868.979.311.765 | 1.947.111.321.950.560.360.698.936.123.457.536 | 2.596.030.340.108.595.817.924.868.979.311.765 |
| 112 | 222.181.726.148.746.803.036.825.162.594 | 5.192.074.676.808.678.881.727.459.504.057.502 | 3.894.222.643.901.120.721.397.872.246.915.072 | 5.192.074.676.808.678.881.727.459.504.057.502 |
| 113 | 395.990.480.061.810.224.780.409.420.730 | 10.384.197.726.589.593.446.836.212.249.019.462 | 7.788.445.287.802.241.442.795.744.493.830.144 | 10.384.197.726.589.593.446.836.212.249.019.462 |
| 114 | 680.018.106.337.230.606.339.558.339.653 | 20.768.507.416.032.973.283.515.645.758.540.731 | 15.576.890.575.604.482.885.591.488.987.660.288 | 20.768.507.416.032.973.283.515.645.758.540.731 |
| 115 | 1.136.110.505.101.681.526.236.595.679.725 | 41.537.238.757.773.519.346.717.734.038.081.043 | 31.153.781.151.208.965.771.182.977.975.320.576 | 41.537.238.757.773.519.346.717.734.038.081.043 |

São limites superiores, não máximos atingidos.

## 5. Auditoria paramétrica

O script enumera vetores inteiros não negativos (g2,...,g38) com soma ≤m. Para m=6 e m=7:
\[
\binom{43}{37}=6.096.454,\qquad
\binom{44}{37}=38.320.568,
\]
totalizando 44.417.022 vetores.

A auditoria verifica a desigualdade agregada nos parâmetros examinados; não substitui a prova estrutural geral e não demonstra sharpness.

## 6. Arquivos

- `scripts/analyze_stage583cz3ah7_98_38set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_98_38set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-98.yml`
- Certificado: `artifacts/ah798-38set-obstruction.json`

**Homologação CI:** workflow run `49958030561`, conclusão `success`; seis testes, auditoria paramétrica e upload aprovados. Foram auditados 44.417.022 vetores (m=6: 6.096.454; m=7: 38.320.568). Artefato `17071619532`, digest SHA-256 `1d0d8f97859ca0d855b7345ab03c1286be02aaf18e0a3da4b532c7bf35d875c0`.\n\n**Conclusão:** a exceção de 37 geradores é uma estrela de 37 pares; o déficit melhora AH.7.97 pela primeira vez em m=111. Etapa homologada. Ressalva: a CI valida a implementação e a auditoria paramétrica finita, não substitui a prova estrutural geral nem demonstra sharpness.
