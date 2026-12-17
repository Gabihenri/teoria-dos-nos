# Etapa 583-CZ.3-AH.7.93 — obstrução no nível dos conjuntos de trinta e três elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Lema estrutural

Considere um conjunto A de 33 elementos gerado por uma subfamília mínima de geradores não unitários. Cada gerador selecionado possui um elemento privado, não contido nos demais; os privados são distintos. Portanto, a subfamília tem no máximo 32 membros.

Se há exatamente 32 geradores, há 32 privados e um único elemento restante. Cada gerador é o par formado pelo elemento restante e um privado: uma estrela de 32 pares.

Com g_r denotando o número de geradores distintos de tamanho r, q=g2 e a=g2+...+g32:
\[
\boxed{N_{33}\le g_{33}+\sum_{r=2}^{31}\binom ar+\binom q{32}.}
\]

## 2. Déficit

Para k=3,...,33:
\[
N_k\le g_k+\sum_{j=2}^{k-2}\binom{a_{k-1}}j+\binom q{k-1},
\qquad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Somando os níveis 1 a 33:
\[
\boxed{
D_{33}\ge\binom m{33}
-\sum_{r=2}^{31}(32-r)\binom mr.
}
\]

Expandindo:
\[
\begin{aligned}
D_{33}\ge{}&\binom m{33}-\binom m{31}-2\binom m{30}
-3\binom m{29}-4\binom m{28}-5\binom m{27}\\
&-6\binom m{26}-7\binom m{25}-8\binom m{24}
-9\binom m{23}-10\binom m{22}-11\binom m{21}\\
&-12\binom m{20}-13\binom m{19}-14\binom m{18}
-15\binom m{17}-16\binom m{16}-17\binom m{15}\\
&-18\binom m{14}-19\binom m{13}-20\binom m{12}
-21\binom m{11}-22\binom m{10}-23\binom m9\\
&-24\binom m8-25\binom m7-26\binom m6
-27\binom m5-28\binom m4-29\binom m3-30\binom m2.
\end{aligned}
\]
Este é um limite inferior para o déficit, não uma contagem exata.

## 3. Primeiro limiar de melhora sobre AH.7.92

\[
D_{33}-D_{32}=\binom m{33}-\sum_{r=2}^{32}\binom mr.
\]

Em m=95:
\[
\frac{\sum_{r=2}^{32}\binom{95}{r}}{\binom{95}{33}}
=\frac{81097094921179473947423}{80430264762520953527793}>1.
\]
Em m=96:
\[
\frac{\sum_{r=2}^{32}\binom{96}{r}}{\binom{96}{33}}
=\frac{11286020808779518914128021}{11520677924079191819600064}<1.
\]
Cada razão \(\binom mr/\binom m{33}\), r<33, decresce com m. Portanto, o primeiro limiar é m=96. As diferenças são:
- m=95: −313.410.174.569.504.597.226.100;
- m=96: +1.173.285.576.498.364.527.360.215.

Para m≥96:
\[
\boxed{\mu(G)\le\max\{2^m-D_{33},3\cdot2^{m-2}\}.}
\]

## 4. Valores do limite universal

| m | déficit D33 | limite sem unitários | limite com unitários | universal |
|---:|---:|---:|---:|---:|
| 96 | 10.029.125.586.224.147.111.241.280 | 79.218.133.388.678.113.446.432.709.056 | 59.421.121.885.698.253.195.157.962.752 | 79.218.133.388.678.113.446.432.709.056 |
| 97 | 18.884.965.595.949.929.695.119.465 | 158.437.440.062.932.725.257.392.781.207 | 118.842.243.771.396.506.390.315.925.504 | 158.437.440.062.932.725.257.392.781.207 |
| 98 | 33.623.254.113.265.756.613.703.176 | 316.879.026.802.944.084.617.562.098.168 | 237.684.487.542.793.012.780.631.851.008 | 316.879.026.802.944.084.617.562.098.168 |
| 99 | 57.609.998.109.364.651.897.293.102 | 633.767.690.116.005.336.096.454.309.586 | 475.368.975.085.586.025.561.263.702.016 | 633.767.690.116.005.336.096.454.309.586 |
| 100 | 95.946.975.984.395.581.134.362.712 | 1.267.554.653.252.245.005.915.568.842.664 | 950.737.950.171.172.051.122.527.404.032 | 1.267.554.653.252.245.005.915.568.842.664 |

São limites superiores, não máximos atingidos.

## 5. Auditoria paramétrica

O script enumera vetores inteiros não negativos (g2,...,g33) com soma ≤m. Para m=6 e m=7, os totais esperados são:
\[
\binom{38}{32}=2.760.681,\qquad
\binom{39}{32}=15.380.937,
\]
totalizando 18.141.618 vetores.

A auditoria finita verifica a desigualdade agregada nos parâmetros examinados; não substitui a prova estrutural geral e não implica sharpness.

## 6. Arquivos

- `scripts/analyze_stage583cz3ah7_93_33set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_93_33set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-93.yml`
- Certificado: `artifacts/ah793-33set-obstruction.json`

**Homologação CI:** workflow run `49952491227`, conclusão `success`; seis testes, auditoria paramétrica e upload aprovados. Foram auditados 18.141.618 vetores (m=6: 2.760.681; m=7: 15.380.937). Artefato `17069209451`, digest SHA-256 do pacote ZIP `54e36113f911819be04eaf9863b1ff4dea97d25dbf3d0b359cacfd74aee6ca84`.\n\n**Conclusão:** o caso excepcional de 32 geradores é uma estrela de 32 pares; o novo déficit melhora AH.7.92 a partir de m=96. Etapa homologada. Ressalva: a CI valida a implementação e a auditoria paramétrica finita, não substitui a prova estrutural geral nem demonstra sharpness.