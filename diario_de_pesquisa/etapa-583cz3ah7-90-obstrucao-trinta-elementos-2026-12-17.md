# Etapa 583-CZ.3-AH.7.90 — obstrução no nível dos conjuntos de trinta elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Lema estrutural

Considere um conjunto A de 30 elementos gerado por uma subfamília mínima de geradores não unitários. Cada gerador selecionado possui um elemento privado, não contido nos demais; os privados são distintos. Portanto, a subfamília tem no máximo 29 membros.

Se há exatamente 29 geradores, há 29 privados e um único elemento restante. Logo, os geradores são os pares formados pelo elemento restante e cada privado: uma estrela de 29 pares.

Com g_r denotando o número de geradores distintos de tamanho r, q=g2 e a=g2+...+g29:
\[
\boxed{N_{30}\le g_{30}+\sum_{r=2}^{28}\binom ar+\binom q{29}.}
\]

## 2. Déficit

Para k=3,...,30:
\[
N_k\le g_k+\sum_{j=2}^{k-2}\binom{a_{k-1}}j+\binom q{k-1},
\qquad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Somando os níveis 1 a 30:
\[
\boxed{
D_{30}\ge\binom m{30}
-\sum_{r=2}^{28}(29-r)\binom mr.
}
\]

Expandindo:
\[
\begin{aligned}
D_{30}\ge{}&\binom m{30}-\binom m{28}-2\binom m{27}
-3\binom m{26}-4\binom m{25}-5\binom m{24}\
&-6\binom m{23}-7\binom m{22}-8\binom m{21}
-9\binom m{20}-10\binom m{19}-11\binom m{18}\
&-12\binom m{17}-13\binom m{16}-14\binom m{15}
-15\binom m{14}-16\binom m{13}-17\binom m{12}\
&-18\binom m{11}-19\binom m{10}-20\binom m9
-21\binom m8-22\binom m7-23\binom m6\
&-24\binom m5-25\binom m4-26\binom m3-27\binom m2.
\end{aligned}
\]
Este é um limite inferior para o déficit, não uma contagem exata.

## 3. Primeiro limiar de melhora sobre AH.7.89

\[
D_{30}-D_{29}=\binom m{30}-\sum_{r=2}^{29}\binom mr.
\]
Em m=86:
\[
\frac{\sum_{r=2}^{29}\binom{86}{r}}{\binom{86}{30}}
=\frac{3016826280482015091059}{2987473630036488633192}>1.
\]
Em m=87:
\[
\frac{\sum_{r=2}^{29}\binom{87}{r}}{\binom{87}{30}}
=\frac{3150634194095736215}{3220217635706890067}<1.
\]
Como cada razão \(\binom mr/\binom m{30}\), r<30, decresce com m, o primeiro limiar é m=87. A diferença D30−D29 é −1.262.163.969.157.637.688.281 em m=86 e +4.236.796.592.819.935.740.576 em m=87.

Para m≥87:
\[
\boxed{\mu(G)\le\max\{2^m-D_{30},3\cdot2^{m-2}\}.}
\]

## 4. Valores do limite universal

| m | déficit D30 | limite sem unitários | limite com unitários | universal |
|---:|---:|---:|---:|---:|
| 87 | 36.602.755.105.571.492.965.137 | 154.705.902.155.566.962.869.425.391 | 116.056.878.683.004.400.771.792.896 | 154.705.902.155.566.962.869.425.391 |
| 88 | 68.968.713.618.323.050.187.349 | 309.416.041.107.726.745.674.593.707 | 232.113.757.366.008.801.543.585.792 | 309.416.041.107.726.745.674.593.707 |
| 89 | 122.702.709.519.871.017.774.033 | 618.847.316.933.170.266.431.788.079 | 464.227.514.732.017.603.087.171.584 | 618.847.316.933.170.266.431.788.079 |
| 90 | 209.893.789.040.599.509.515.989 | 1.237.730.145.496.339.675.389.608.235 | 928.455.029.464.035.206.174.343.168 | 1.237.730.145.496.339.675.389.608.235 |
| 91 | 348.764.318.082.913.966.970.289 | 2.475.531.314.252.677.635.831.278.159 | 1.856.910.058.928.070.412.348.686.336 | 2.475.531.314.252.677.635.831.278.159 |

São limites superiores, não máximos atingidos.

## 5. Auditoria paramétrica

O script enumera vetores inteiros não negativos (g2,...,g30) com soma ≤m. Para m=6 e m=7, os totais esperados são:
\[
\binom{35}{29}=1.623.160,\qquad
\binom{36}{29}=8.347.680,
\]
totalizando 9.970.840 vetores.

A auditoria finita verifica a desigualdade agregada nos parâmetros examinados; não substitui a prova estrutural geral e não implica sharpness.

## 6. Arquivos

- `scripts/analyze_stage583cz3ah7_90_30set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_90_30set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-90.yml`
- Certificado: `artifacts/ah790-30set-obstruction.json`

**Homologação CI:** workflow run `49949928362`, conclusão `success`; seis testes, auditoria paramétrica e upload aprovados. Foram auditados 9.970.840 vetores (m=6: 1.623.160; m=7: 8.347.680). Artefato `17067998324`, digest SHA-256 do pacote ZIP `dc20c342b103642ea9dc7104aa61a18e5a32f7b51f73c338ed422db5952c53be`.\n\n**Conclusão:** o caso excepcional de 29 geradores é uma estrela de 29 pares; o novo déficit melhora AH.7.89 a partir de m=87. Etapa homologada. Ressalva: a CI valida a implementação e a auditoria paramétrica finita, não substitui a prova estrutural geral nem demonstra sharpness.
