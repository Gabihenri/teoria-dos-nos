# Etapa 583-CZ.3-AH.7.86 — obstrução no nível dos conjuntos de vinte e seis elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Lema estrutural

Considere um conjunto A de 26 elementos gerado por uma subfamília mínima de geradores não unitários. Cada gerador selecionado possui um elemento privado, não contido nos demais; os privados são distintos. Portanto, a subfamília tem no máximo 25 membros.

Se há exatamente 25 geradores, há 25 privados e um único elemento restante. Cada gerador contém esse elemento restante e seu privado. Logo, os 25 geradores são pares formando uma estrela.

Com g_r denotando o número de geradores distintos de tamanho r, q=g2 e a=g2+...+g25:
\[
\boxed{N_{26}\le g_{26}+\sum_{r=2}^{24}\binom ar+\binom q{25}.}
\]

## 2. Déficit

Para k=3,...,26:
\[
N_k\le g_k+\sum_{r=2}^{k-2}\binom{a_{k-1}}r+\binom q{k-1},
\qquad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Somando os níveis 1 a 26:
\[
\boxed{
\begin{aligned}
D_{26}\ge{}&\binom m{26}
-\binom m{24}-2\binom m{23}
-3\binom m{22}-4\binom m{21}\
&-5\binom m{20}-6\binom m{19}
-7\binom m{18}-8\binom m{17}
-9\binom m{16}-10\binom m{15}\
&-11\binom m{14}-12\binom m{13}
-13\binom m{12}-14\binom m{11}
-15\binom m{10}-16\binom m9\
&-17\binom m8-18\binom m7
-19\binom m6-20\binom m5
-21\binom m4-22\binom m3
-23\binom m2.
\end{aligned}
}
\]
Este é um limite inferior para o déficit, não uma contagem exata.

## 3. Primeiro limiar de melhora sobre AH.7.85

\[
D_{26}-D_{25}=\binom m{26}-\sum_{r=2}^{25}\binom mr.
\]
Em m=74:
\[
\frac{\sum_{r=2}^{25}\binom{74}{r}}{\binom{74}{26}}
=\frac{24771889954322773}{24462343575658548}>1.
\]
Em m=75:
\[
\frac{\sum_{r=2}^{25}\binom{75}{r}}{\binom{75}{26}}
=\frac{667288635850128541}{683323117738421175}<1.
\]
Como cada razão \(\binom mr/\binom m{26}\), r<26, decresce com m, o primeiro limiar é m=75. A diferença D26−D25 é −836.084.768.772.071.725 em m=74 e +2.373.103.319.467.309.832 em m=75.

Para m≥75:
\[
\boxed{\mu(G)\le\max\{2^m-D_{26},3\cdot2^{m-2}\}.}
\]

## 4. Valores do limite universal

| m | déficit D26 | limite sem unitários | limite com unitários | universal |
|---:|---:|---:|---:|---:|
| 75 | 20.902.119.219.301.796.825 | 37.758.029.743.737.859.912.743 | 28.334.198.897.217.871.282.176 | 37.758.029.743.737.859.912.743 |
| 76 | 39.431.135.119.136.282.093 | 75.518.432.590.795.187.137.043 | 56.668.397.794.435.742.564.352 | 75.518.432.590.795.187.137.043 |
| 77 | 70.070.790.742.326.489.493 | 151.045.656.661.086.320.348.779 | 113.336.795.588.871.485.128.704 | 151.045.656.661.086.320.348.779 |
| 78 | 119.544.497.618.909.160.273 | 302.111.910.406.038.384.516.271 | 226.673.591.177.742.970.257.408 | 302.111.910.406.038.384.516.271 |
| 79 | 197.894.827.506.330.684.945 | 604.265.014.979.808.256.668.143 | 453.347.182.355.485.940.514.816 | 604.265.014.979.808.256.668.143 |

São limites superiores, não máximos atingidos.

## 5. Auditoria paramétrica

O script enumera vetores inteiros não negativos (g2,...,g26) com soma ≤m. Para m=6 e m=7, os totais esperados são:
\[
\binom{31}{25}=736.281,\qquad
\binom{32}{25}=3.365.856,
\]
totalizando 4.102.137 vetores.

A auditoria finita verifica a desigualdade agregada nos parâmetros examinados; não substitui a prova estrutural geral e não implica sharpness.\n\n**Homologação CI:** workflow run `49948395586`, conclusão `success`; seis testes, auditoria e upload aprovados. Foram auditados 4.102.137 vetores (m=6: 736.281; m=7: 3.365.856). Artefato `17067877601`, SHA-256 `a82e8d9b43725bef752984ffe3fadf5dc05cc3a49e6786bd9d6abfa3a567e4aa`.

## 6. Arquivos

- `scripts/analyze_stage583cz3ah7_86_26set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_86_26set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-86.yml`
- Certificado: `artifacts/ah786-26set-obstruction.json`

**Conclusão:** o caso excepcional de 25 geradores é uma estrela de 25 pares; o novo déficit melhora AH.7.85 a partir de m=75. Etapa homologada.
