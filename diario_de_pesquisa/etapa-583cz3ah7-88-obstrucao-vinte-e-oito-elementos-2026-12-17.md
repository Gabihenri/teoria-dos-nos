# Etapa 583-CZ.3-AH.7.88 — obstrução no nível dos conjuntos de vinte e oito elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Lema estrutural

Considere um conjunto A de 28 elementos gerado por uma subfamília mínima de geradores não unitários. Cada gerador selecionado possui um elemento privado, não contido nos demais; os privados são distintos. Portanto, a subfamília tem no máximo 27 membros.

Se há exatamente 27 geradores, há 27 privados e um único elemento restante. Logo, os geradores são os pares formados pelo elemento restante e cada privado: uma estrela de 27 pares.

Com g_r denotando o número de geradores distintos de tamanho r, q=g2 e a=g2+...+g27:
\[
\boxed{N_{28}\le g_{28}+\sum_{r=2}^{26}\binom ar+\binom q{27}.}
\]

## 2. Déficit

Para k=3,...,28:
\[
N_k\le g_k+\sum_{j=2}^{k-2}\binom{a_{k-1}}j+\binom q{k-1},
\qquad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Somando os níveis 1 a 28:
\[
\boxed{
D_{28}\ge\binom m{28}
-\sum_{r=2}^{26}(27-r)\binom mr.
}
\]

Expandindo:
\[
\begin{aligned}
D_{28}\ge{}&\binom m{28}-\binom m{26}-2\binom m{25}
-3\binom m{24}-4\binom m{23}-5\binom m{22}\
&-6\binom m{21}-7\binom m{20}-8\binom m{19}
-9\binom m{18}-10\binom m{17}-11\binom m{16}\
&-12\binom m{15}-13\binom m{14}-14\binom m{13}
-15\binom m{12}-16\binom m{11}-17\binom m{10}\
&-18\binom m9-19\binom m8-20\binom m7
-21\binom m6-22\binom m5-23\binom m4\
&-24\binom m3-25\binom m2.
\end{aligned}
\]
Este é um limite inferior para o déficit, não uma contagem exata.

## 3. Primeiro limiar de melhora sobre AH.7.87

\[
D_{28}-D_{27}=\binom m{28}-\sum_{r=2}^{27}\binom mr.
\]
Em m=80:
\[
\frac{\sum_{r=2}^{27}\binom{80}{r}}{\binom{80}{28}}
=\frac{37248336995357490501}{36839304013742647120}>1.
\]
Em m=81:
\[
\frac{\sum_{r=2}^{27}\binom{81}{r}}{\binom{81}{28}}
=\frac{724619602266430471793}{741304108125594965160}<1.
\]
Como cada razão \(\binom mr/\binom m{28}\), r<28, decresce com m, o primeiro limiar é m=81. A diferença D28−D27 é −32.313.605.547.572.627.099 em m=80 e +100.107.035.154.986.960.202 em m=81.

Para m≥81:
\[
\boxed{\mu(G)\le\max\{2^m-D_{28},3\cdot2^{m-2}\}.}
\]

## 4. Valores do limite universal

| m | déficit D28 | limite sem unitários | limite com unitários | universal |
|---:|---:|---:|---:|---:|
| 81 | 872.467.349.784.460.935.993 | 2.416.979.171.879.473.888.476.359 | 1.813.387.289.428.719.925.926.264 | 2.416.979.171.879.473.888.476.359 |
| 82 | 1.644.827.664.413.934.909.759 | 4.834.058.450.794.102.763.914.945 | 3.626.777.458.843.887.524.118.528 | 4.834.058.450.794.102.763.914.945 |
| 83 | 2.924.707.012.267.768.782.665 | 9.668.481.849.904.765.633.966.743 | 7.253.554.917.687.775.048.237.056 | 9.668.481.849.904.765.633.966.743 |
| 84 | 4.996.715.498.756.125.624.755 | 19.337.816.398.335.310.669.674.061 | 14.507.109.835.375.550.096.474.112 | 19.337.816.398.335.310.669.674.061 |
| 85 | 8.288.033.945.953.447.770.493 | 38.677.338.193.722.180.142.827.139 | 29.014.219.670.751.100.192.948.224 | 38.677.338.193.722.180.142.827.139 |

São limites superiores, não máximos atingidos.

## 5. Auditoria paramétrica

O script enumera vetores inteiros não negativos (g2,...,g28) com soma ≤m. Para m=6 e m=7, os totais esperados são:
\[
\binom{33}{27}=1.107.568,\qquad
\binom{34}{27}=5.379.616,
\]
totalizando 6.487.184 vetores.

A auditoria finita verifica a desigualdade agregada nos parâmetros examinados; não substitui a prova estrutural geral e não implica sharpness.\n\n**Homologação CI:** workflow run `49949142733`, conclusão `success`; seis testes, auditoria e upload aprovados. Foram auditados 6.487.184 vetores (m=6: 1.107.568; m=7: 5.379.616). Artefato `17068144653`, SHA-256 `0823104c36e43a2d4206bd5d295f9e8fef6f7f8ebfd63eaec31d953970dfc360`.

## 6. Arquivos

- `scripts/analyze_stage583cz3ah7_88_28set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_88_28set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-88.yml`
- Certificado: `artifacts/ah788-28set-obstruction.json`

**Conclusão:** o caso excepcional de 27 geradores é uma estrela de 27 pares; o novo déficit melhora AH.7.87 a partir de m=81. Etapa homologada.
