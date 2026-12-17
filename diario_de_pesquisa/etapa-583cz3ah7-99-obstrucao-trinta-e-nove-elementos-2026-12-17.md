# Etapa 583-CZ.3-AH.7.99 — obstrução no nível dos conjuntos de trinta e nove elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Lema estrutural

Considere um conjunto A de 39 elementos gerado por uma subfamília mínima de geradores não unitários. Cada gerador selecionado possui um elemento privado, e os privados são distintos. Logo, há no máximo 38 geradores.

Se existem exatamente 38 geradores, os 38 elementos privados deixam um único elemento x. Cada gerador contém seu privado e precisa conter pelo menos mais um elemento, que só pode ser x. Portanto, os geradores são os pares {x,p_i}: uma estrela de 38 pares.

Com g_r geradores de tamanho r, q=g_2 e a=g_2+...+g_38:
\[
\boxed{N_{39}\le g_{39}+\sum_{r=2}^{37}\binom ar+\binom q{38}.}
\]

## 2. Déficit

Para k=3,...,39:
\[
N_k\le g_k+\sum_{j=2}^{k-2}\binom{a_{k-1}}j+\binom q{k-1},
\quad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Somando os níveis 1 a 39:
\[
\boxed{D_{39}\ge\binom m{39}
-\sum_{r=2}^{37}(38-r)\binom mr.}
\]

Os coeficientes de \(\binom mr\), r=37,36,...,2, são 1,2,...,36.

## 3. Primeiro limiar de melhora sobre AH.7.98

\[
D_{39}-D_{38}=\binom m{39}-\sum_{r=2}^{38}\binom mr.
\]

Em m=113:
\[
\frac{\sum_{r=2}^{38}\binom{113}{r}}{\binom{113}{39}}
=\frac{7360749228780589336811338493}{7315821786068788766720527350}>1.
\]
Em m=114:
\[
\frac{\sum_{r=2}^{38}\binom{114}{r}}{\binom{114}{39}}
=\frac{43669084515221634059712011057}{44480196459298235701660806288}<1.
\]
Cada parcela \(\binom mr/\binom m{39}\), r<39, decresce com m. Portanto, o primeiro limiar é m=114.

Diferenças exatas:
- m=113: −20.307.204.105.733.857.681.046.636.636;
- m=114: +91.655.649.680.655.985.540.213.861.103.

Para m≥114:
\[
\boxed{\mu(G)\le\max\{2^m-D_{39},3\cdot2^{m-2}\}.}
\]

## 4. Valores do limite universal

| m | déficit D39 | limite sem unitários | limite com unitários | universal |
|---:|---:|---:|---:|---:|
| 114 | 771.673.756.017.886.591.879.772.200.756 | 20.768.415.760.383.292.627.530.105.544.679.628 | 15.576.890.575.604.482.885.591.488.987.660.288 | 20.768.415.760.383.292.627.530.105.544.679.628 |
| 115 | 1.451.691.862.355.117.198.219.330.536.305 | 41.536.923.176.416.265.911.045.751.303.224.463 | 31.153.781.151.208.965.771.182.977.975.320.576 | 41.536.923.176.416.265.911.045.751.303.224.463 |
| 116 | 2.587.802.367.456.798.724.455.926.211.890 | 83.074.161.934.189.785.257.763.485.341.309.646 | 62.307.562.302.431.931.542.346.391.950.641.152 | 83.074.161.934.189.785.257.763.485.341.309.646 |
| 117 | 4.445.668.925.227.542.822.180.504.945.779 | 166.149.053.804.189.256.570.154.077.485.586.293 | 124.615.124.604.835.863.084.731.911.901.282.304 | 166.149.053.804.189.256.570.154.077.485.586.293 |
| 118 | 7.431.466.231.082.976.389.396.492.983.812 | 332.299.567.479.997.885.249.562.368.577.102.332 | 249.230.249.209.671.726.169.463.823.802.564.608 | 332.299.567.479.997.885.249.562.368.577.102.332 |

São limites superiores, não máximos atingidos.

## 5. Auditoria paramétrica

O script enumera vetores inteiros não negativos (g2,...,g39) com soma ≤m. Para m=6 e m=7:
\[
\binom{44}{38}=7.059.052,\qquad
\binom{45}{38}=45.379.620,
\]
totalizando 52.438.672 vetores.

A auditoria verifica a desigualdade agregada nos parâmetros examinados; não substitui a prova estrutural geral e não demonstra sharpness.

## 6. Arquivos

- `scripts/analyze_stage583cz3ah7_99_39set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_99_39set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-99.yml`
- Certificado: `artifacts/ah799-39set-obstruction.json`

**Homologação CI:** workflow run `49959660250`, conclusão `success`; seis testes, auditoria paramétrica e upload aprovados. Foram auditados 52.438.672 vetores (m=6: 7.059.052; m=7: 45.379.620). Artefato `17073557198`, digest SHA-256 `c228f338798741f8d31c9f224394428850d4b9f46ba3f69bac39a6411cf11f11`.\n\n**Conclusão:** a exceção de 38 geradores é uma estrela de 38 pares; o déficit melhora AH.7.98 pela primeira vez em m=114. Etapa homologada. Ressalva: a CI valida a implementação e a auditoria paramétrica finita, não substitui a prova estrutural geral nem demonstra sharpness.
