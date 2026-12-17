# Etapa 583-CZ.3-AH.7.89 — obstrução no nível dos conjuntos de vinte e nove elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Lema estrutural

Considere um conjunto A de 29 elementos gerado por uma subfamília mínima de geradores não unitários. Cada gerador selecionado possui um elemento privado, não contido nos demais; os privados são distintos. Portanto, a subfamília tem no máximo 28 membros.

Se há exatamente 28 geradores, há 28 privados e um único elemento restante. Logo, os geradores são os pares formados pelo elemento restante e cada privado: uma estrela de 28 pares.

Com g_r denotando o número de geradores distintos de tamanho r, q=g2 e a=g2+...+g28:
\[
\boxed{N_{29}\le g_{29}+\sum_{r=2}^{27}\binom ar+\binom q{28}.}
\]

## 2. Déficit

Para k=3,...,29:
\[
N_k\le g_k+\sum_{j=2}^{k-2}\binom{a_{k-1}}j+\binom q{k-1},
\qquad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Somando os níveis 1 a 29:
\[
\boxed{
D_{29}\ge\binom m{29}
-\sum_{r=2}^{27}(28-r)\binom mr.
}
\]

Expandindo:
\[
\begin{aligned}
D_{29}\ge{}&\binom m{29}-\binom m{27}-2\binom m{26}
-3\binom m{25}-4\binom m{24}-5\binom m{23}\
&-6\binom m{22}-7\binom m{21}-8\binom m{20}
-9\binom m{19}-10\binom m{18}-11\binom m{17}\
&-12\binom m{16}-13\binom m{15}-14\binom m{14}
-15\binom m{13}-16\binom m{12}-17\binom m{11}\
&-18\binom m{10}-19\binom m9-20\binom m8
-21\binom m7-22\binom m6-23\binom m5\
&-24\binom m4-25\binom m3-26\binom m2.
\end{aligned}
\]
Este é um limite inferior para o déficit, não uma contagem exata.

## 3. Primeiro limiar de melhora sobre AH.7.88

\[
D_{29}-D_{28}=\binom m{29}-\sum_{r=2}^{28}\binom mr.
\]
Em m=83:
\[
\frac{\sum_{r=2}^{28}\binom{83}{r}}{\binom{83}{29}}
=\frac{1434940909171763893}{1420122812501139780}>1.
\]
Em m=84:
\[
\frac{\sum_{r=2}^{28}\binom{84}{r}}{\binom{84}{29}}
=\frac{347858725549149087929}{355702033909376392896}<1.
\]
Como cada razão \(\binom mr/\binom m{29}\), r<29, decresce com m, o primeiro limiar é m=84. A diferença D29−D28 é −201.703.931.880.535.426.156 em m=83 e +650.994.593.898.866.312.261 em m=84.

Para m≥84:
\[
\boxed{\mu(G)\le\max\{2^m-D_{29},3\cdot2^{m-2}\}.}
\]

## 4. Valores do limite universal

| m | déficit D29 | limite sem unitários | limite com unitários | universal |
|---:|---:|---:|---:|---:|
| 84 | 5.647.710.092.654.991.937.016 | 19.337.165.403.741.411.803.361.800 | 14.507.109.835.375.550.096.474.112 | 19.337.165.403.741.411.803.361.800 |
| 85 | 10.644.425.591.411.117.559.587 | 38.674.981.802.076.722.473.038.045 | 29.014.219.670.751.100.192.948.224 | 38.674.981.802.076.722.473.038.045 |
| 86 | 18.932.459.537.364.565.327.870 | 77.352.319.995.798.902.615.867.394 | 58.028.439.341.502.200.385.896.448 | 77.352.319.995.798.902.615.867.394 |
| 87 | 32.365.958.512.751.557.224.561 | 154.710.138.952.159.782.805.165.967 | 116.056.878.683.004.400.771.792.896 | 154.710.138.952.159.782.805.165.967 |
| 88 | 53.733.995.901.547.967.589.060 | 309.431.275.825.443.520.757.191.996 | 232.113.757.366.008.801.543.585.792 | 309.431.275.825.443.520.757.191.996 |

São limites superiores, não máximos atingidos.

## 5. Auditoria paramétrica

O script enumera vetores inteiros não negativos (g2,...,g29) com soma ≤m. Para m=6 e m=7, os totais esperados são:
\[
\binom{34}{28}=1.344.904,\qquad
\binom{35}{28}=6.724.520,
\]
totalizando 8.069.424 vetores.

A auditoria finita verifica a desigualdade agregada nos parâmetros examinados; não substitui a prova estrutural geral e não implica sharpness.\n\n**Homologação CI:** workflow run `49949504538`, conclusão `success`; seis testes, auditoria e upload aprovados. Foram auditados 8.069.424 vetores (m=6: 1.344.904; m=7: 6.724.520). Artefato `17069006354`, SHA-256 `d71bb59136f2292ce5c1e8e0029ade4ed73b5550e4dd671d8d48f9b8566fa368`.

## 6. Arquivos

- `scripts/analyze_stage583cz3ah7_89_29set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_89_29set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-89.yml`
- Certificado: `artifacts/ah789-29set-obstruction.json`

**Conclusão:** o caso excepcional de 28 geradores é uma estrela de 28 pares; o novo déficit melhora AH.7.88 a partir de m=84. Etapa homologada.
