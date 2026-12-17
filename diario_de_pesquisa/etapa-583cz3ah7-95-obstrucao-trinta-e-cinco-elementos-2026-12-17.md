# Etapa 583-CZ.3-AH.7.95 — obstrução no nível dos conjuntos de trinta e cinco elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Lema estrutural

Considere um conjunto A de 35 elementos gerado por uma subfamília mínima de geradores não unitários. Cada gerador selecionado possui um elemento privado, não contido nos demais; esses privados são distintos. Logo, há no máximo 34 geradores.

Se existem exatamente 34 geradores, os 34 elementos privados deixam um único elemento x. Cada gerador contém seu privado e precisa conter ao menos mais um elemento, que só pode ser x. Portanto, os geradores são os pares {x,p_i}: uma estrela de 34 pares.

Com g_r geradores de tamanho r, q=g_2 e a=g_2+...+g_34:
\[
\boxed{N_{35}\le g_{35}+\sum_{r=2}^{33}\binom ar+\binom q{34}.}
\]

## 2. Déficit

Para k=3,...,35:
\[
N_k\le g_k+\sum_{j=2}^{k-2}\binom{a_{k-1}}j+\binom q{k-1},
\qquad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Somando os níveis 1 a 35:
\[
\boxed{D_{35}\ge\binom m{35}
-\sum_{r=2}^{33}(34-r)\binom mr.}
\]

Expandindo:
\[
\begin{aligned}
D_{35}\ge{}&\binom m{35}-\binom m{33}-2\binom m{32}
-3\binom m{31}-4\binom m{30}-5\binom m{29}\\
&-6\binom m{28}-7\binom m{27}-8\binom m{26}
-9\binom m{25}-10\binom m{24}-11\binom m{23}\\
&-12\binom m{22}-13\binom m{21}-14\binom m{20}
-15\binom m{19}-16\binom m{18}-17\binom m{17}\\
&-18\binom m{16}-19\binom m{15}-20\binom m{14}
-21\binom m{13}-22\binom m{12}-23\binom m{11}\\
&-24\binom m{10}-25\binom m9-26\binom m8
-27\binom m7-28\binom m6-29\binom m5\\
&-30\binom m4-31\binom m3-32\binom m2.
\end{aligned}
\]
Este déficit é um limite inferior, não uma contagem exata.

## 3. Primeiro limiar de melhora sobre AH.7.94

\[
D_{35}-D_{34}=\binom m{35}-\sum_{r=2}^{34}\binom mr.
\]

Em m=101:
\[
\frac{\sum_{r=2}^{34}\binom{101}{r}}{\binom{101}{35}}
=\frac{8357865868386974822770009}{8295963281726991564099735}>1.
\]
Em m=102:
\[
\frac{\sum_{r=2}^{34}\binom{102}{r}}{\binom{102}{35}}
=\frac{1303370481545027370789773}{1329439520402440124961780}<1.
\]
Cada razão \(\binom mr/\binom m{35}\), r<35, decresce com m. Assim, o primeiro limiar é m=102.

Diferenças exatas:
- m=101: −12.504.322.505.316.618.251.395.348;
- m=102: +50.026.485.567.375.075.256.081.433.

Para m≥102:
\[
\boxed{\mu(G)\le\max\{2^m-D_{35},3\cdot2^{m-2}\}.}
\]

## 4. Valores do limite universal

| m | déficit D35 | limite sem unitários | limite com unitários | universal |
|---:|---:|---:|---:|---:|
| 102 | 425.146.965.180.765.020.547.448.700 | 5.070.177.253.947.736.840.966.265.372.804 | 3.802.951.800.684.688.204.490.109.616.128 | 5.070.177.253.947.736.840.966.265.372.804 |
| 103 | 800.267.444.794.154.965.838.812.703 | 10.140.404.534.381.041.057.007.786.830.305 | 7.605.903.601.369.376.408.980.219.232.256 | 10.140.404.534.381.041.057.007.786.830.305 |
| 104 | 1.425.446.787.875.551.469.406.587.116 | 20.280.984.156.863.794.872.477.844.698.900 | 15.211.807.202.738.752.817.960.438.464.512 | 20.280.984.156.863.794.872.477.844.698.900 |
| 105 | 2.444.712.890.807.217.491.726.435.514 | 40.562.374.494.412.533.630.402.776.136.518 | 30.423.614.405.477.505.635.920.876.929.024 | 40.562.374.494.412.533.630.402.776.136.518 |
| 106 | 4.077.064.411.726.664.089.279.396.992 | 81.125.561.350.194.955.031.699.725.747.072 | 60.847.253.810.955.011.271.841.753.858.048 | 81.125.561.350.194.955.031.699.725.747.072 |

São limites superiores, não máximos atingidos.

## 5. Auditoria paramétrica

O script enumera vetores inteiros não negativos (g2,...,g35) com soma ≤m. Para m=6 e m=7, os totais esperados são:
\[
\binom{40}{34}=3.838.380,\qquad
\binom{41}{34}=22.481.940,
\]
totalizando 26.320.320 vetores.

A auditoria finita verifica a desigualdade agregada nos parâmetros examinados; não substitui a prova estrutural geral e não implica sharpness.

## 6. Arquivos

- `scripts/analyze_stage583cz3ah7_95_35set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_95_35set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-95.yml`
- Certificado: `artifacts/ah795-35set-obstruction.json`

**Homologação CI:** workflow run `49954212644`, conclusão `success`; seis testes, auditoria paramétrica e upload aprovados. Foram auditados 26.320.320 vetores (m=6: 3.838.380; m=7: 22.481.940). Artefato `17071011677`, digest SHA-256 do pacote ZIP `d89f08d2c2ba51671e45619e52301a677807fffbaa20a8e4c8af273bdc802457`.\n\n**Conclusão:** a exceção de 34 geradores é uma estrela de 34 pares; o déficit melhora AH.7.94 pela primeira vez em m=102. Etapa homologada. Ressalva: a CI valida a implementação e a auditoria paramétrica finita, não substitui a prova estrutural geral nem demonstra sharpness.