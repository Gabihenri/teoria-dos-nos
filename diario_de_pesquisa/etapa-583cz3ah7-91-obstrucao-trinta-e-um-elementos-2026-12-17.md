# Etapa 583-CZ.3-AH.7.91 — obstrução no nível dos conjuntos de trinta e um elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Lema estrutural

Considere um conjunto A de 31 elementos gerado por uma subfamília mínima de geradores não unitários. Cada gerador selecionado possui um elemento privado, não contido nos demais; os privados são distintos. Portanto, a subfamília tem no máximo 30 membros.

Se há exatamente 30 geradores, há 30 privados e um único elemento restante. Logo, os geradores são os pares formados pelo elemento restante e cada privado: uma estrela de 30 pares.

Com g_r denotando o número de geradores distintos de tamanho r, q=g2 e a=g2+...+g30:
\[
\boxed{N_{31}\le g_{31}+\sum_{r=2}^{29}\binom ar+\binom q{30}.}
\]

## 2. Déficit

Para k=3,...,31:
\[
N_k\le g_k+\sum_{j=2}^{k-2}\binom{a_{k-1}}j+\binom q{k-1},
\qquad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Somando os níveis 1 a 31:
\[
\boxed{
D_{31}\ge\binom m{31}
-\sum_{r=2}^{29}(30-r)\binom mr.
}
\]

Expandindo:
\[
\begin{aligned}
D_{31}\ge{}&\binom m{31}-\binom m{29}-2\binom m{28}
-3\binom m{27}-4\binom m{26}-5\binom m{25}\\
&-6\binom m{24}-7\binom m{23}-8\binom m{22}
-9\binom m{21}-10\binom m{20}-11\binom m{19}\\
&-12\binom m{18}-13\binom m{17}-14\binom m{16}
-15\binom m{15}-16\binom m{14}-17\binom m{13}\\
&-18\binom m{12}-19\binom m{11}-20\binom m{10}
-21\binom m9-22\binom m8-23\binom m7\\
&-24\binom m6-25\binom m5-26\binom m4
-27\binom m3-28\binom m2.
\end{aligned}
\]
Este é um limite inferior para o déficit, não uma contagem exata.

## 3. Primeiro limiar de melhora sobre AH.7.90

\[
D_{31}-D_{30}=\binom m{31}-\sum_{r=2}^{30}\binom mr.
\]

Em m=89:
\[
\frac{\sum_{r=2}^{30}\binom{89}{r}}{\binom{89}{31}}
=\frac{4842691026271335406051}{4798217409192730470288}>1.
\]
Em m=90:
\[
\frac{\sum_{r=2}^{30}\binom{90}{r}}{\binom{90}{31}}
=\frac{234894582614639029361}{239977530884882324160}<1.
\]
Como cada razão \(\binom mr/\binom m{31}\), r<31, decresce com m, o primeiro limiar é m=90. A diferença D31−D30 é −7.916.303.839.991.678.565.814 em m=89 e +27.595.326.159.150.847.463.771 em m=90.

Para m≥90:
\[
\boxed{\mu(G)\le\max\{2^m-D_{31},3\cdot2^{m-2}\}.}
\]

## 4. Valores do limite universal

| m | déficit D31 | limite sem unitários | limite com unitários | universal |
|---:|---:|---:|---:|---:|
| 90 | 237.489.115.199.750.356.979.760 | 1.237.702.550.170.180.524.542.144.464 | 928.455.029.464.035.206.174.343.168 | 1.237.702.550.170.180.524.542.144.464 |
| 91 | 447.382.904.240.349.866.493.229 | 2.475.432.695.666.520.199.931.755.219 | 1.856.910.058.928.070.412.348.686.336 | 2.475.432.695.666.520.199.931.755.219 |
| 92 | 796.147.222.323.263.833.460.970 | 4.950.964.009.919.197.835.763.035.926 | 3.713.820.117.856.140.824.697.372.672 | 4.950.964.009.919.197.835.763.035.926 |
| 93 | 1.362.664.305.287.711.502.150.711 | 9.902.157.649.977.754.487.690.843.081 | 7.427.640.235.712.281.649.394.745.344 | 9.902.157.649.977.754.487.690.843.081 |
| 94 | 2.266.068.331.857.797.067.476.160 | 19.804.745.760.234.226.602.311.225.980 | 14.855.280.471.424.563.298.789.490.688 | 19.804.745.760.234.226.602.311.225.980 |

São limites superiores, não máximos atingidos.

## 5. Auditoria paramétrica

O script enumera vetores inteiros não negativos (g2,...,g31) com soma ≤m. Para m=6 e m=7, os totais esperados são:
\[
\binom{36}{30}=1.947.792,\qquad
\binom{37}{30}=10.295.472,
\]
totalizando 12.243.264 vetores.

A auditoria finita verifica a desigualdade agregada nos parâmetros examinados; não substitui a prova estrutural geral e não implica sharpness.

## 6. Arquivos

- `scripts/analyze_stage583cz3ah7_91_31set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_91_31set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-91.yml`
- Certificado: `artifacts/ah791-31set-obstruction.json`

**Homologação CI:** workflow run `49950366892`, conclusão `success`; seis testes, auditoria paramétrica e upload aprovados. Foram auditados 12.243.264 vetores (m=6: 1.947.792; m=7: 10.295.472). Artefato `17068393857`, digest SHA-256 do pacote ZIP `8f618b1fa7bb9c49b6fe460d792554353c35364bd0f7911f92b90aa47945c361`.\n\n**Conclusão:** o caso excepcional de 30 geradores é uma estrela de 30 pares; o novo déficit melhora AH.7.90 a partir de m=90. Etapa homologada. Ressalva: a CI valida a implementação e a auditoria paramétrica finita, não substitui a prova estrutural geral nem demonstra sharpness.