# Etapa 583-CZ.3-AH.7.92 — obstrução no nível dos conjuntos de trinta e dois elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Lema estrutural

Considere um conjunto A de 32 elementos gerado por uma subfamília mínima de geradores não unitários. Cada gerador selecionado possui um elemento privado, não contido nos demais; os privados são distintos. Portanto, a subfamília tem no máximo 31 membros.

Se há exatamente 31 geradores, há 31 privados e um único elemento restante. Cada gerador é então o par formado pelo elemento restante e um privado: uma estrela de 31 pares.

Com g_r denotando o número de geradores distintos de tamanho r, q=g2 e a=g2+...+g31:
\[
\boxed{N_{32}\le g_{32}+\sum_{r=2}^{30}\binom ar+\binom q{31}.}
\]

## 2. Déficit

Para k=3,...,32:
\[
N_k\le g_k+\sum_{j=2}^{k-2}\binom{a_{k-1}}j+\binom q{k-1},
\qquad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Somando os níveis 1 a 32:
\[
\boxed{
D_{32}\ge\binom m{32}
-\sum_{r=2}^{30}(31-r)\binom mr.
}
\]

Expandindo:
\[
\begin{aligned}
D_{32}\ge{}&\binom m{32}-\binom m{30}-2\binom m{29}
-3\binom m{28}-4\binom m{27}-5\binom m{26}\\
&-6\binom m{25}-7\binom m{24}-8\binom m{23}
-9\binom m{22}-10\binom m{21}-11\binom m{20}\\
&-12\binom m{19}-13\binom m{18}-14\binom m{17}
-15\binom m{16}-16\binom m{15}-17\binom m{14}\\
&-18\binom m{13}-19\binom m{12}-20\binom m{11}
-21\binom m{10}-22\binom m9-23\binom m8\\
&-24\binom m7-25\binom m6-26\binom m5
-27\binom m4-28\binom m3-29\binom m2.
\end{aligned}
\]
Este é um limite inferior para o déficit, não uma contagem exata.

## 3. Primeiro limiar de melhora sobre AH.7.91

\[
D_{32}-D_{31}=\binom m{32}-\sum_{r=2}^{31}\binom mr.
\]

Em m=92:
\[
\frac{\sum_{r=2}^{31}\binom{92}{r}}{\binom{92}{32}}
=\frac{818667970960992446891189}{811559513618820448378182}>1.
\]
Em m=93:
\[
\frac{\sum_{r=2}^{31}\binom{93}{r}}{\binom{93}{32}}
=\frac{1413533104235168768328875}{1443511593895770797525127}<1.
\]
Cada razão \(\binom mr/\binom m{32}\), r<32, decresce com m. Portanto, o primeiro limiar é m=93. As diferenças são:
- m=92: −49.759.201.395.203.989.591.049;
- m=93: +179.870.937.963.612.175.177.512.

Para m≥93:
\[
\boxed{\mu(G)\le\max\{2^m-D_{32},3\cdot2^{m-2}\}.}
\]

## 4. Valores do limite universal

| m | déficit D32 | limite sem unitários | limite com unitários | universal |
|---:|---:|---:|---:|---:|
| 90 | 61.516.001.487.959.620.402.181 | 1.237.878.523.283.892.315.278.722.043 | 928.455.029.464.035.206.174.343.168 | 1.237.878.523.283.892.315.278.722.043 |
| 91 | 299.005.116.687.709.977.379.331 | 2.475.581.073.454.072.839.820.869.117 | 1.856.910.058.928.070.412.348.686.336 | 2.475.581.073.454.072.839.820.869.117 |
| 92 | 746.388.020.928.059.843.869.921 | 4.951.013.769.120.593.039.752.626.975 | 3.713.820.117.856.140.824.697.372.672 | 4.951.013.769.120.593.039.752.626.975 |
| 93 | 1.542.535.243.251.323.677.328.223 | 9.901.977.779.039.790.875.515.665.569 | 7.427.640.235.712.281.649.394.745.344 | 9.901.977.779.039.790.875.515.665.569 |
| 94 | 2.905.199.548.539.035.179.476.237 | 19.804.135.429.017.545.363.206.511.347 | 14.855.280.471.424.563.298.789.490.688 | 19.804.135.429.017.545.363.206.511.347 |
| 95 | 5.171.267.880.396.825.854.235.115 | 39.608.909.989.251.771.970.917.740.053 | 29.710.560.942.849.126.597.578.981.376 | 39.608.909.989.251.771.970.917.740.053 |

São limites superiores, não máximos atingidos.

## 5. Auditoria paramétrica

O script enumera vetores inteiros não negativos (g2,...,g32) com soma ≤m. Para m=6 e m=7, os totais esperados são:
\[
\binom{37}{31}=2.324.784,\qquad
\binom{38}{31}=12.620.256,
\]
totalizando 14.945.040 vetores.

A auditoria finita verifica a desigualdade agregada nos parâmetros examinados; não substitui a prova estrutural geral e não implica sharpness.

## 6. Arquivos

- `scripts/analyze_stage583cz3ah7_92_32set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_92_32set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-92.yml`
- Certificado: `artifacts/ah792-32set-obstruction.json`

**Homologação CI:** workflow run `49951597474`, conclusão `success`; seis testes, auditoria paramétrica e upload aprovados. Foram auditados 14.945.040 vetores (m=6: 2.324.784; m=7: 12.620.256). Artefato `17068753410`, digest SHA-256 do pacote ZIP `c5e51225355446755f42bc1056c15332323af513478a19dbe7223c4a3b229605`.\n\n**Conclusão:** o caso excepcional de 31 geradores é uma estrela de 31 pares; o novo déficit melhora AH.7.91 a partir de m=93. Etapa homologada. Ressalva: a CI valida a implementação e a auditoria paramétrica finita, não substitui a prova estrutural geral nem demonstra sharpness.