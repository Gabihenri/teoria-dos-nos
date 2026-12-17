# Etapa 583-CZ.3-AH.7.87 — obstrução no nível dos conjuntos de vinte e sete elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Lema estrutural

Considere um conjunto A de 27 elementos gerado por uma subfamília mínima de geradores não unitários. Cada gerador selecionado possui um elemento privado, não contido nos demais; os privados são distintos. Portanto, a subfamília tem no máximo 26 membros.

Se há exatamente 26 geradores, há 26 privados e um único elemento restante. Logo, os geradores são os pares formados pelo elemento restante e cada privado: uma estrela de 26 pares.

Com g_r denotando o número de geradores distintos de tamanho r, q=g2 e a=g2+...+g26:
\[
\boxed{N_{27}\le g_{27}+\sum_{r=2}^{25}\binom ar+\binom q{26}.}
\]

## 2. Déficit

Para k=3,...,27:
\[
N_k\le g_k+\sum_{j=2}^{k-2}\binom{a_{k-1}}j+\binom q{k-1},
\qquad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Somando os níveis 1 a 27:
\[
\boxed{
D_{27}\ge\binom m{27}
-\sum_{r=2}^{25}(26-r)\binom mr.
}
\]

Expandindo:
\[
\begin{aligned}
D_{27}\ge{}&\binom m{27}-\binom m{25}-2\binom m{24}
-3\binom m{23}-4\binom m{22}-5\binom m{21}\
&-6\binom m{20}-7\binom m{19}-8\binom m{18}
-9\binom m{17}-10\binom m{16}-11\binom m{15}\
&-12\binom m{14}-13\binom m{13}-14\binom m{12}
-15\binom m{11}-16\binom m{10}-17\binom m9\
&-18\binom m8-19\binom m7-20\binom m6
-21\binom m5-22\binom m4-23\binom m3-24\binom m2.
\end{aligned}
\]
Este é um limite inferior para o déficit, não uma contagem exata.

## 3. Primeiro limiar de melhora sobre AH.7.86

\[
D_{27}-D_{26}=\binom m{27}-\sum_{r=2}^{26}\binom mr.
\]
Em m=77:
\[
\frac{\sum_{r=2}^{26}\binom{77}{r}}{\binom{77}{27}}
=\frac{1863773725661401415}{1841965200687132356}>1.
\]
Em m=78:
\[
\frac{\sum_{r=2}^{26}\binom{78}{r}}{\binom{78}{27}}
=\frac{1765683768539753091}{1807211140296809104}<1.
\]
Como cada razão \(\binom mr/\binom m{27}\), r<27, decresce com m, o primeiro limiar é m=78. A diferença D27−D26 é −5.190.428.943.876.036.042 em m=77 e +15.406.654.921.867.780.823 em m=78.

Para m≥78:
\[
\boxed{\mu(G)\le\max\{2^m-D_{27},3\cdot2^{m-2}\}.}
\]

## 4. Valores do limite universal

| m | déficit D27 | limite sem unitários | limite com unitários | universal |
|---:|---:|---:|---:|---:|
| 78 | 134.951.152.540.776.941.096 | 302.096.503.751.116.516.735.448 | 226.673.591.177.742.970.257.408 | 302.096.503.751.116.516.735.448 |
| 79 | 254.495.650.159.686.099.497 | 604.208.414.157.154.901.253.591 | 453.347.182.355.485.940.514.816 | 604.208.414.157.154.901.253.591 |
| 80 | 452.390.477.666.016.782.546 | 1.208.473.429.136.963.157.923.630 | 906.694.364.710.971.881.029.632 | 1.208.473.429.136.963.157.923.630 |
| 81 | 772.360.314.629.473.975.791 | 2.417.079.278.914.628.875.436.561 | 1.813.387.289.428.719.925.926.264 | 2.417.079.278.914.628.875.436.561 |
| 82 | 1.279.879.347.853.828.774.956 | 4.834.423.399.110.662.870.049.748 | 3.626.777.458.843.887.524.118.528 | 4.834.423.399.110.662.870.049.748 |

São limites superiores, não máximos atingidos.

## 5. Auditoria paramétrica

O script enumera vetores inteiros não negativos (g2,...,g27) com soma ≤m. Para m=6 e m=7, os totais esperados são:
\[
\binom{32}{26}=906.192,\qquad
\binom{33}{26}=4.272.048,
\]
totalizando 5.178.240 vetores.

A auditoria finita verifica a desigualdade agregada nos parâmetros examinados; não substitui a prova estrutural geral e não implica sharpness.\n\n**Homologação CI:** workflow run `49948721046`, conclusão `success`; seis testes, auditoria e upload aprovados. Foram auditados 5.178.240 vetores (m=6: 906.192; m=7: 4.272.048). Artefato `17069061308`, SHA-256 `e4c0113daf4d0ea66abb700c07350806cba07b79c68f8a19091779d9ea9ce587`.

## 6. Arquivos

- `scripts/analyze_stage583cz3ah7_87_27set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_87_27set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-87.yml`
- Certificado: `artifacts/ah787-27set-obstruction.json`

**Conclusão:** o caso excepcional de 26 geradores é uma estrela de 26 pares; o novo déficit melhora AH.7.86 a partir de m=78. Etapa homologada.
