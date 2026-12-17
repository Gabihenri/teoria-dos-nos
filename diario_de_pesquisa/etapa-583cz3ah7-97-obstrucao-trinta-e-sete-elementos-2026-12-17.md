# Etapa 583-CZ.3-AH.7.97 — obstrução no nível dos conjuntos de trinta e sete elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Lema estrutural

Considere um conjunto A de 37 elementos gerado por uma subfamília mínima de geradores não unitários. Cada gerador selecionado possui um elemento privado, e os privados são distintos. Logo, há no máximo 36 geradores.

Se existem exatamente 36 geradores, os 36 elementos privados deixam um único elemento x. Cada gerador contém seu privado e precisa conter pelo menos mais um elemento, que só pode ser x. Assim, os geradores são os pares {x,p_i}: uma estrela de 36 pares.

Com g_r geradores de tamanho r, q=g_2 e a=g_2+...+g_36:
\[
\boxed{N_{37}\le g_{37}+\sum_{r=2}^{35}\binom ar+\binom q{36}.}
\]

## 2. Déficit

Para k=3,...,37:
\[
N_k\le g_k+\sum_{j=2}^{k-2}\binom{a_{k-1}}j+\binom q{k-1},
\quad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Somando os níveis 1 a 37:
\[
\boxed{D_{37}\ge\binom m{37}
-\sum_{r=2}^{35}(36-r)\binom mr.}
\]

Expandindo, os coeficientes de \(\binom mr\), r=35,34,...,2, são 1,2,...,34:
\[
\begin{aligned}
D_{37}\ge{}&\binom m{37}-\binom m{35}-2\binom m{34}
-3\binom m{33}-4\binom m{32}-5\binom m{31}\\
&-6\binom m{30}-7\binom m{29}-8\binom m{28}
-9\binom m{27}-10\binom m{26}-11\binom m{25}\\
&-12\binom m{24}-13\binom m{23}-14\binom m{22}
-15\binom m{21}-16\binom m{20}-17\binom m{19}\\
&-18\binom m{18}-19\binom m{17}-20\binom m{16}
-21\binom m{15}-22\binom m{14}-23\binom m{13}\\
&-24\binom m{12}-25\binom m{11}-26\binom m{10}
-27\binom m9-28\binom m8-29\binom m7\\
&-30\binom m6-31\binom m5-32\binom m4
-33\binom m3-34\binom m2.
\end{aligned}
\]

## 3. Primeiro limiar de melhora sobre AH.7.96

\[
D_{37}-D_{36}=\binom m{37}-\sum_{r=2}^{36}\binom mr.
\]

Em m=107:
\[
\frac{\sum_{r=2}^{36}\binom{107}{r}}{\binom{107}{37}}
=\frac{140497331325630453209053}{139554966405748666490445}>1.
\]
Em m=108:
\[
\frac{\sum_{r=2}^{36}\binom{108}{r}}{\binom{108}{37}}
=\frac{1037595336406930079594022563}{1057582915555091612636378520}<1.
\]
Cada parcela \(\binom mr/\binom m{37}\), r<37, decresce com m. Portanto, o primeiro limiar é m=108.

Diferenças exatas:
- m=107: −502.350.237.301.063.573.235.240.992;
- m=108: +2.138.670.968.853.284.035.532.087.399.

Para m≥108:
\[
\boxed{\mu(G)\le\max\{2^m-D_{37},3\cdot2^{m-2}\}.}
\]

## 4. Valores do limite universal

| m | déficit D37 | limite sem unitários | limite com unitários | universal |
|---:|---:|---:|---:|---:|
| 108 | 18.084.608.542.838.288.636.468.683.416 | 324.500.469.049.883.888.494.519.551.892.840 | 243.388.915.243.820.045.087.367.015.432.192 | 324.500.469.049.883.888.494.519.551.892.840 |
| 109 | 34.030.546.116.823.293.237.405.275.761 | 649.003.076.770.736.630.273.074.635.876.751 | 486.777.830.487.640.090.174.734.030.864.384 | 649.003.076.770.736.630.273.074.635.876.751 |
| 110 | 60.640.378.852.484.607.221.743.803.636 | 1.298.013.574.254.854.422.525.402.338.501.388 | 973.555.660.975.280.180.349.468.061.728.768 | 1.298.013.574.254.854.422.525.402.338.501.388 |
| 111 | 104.092.567.330.750.462.657.639.868.196 | 2.596.044.336.700.083.063.802.590.524.741.852 | 1.947.111.321.950.560.360.698.936.123.457.536 | 2.596.044.336.700.083.063.802.590.524.741.852 |
| 112 | 173.808.753.913.063.421.743.584.262.056 | 5.192.123.049.780.914.565.108.752.744.958.040 | 3.894.222.643.901.120.721.397.872.246.915.072 | 5.192.123.049.780.914.565.108.752.744.958.040 |

São limites superiores, não máximos atingidos.

## 5. Auditoria paramétrica

O script enumera vetores inteiros não negativos (g2,...,g37) com soma ≤m. Para m=6 e m=7:
\[
\binom{41}{36}=749.398,\qquad
\binom{42}{36}=5.245.786,
\]
totalizando 5.995.184 vetores.

A auditoria verifica a desigualdade agregada nos parâmetros examinados; não substitui a prova estrutural geral e não demonstra sharpness.

## 6. Arquivos

- `scripts/analyze_stage583cz3ah7_97_37set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_97_37set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-97.yml`
- Certificado: `artifacts/ah797-37set-obstruction.json`

**Homologação CI:** workflow run `49956397830`, conclusão `success`; seis testes, auditoria paramétrica e upload aprovados. Foram auditados 37.469.900 vetores (m=6: 5.245.786; m=7: 32.224.114). Artefato `17072388302`, digest SHA-256 `40bc1285b30f2e8cb72b0177bb67d3723822fcebcd101c8b61d33e0ca15647e6`.\n\n**Conclusão:** a exceção de 36 geradores é uma estrela de 36 pares; o déficit melhora AH.7.96 pela primeira vez em m=108. Etapa homologada. Ressalva: a CI valida a implementação e a auditoria paramétrica finita, não substitui a prova estrutural geral nem demonstra sharpness.
