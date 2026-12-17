# Etapa 583-CZ.3-AH.7.96 — obstrução no nível dos conjuntos de trinta e seis elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Lema estrutural

Considere um conjunto A de 36 elementos gerado por uma subfamília mínima de geradores não unitários. Cada gerador selecionado possui um elemento privado, não contido nos demais; esses privados são distintos. Logo, há no máximo 35 geradores.

Se existem exatamente 35 geradores, os 35 elementos privados deixam um único elemento x. Cada gerador contém seu privado e precisa conter ao menos mais um elemento, que só pode ser x. Portanto, os geradores são os pares {x,p_i}: uma estrela de 35 pares.

Com g_r geradores de tamanho r, q=g_2 e a=g_2+...+g_35:
\[
\boxed{N_{36}\le g_{36}+\sum_{r=2}^{34}\binom ar+\binom q{35}.}
\]

## 2. Déficit

Para k=3,...,36:
\[
N_k\le g_k+\sum_{j=2}^{k-2}\binom{a_{k-1}}j+\binom q{k-1},
\qquad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Somando os níveis 1 a 36:
\[
\boxed{D_{36}\ge\binom m{36}
-\sum_{r=2}^{34}(35-r)\binom mr.}
\]

Expandindo:
\[
\begin{aligned}
D_{36}\ge{}&\binom m{36}-\binom m{34}-2\binom m{33}
-3\binom m{32}-4\binom m{31}-5\binom m{30}\\
&-6\binom m{29}-7\binom m{28}-8\binom m{27}
-9\binom m{26}-10\binom m{25}-11\binom m{24}\\
&-12\binom m{23}-13\binom m{22}-14\binom m{21}
-15\binom m{20}-16\binom m{19}-17\binom m{18}\\
&-18\binom m{17}-19\binom m{16}-20\binom m{15}
-21\binom m{14}-22\binom m{13}-23\binom m{12}\\
&-24\binom m{11}-25\binom m{10}-26\binom m9
-27\binom m8-28\binom m7-29\binom m6\\
&-30\binom m5-31\binom m4-32\binom m3
-33\binom m2.
\end{aligned}
\]
Este déficit é um limite inferior, não uma contagem exata.

## 3. Primeiro limiar de melhora sobre AH.7.95

\[
D_{36}-D_{35}=\binom m{36}-\sum_{r=2}^{35}\binom mr.
\]

Em m=104:
\[
\frac{\sum_{r=2}^{35}\binom{104}{r}}{\binom{104}{36}}
=\frac{122643738091815940244395}{121779862361311866774699}>1.
\]
Em m=105:
\[
\frac{\sum_{r=2}^{35}\binom{105}{r}}{\binom{105}{36}}
=\frac{2776839477307201356627027814}{2831337676761964195313644975}<1.
\]
Cada razão \(\binom mr/\binom m{36}\), r<36, decresce com m. Assim, o primeiro limiar é m=105.

Diferenças exatas:
- m=104: −79.191.488.215.308.414.967.032.320;
- m=105: +326.989.196.728.577.032.119.702.966.

Para m≥105:
\[
\boxed{\mu(G)\le\max\{2^m-D_{36},3\cdot2^{m-2}\}.}
\]

## 4. Valores do limite universal

| m | déficit D36 | limite sem unitários | limite com unitários | universal |
|---:|---:|---:|---:|---:|
| 105 | 2.771.702.087.535.794.523.846.138.480 | 40.562.047.505.215.805.053.370.656.433.552 | 30.423.614.405.477.505.635.920.876.929.024 | 40.562.047.505.215.805.053.370.656.433.552 |
| 106 | 5.216.414.978.343.012.015.572.570.529 | 81.124.421.999.628.338.683.773.432.573.535 | 60.847.228.810.955.011.271.841.753.858.048 | 81.124.421.999.628.338.683.773.432.573.535 |
| 107 | 9.293.479.390.069.676.104.851.964.023 | 162.249.983.349.823.293.715.473.158.324.105 | 121.694.457.621.910.022.543.683.507.716.096 | 162.249.983.349.823.293.715.473.158.324.105 |
| 108 | 15.945.937.573.985.004.600.936.596.017 | 324.502.607.720.852.741.778.555.083.980.239 | 243.388.915.243.820.045.087.367.015.432.192 | 324.502.607.720.852.741.778.555.083.980.239 |
| 109 | 26.609.832.735.661.313.984.338.531.581 | 649.010.497.484.117.792.252.327.702.620.931 | 486.777.830.487.640.090.174.734.030.864.384 | 649.010.497.484.117.792.252.327.702.620.931 |

São limites superiores, não máximos atingidos.

## 5. Auditoria paramétrica

O script enumera vetores inteiros não negativos (g2,...,g36) com soma ≤m. Para m=6 e m=7, os totais esperados são:
\[
\binom{41}{35}=4.496.388,\qquad
\binom{42}{35}=26.978.328,
\]
totalizando 31.474.716 vetores.

A auditoria finita verifica a desigualdade agregada nos parâmetros examinados; não substitui a prova estrutural geral e não implica sharpness.

## 6. Arquivos

- `scripts/analyze_stage583cz3ah7_96_36set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_96_36set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-96.yml`
- Certificado: `artifacts/ah796-36set-obstruction.json`

**Homologação CI:** workflow run `49955312497`, conclusão `success`; seis testes, auditoria paramétrica e upload aprovados. Foram auditados 31.474.716 vetores (m=6: 4.496.388; m=7: 26.978.328). Artefato `17072036871`, digest SHA-256 `437e0d3a38485ee4f27458548da288d968c3a98e0e321a36b1cca819ab20daba`.\n\n**Conclusão:** a exceção de 35 geradores é uma estrela de 35 pares; o déficit melhora AH.7.95 pela primeira vez em m=105. Etapa homologada. Ressalva: a CI valida a implementação e a auditoria paramétrica finita, não substitui a prova estrutural geral nem demonstra sharpness.