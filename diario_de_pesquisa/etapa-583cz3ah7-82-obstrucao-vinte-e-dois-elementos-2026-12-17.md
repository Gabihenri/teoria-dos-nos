# Etapa 583-CZ.3-AH.7.82 — obstrução no nível dos conjuntos de vinte e dois elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Lema estrutural

Considere um conjunto A de 22 elementos gerado por uma subfamília mínima de geradores não unitários. Cada gerador selecionado possui um elemento privado, não contido nos demais; os privados são distintos. Portanto, a subfamília tem no máximo 21 membros.

Se há exatamente 21 geradores, há 21 privados e um único elemento restante. Cada gerador contém esse elemento restante e seu privado. Logo, os 21 geradores são pares formando uma estrela.

Com g_r denotando o número de geradores distintos de tamanho r, q=g2 e a=g2+...+g21:
\[
\boxed{N_{22}\le g_{22}+\sum_{r=2}^{20}\binom ar+\binom q{21}.}
\]

## 2. Déficit

Para k=3,...,22:
\[
N_k\le g_k+\sum_{r=2}^{k-2}\binom{a_{k-1}}r+\binom q{k-1},
\qquad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Somando os níveis 1 a 22 e usando \(g_2+\cdots+g_{22}\le m\), obtemos:
\[
\boxed{
\begin{aligned}
D_{22}\ge{}&\binom m{22}
-\binom m{20}-2\binom m{19}
-3\binom m{18}-4\binom m{17}\
&-5\binom m{16}-6\binom m{15}
-7\binom m{14}-8\binom m{13}
-9\binom m{12}-10\binom m{11}\
&-11\binom m{10}-12\binom m9
-13\binom m8-14\binom m7
-15\binom m6-16\binom m5\
&-17\binom m4-18\binom m3-19\binom m2.
\end{aligned}
}
\]
Este é um limite inferior para o déficit, não uma contagem exata.

## 3. Primeiro limiar de melhora sobre AH.7.81

\[
D_{22}-D_{21}=\binom m{22}-\sum_{r=2}^{21}\binom mr.
\]
Em m=62:
\[
\frac{\sum_{r=2}^{21}\binom{62}{r}}{\binom{62}{22}}
=\frac{18454159105678}{18146513012145}>1.
\]
Em m=63:
\[
\frac{\sum_{r=2}^{21}\binom{63}{r}}{\binom{63}{22}}
=\frac{1675875690752}{1719821685015}<1.
\]
Como cada razão \(\binom mr/\binom m{22}\), r<22, decresce com m, o primeiro limiar é m=63. A diferença D22−D21 é −581.758.762.870.903 em m=62 e +1.347.340.238.109.317 em m=63.

Para m≥63:
\[
\boxed{\mu(G)\le\max\{2^m-D_{22},3\cdot2^{m-2}\}.}
\]

## 4. Valores do limite universal

| m | déficit D22 | limite sem unitários | limite com unitários | universal |
|---:|---:|---:|---:|---:|
| 63 | 12.216.934.020.291.567 | 9.211.155.102.834.484.241 | 6.917.529.027.641.081.856 | 9.211.155.102.834.484.241 |
| 64 | 23.086.527.802.472.620 | 18.423.657.545.907.078.996 | 13.835.058.055.282.163.712 | 18.423.657.545.907.078.996 |
| 65 | 40.967.517.364.874.268 | 36.852.520.630.054.228.964 | 27.670.116.110.564.327.424 | 36.852.520.630.054.228.964 |
| 66 | 69.655.412.936.974.413 | 73.717.320.881.901.232.051 | 55.340.232.221.128.654.848 | 73.717.320.881.901.232.051 |
| 67 | 114.751.582.288.401.861 | 147.459.201.007.388.011.067 | 110.680.464.442.257.309.696 | 147.459.201.007.388.011.067 |

São limites superiores, não máximos atingidos.

## 5. Auditoria paramétrica

O script enumera vetores inteiros não negativos (g2,...,g22) com soma ≤m. Para m=6 e m=7, os totais esperados são:
\[
\binom{27}{21}=296.010,\qquad
\binom{28}{21}=1.184.040,
\]
totalizando 1.480.050 vetores.

A auditoria finita verifica a desigualdade agregada nos parâmetros examinados; não substitui a prova estrutural geral e não implica sharpness.\n\n**Homologação CI:** workflow run `49947199168`, conclusão `success`; seis testes, auditoria e upload aprovados. Foram auditados 1.480.050 vetores (m=6: 296.010; m=7: 1.184.040). Artefato `17067483959`, SHA-256 `51368702b85c10945ba35b150b8051bde3441a16cb6c0b29f0bbb4d695e76a1f`.

## 6. Arquivos

- `scripts/analyze_stage583cz3ah7_82_22set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_82_22set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-82.yml`
- Certificado: `artifacts/ah782-22set-obstruction.json`

**Conclusão:** o caso excepcional de 21 geradores é uma estrela de 21 pares; o novo déficit melhora AH.7.81 a partir de m=63. Etapa homologada.
