# Etapa 583-CZ.3-AH.7.84 — obstrução no nível dos conjuntos de vinte e quatro elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Lema estrutural

Considere um conjunto A de 24 elementos gerado por uma subfamília mínima de geradores não unitários. Cada gerador selecionado possui um elemento privado, não contido nos demais; os privados são distintos. Portanto, a subfamília tem no máximo 23 membros.

Se há exatamente 23 geradores, há 23 privados e um único elemento restante. Cada gerador contém esse elemento restante e seu privado. Logo, os 23 geradores são pares formando uma estrela.

Com g_r denotando o número de geradores distintos de tamanho r, q=g2 e a=g2+...+g23:
\[
\boxed{N_{24}\le g_{24}+\sum_{r=2}^{22}\binom ar+\binom q{23}.}
\]

## 2. Déficit

Para k=3,...,24:
\[
N_k\le g_k+\sum_{r=2}^{k-2}\binom{a_{k-1}}r+\binom q{k-1},
\qquad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Somando os níveis 1 a 24:
\[
\boxed{
\begin{aligned}
D_{24}\ge{}&\binom m{24}
-\binom m{22}-2\binom m{21}
-3\binom m{20}-4\binom m{19}\
&-5\binom m{18}-6\binom m{17}
-7\binom m{16}-8\binom m{15}
-9\binom m{14}-10\binom m{13}\
&-11\binom m{12}-12\binom m{11}
-13\binom m{10}-14\binom m9
-15\binom m8-16\binom m7\
&-17\binom m6-18\binom m5
-19\binom m4-20\binom m3
-21\binom m2.
\end{aligned}
}
\]
Este é um limite inferior para o déficit, não uma contagem exata.

## 3. Primeiro limiar de melhora sobre AH.7.83

\[
D_{24}-D_{23}=\binom m{24}-\sum_{r=2}^{23}\binom mr.
\]
Em m=68:
\[
\frac{\sum_{r=2}^{23}\binom{68}{r}}{\binom{68}{24}}
=\frac{4553938874288213}{4488570805347720}>1.
\]
Em m=69:
\[
\frac{\sum_{r=2}^{23}\binom{69}{r}}{\binom{69}{24}}
=\frac{86506963918627313}{88678046295395340}<1.
\]
Como cada razão \(\binom mr/\binom m{24}\), r<24, decresce com m, o primeiro limiar é m=69. A diferença D24−D23 é −21.898.303.095.065.155 em m=68 e +56.448.141.795.968.702 em m=69.

Para m≥69:
\[
\boxed{\mu(G)\le\max\{2^m-D_{24},3\cdot2^{m-2}\}.}
\]

## 4. Valores do limite universal

| m | déficit D24 | limite sem unitários | limite com unitários | universal |
|---:|---:|---:|---:|---:|
| 69 | 503.660.971.186.501.693 | 589.792.149.387.519.150.019 | 442.721.857.769.029.238.784 | 589.792.149.387.519.150.019 |
| 70 | 950.873.800.577.033.235 | 1.179.640.746.916.834.270.189 | 885.443.715.538.058.477.568 | 1.179.640.746.916.834.270.189 |
| 71 | 1.688.606.569.576.028.585 | 2.359.494.634.865.246.578.263 | 1.770.887.431.076.116.955.136 | 2.359.494.634.865.246.578.263 |
| 72 | 2.876.280.731.751.015.519 | 4.719.490.202.137.894.198.177 | 3.541.774.862.153.883.910.272 | 4.719.490.202.137.894.198.177 |
| 73 | 4.750.696.648.699.949.277 | 9.439.982.269.090.590.478.115 | 7.083.549.724.307.767.820.544 | 9.439.982.269.090.590.478.115 |

São limites superiores, não máximos atingidos.

## 5. Auditoria paramétrica

O script enumera vetores inteiros não negativos (g2,...,g24) com soma ≤m. Para m=6 e m=7, os totais esperados são:
\[
\binom{29}{23}=475.020,\qquad
\binom{30}{23}=2.035.800,
\]
totalizando 2.510.820 vetores.

A auditoria finita verifica a desigualdade agregada nos parâmetros examinados; não substitui a prova estrutural geral e não implica sharpness.\n\n**Homologação CI:** workflow run `49947783229`, conclusão `success`; seis testes, auditoria e upload aprovados. Foram auditados 2.510.820 vetores (m=6: 475.020; m=7: 2.035.800). Artefato `17066983433`, SHA-256 `e8dcb1b54f69554104c38ea10515d4be5194d94218772d82ce442fd4cf6ea018`.

## 6. Arquivos

- `scripts/analyze_stage583cz3ah7_84_24set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_84_24set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-84.yml`
- Certificado: `artifacts/ah784-24set-obstruction.json`

**Conclusão:** o caso excepcional de 23 geradores é uma estrela de 23 pares; o novo déficit melhora AH.7.83 a partir de m=69. Etapa homologada.
