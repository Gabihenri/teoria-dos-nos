# Etapa 583-CZ.3-AH.7.94 — obstrução no nível dos conjuntos de trinta e quatro elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Lema estrutural

Considere um conjunto A de 34 elementos gerado por uma subfamília mínima de geradores não unitários. Cada gerador possui um elemento privado, distinto dos privados dos demais. Logo, há no máximo 33 geradores.

Se existem exatamente 33 geradores, os 33 elementos privados deixam um único elemento x. Cada gerador contém seu privado, não pode conter os privados dos outros geradores e precisa conter ao menos mais um elemento. Portanto, todos os geradores são pares {x,p_i}: uma estrela de 33 pares.

Com g_r geradores de tamanho r, q=g_2 e a=g_2+...+g_33:
\[
\boxed{N_{34}\le g_{34}+\sum_{r=2}^{32}\binom ar+\binom q{33}.}
\]

## 2. Déficit

Para k=3,...,34:
\[
N_k\le g_k+\sum_{j=2}^{k-2}\binom{a_{k-1}}j+\binom q{k-1},
\qquad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Somando os níveis 1 a 34:
\[
\boxed{D_{34}\ge\binom m{34}
-\sum_{r=2}^{32}(33-r)\binom mr.}
\]

Expandindo:
\[
\begin{aligned}
D_{34}\ge{}&\binom m{34}-\binom m{32}-2\binom m{31}
-3\binom m{30}-4\binom m{29}-5\binom m{28}\\
&-6\binom m{27}-7\binom m{26}-8\binom m{25}
-9\binom m{24}-10\binom m{23}-11\binom m{22}\\
&-12\binom m{21}-13\binom m{20}-14\binom m{19}
-15\binom m{18}-16\binom m{17}-17\binom m{16}\\
&-18\binom m{15}-19\binom m{14}-20\binom m{13}
-21\binom m{12}-22\binom m{11}-23\binom m{10}\\
&-24\binom m9-25\binom m8-26\binom m7
-27\binom m6-28\binom m5-29\binom m4\\
&-30\binom m3-31\binom m2.
\end{aligned}
\]
Este déficit é um limite inferior, não uma contagem exata.

## 3. Primeiro limiar de melhora sobre AH.7.93

\[
D_{34}-D_{33}=\binom m{34}-\sum_{r=2}^{33}\binom mr.
\]

Em m=98:
\[
\frac{\sum_{r=2}^{33}\binom{98}{r}}{\binom{98}{34}}
=\frac{53360416163048531658038}{52944291930510991818015}>1.
\]
Em m=99:
\[
\frac{\sum_{r=2}^{33}\binom{99}{r}}{\binom{99}{34}}
=\frac{38137357292706983022736}{38914966353516804778293}<1.
\]
Cada razão \(\binom mr/\binom m{34}\), r<34, decresce com m. Assim, o primeiro limiar é m=99.

Diferenças exatas:
- m=98: −1.977.838.477.250.926.859.629.319;
- m=99: +7.658.671.639.915.934.470.480.893.

Para m≥99:
\[
\boxed{\mu(G)\le\max\{2^m-D_{34},3\cdot2^{m-2}\}.}
\]

## 4. Valores do limite universal

| m | déficit D34 | limite sem unitários | limite com unitários | universal |
|---:|---:|---:|---:|---:|
| 99 | 65.268.669.749.280.586.367.773.995 | 633.760.031.444.365.420.161.983.828.693 | 475.368.975.085.586.025.561.263.702.016 | 633.760.031.444.365.420.161.983.828.693 |
| 100 | 122.878.667.858.645.238.265.064.028 | 1.267.527.721.560.370.756.258.438.141.348 | 950.737.950.171.172.051.122.527.404.032 | 1.267.527.721.560.370.756.258.438.141.348 |
| 101 | 218.825.643.843.040.819.399.423.640 | 2.535.082.374.812.615.762.174.006.987.112 | 1.901.475.900.342.344.102.245.054.808.064 | 2.535.082.374.812.615.762.174.006.987.112 |
| 102 | 375.120.479.613.389.945.291.367.267 | 5.070.227.280.433.304.216.041.521.454.237 | 3.802.951.800.684.688.204.490.109.616.128 | 5.070.227.280.433.304.216.041.521.454.237 |
| 103 | 625.179.343.081.396.503.567.777.709 | 10.140.579.622.482.753.815.470.057.865.299 | 7.605.903.601.369.376.408.980.219.232.256 | 10.140.579.622.482.753.815.470.057.865.299 |

São limites superiores, não máximos atingidos.

## 5. Auditoria paramétrica

O script enumera vetores inteiros não negativos (g2,...,g34) com soma ≤m. Para m=6 e m=7, os totais esperados são:
\[
\binom{39}{33}=3.262.623,\qquad
\binom{40}{33}=18.643.560,
\]
totalizando 21.906.183 vetores.

A auditoria finita verifica a desigualdade agregada nos parâmetros examinados; não substitui a prova estrutural geral e não implica sharpness.

## 6. Arquivos

- `scripts/analyze_stage583cz3ah7_94_34set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_94_34set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-94.yml`
- Certificado: `artifacts/ah794-34set-obstruction.json`

**Homologação CI:** workflow run `49953302389`, conclusão `success`; seis testes, auditoria paramétrica e upload aprovados. Foram auditados 21.906.183 vetores (m=6: 3.262.623; m=7: 18.643.560). Artefato `17069738610`, digest SHA-256 do pacote ZIP `0f185ee9f15f802edb4c46d1787977d7e1bb7c95922519a8c0fec3296c906938`.\n\n**Conclusão:** a exceção de 33 geradores é uma estrela de 33 pares; o déficit melhora AH.7.93 pela primeira vez em m=99. Etapa homologada. Ressalva: a CI valida a implementação e a auditoria paramétrica finita, não substitui a prova estrutural geral nem demonstra sharpness.